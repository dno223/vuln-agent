"""
SeptZen Site Dependency Vulnerability Watcher
=============================================
Checks the septzen-site dependencies listed in SITE_DEPENDENCIES (kept in
step with DEPENDENCIES.md in septzen-site) against OSV.dev (exact package and
version), the NVD CVE database (filtered by CPE) and the CISA KEV catalog,
and sends email alerts for any hits.

Usage:
    python site_watcher.py                    # Run once
    python site_watcher.py --dry-run          # Check without sending email
    python site_watcher.py --output report.json  # Save JSON report
"""

import argparse
import json
import logging
import os
import re
import smtplib
import sys
from datetime import datetime, timedelta
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import Optional

import requests
from dotenv import load_dotenv

load_dotenv()
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

# ── Configuration ─────────────────────────────────────────────────────────────

NVD_API_KEY     = os.getenv('NVD_API_KEY', '')
SMTP_HOST       = os.getenv('SMTP_HOST', 'smtp.gmail.com')
SMTP_PORT       = int(os.getenv('SMTP_PORT', 587))
SMTP_USER       = os.getenv('SMTP_USER', '')
SMTP_PASSWORD   = os.getenv('SMTP_PASSWORD', '')
ALERT_TO_EMAIL  = os.getenv('ALERT_TO_EMAIL', '')
ALERT_FROM_NAME = os.getenv('ALERT_FROM_NAME', 'SeptZen Vuln Watcher')
DAYS_BACK       = int(os.getenv('VULN_DAYS_BACK', 7))
MIN_CVSS_SCORE  = float(os.getenv('MIN_CVSS_SCORE', 5.0))

NVD_BASE_URL    = 'https://services.nvd.nist.gov/rest/json/cves/2.0'
KEV_URL         = 'https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json'

# ── Dependency definitions ─────────────────────────────────────────────────────
# Each dependency says HOW it is matched, so a CVE only counts when it is
# about the exact thing the site runs:
#
#   osv  — packaged code (npm etc.). OSV.dev is queried with the ecosystem,
#          package name and the exact pinned version, so only advisories that
#          affect that version come back. Keep 'version' in step with
#          DEPENDENCIES.md in septzen-site.
#   cpe  — NVD keyword search, but a CVE is kept only if one of its NVD CPE
#          match criteria starts with a prefix in 'cpe_prefixes'
#          (e.g. 'cpe:2.3:a:cloudflare:'). CVEs that NVD has not analysed yet
#          (no CPE configurations) go to report['unconfirmed'] instead of
#          being counted as findings.
#   none — nothing to scan (fonts, CDN-served assets). Listed for the
#          dashboard and always counted as clean.

SITE_DEPENDENCIES = [
    {
        'name': 'EmailJS Browser SDK',
        'version': '4.4.1',
        'type': 'npm',
        'match': 'osv',
        'ecosystem': 'npm',
        'package': '@emailjs/browser',
        'risk_context': 'Used in contact form and compliance checker lead gate — XSS or data exfil risk',
    },
    {
        'name': 'Cloudflare Pages',
        'version': 'managed',
        'type': 'hosting',
        'match': 'cpe',
        'package': 'cloudflare-pages',
        'nvd_keywords': ['cloudflare pages', 'cloudflare workers'],
        'cpe_prefixes': ['cpe:2.3:a:cloudflare:', 'cpe:2.3:o:cloudflare:'],
        'risk_context': 'Hosting platform — supply chain or infrastructure compromise risk',
    },
    {
        'name': 'Cloudflare DNS over HTTPS API',
        'version': 'public',
        'type': 'api',
        'match': 'cpe',
        'package': 'cloudflare-doh',
        'nvd_keywords': ['cloudflare dns', 'cloudflare 1.1.1.1'],
        'cpe_prefixes': ['cpe:2.3:a:cloudflare:', 'cpe:2.3:o:cloudflare:'],
        'risk_context': 'Used in DMARC checker for live DNS lookups',
    },
    {
        'name': 'Bunny Fonts CDN',
        'version': 'latest',
        'type': 'cdn',
        'match': 'none',
        'package': 'bunny-fonts',
        'risk_context': 'CDN font delivery via fonts.bunny.net — GDPR-compliant Google Fonts mirror',
    },
    {
        'name': 'Syne Font',
        'version': 'latest',
        'type': 'font',
        'match': 'none',
        'package': 'syne',
        'risk_context': 'Font asset via Bunny Fonts CDN',
    },
    {
        'name': 'JetBrains Mono Font',
        'version': 'latest',
        'type': 'font',
        'match': 'none',
        'package': 'jetbrains-mono',
        'risk_context': 'Font asset via Bunny Fonts CDN',
    },
]

OSV_QUERY_URL = 'https://api.osv.dev/v1/query'

# Used only when an OSV advisory has no CVE alias with an NVD score.
GHSA_SEVERITY_SCORE = {
    'CRITICAL': (9.0, 'CRITICAL'),
    'HIGH':     (7.5, 'HIGH'),
    'MODERATE': (5.5, 'MEDIUM'),
    'MEDIUM':   (5.5, 'MEDIUM'),
    'LOW':      (3.0, 'LOW'),
}

# ── NVD Client ────────────────────────────────────────────────────────────────

def _nvd_headers() -> dict:
    return {'apiKey': NVD_API_KEY} if NVD_API_KEY else {}


def query_nvd(keyword: str, days_back: int = DAYS_BACK) -> Optional[list]:
    """Query NVD CVE API for a keyword within the last N days.
    None means the query failed."""
    pub_start = (datetime.utcnow() - timedelta(days=days_back)).strftime('%Y-%m-%dT00:00:00.000')
    pub_end   = datetime.utcnow().strftime('%Y-%m-%dT23:59:59.999')

    params = {
        'keywordSearch': keyword,
        'pubStartDate':  pub_start,
        'pubEndDate':    pub_end,
        'resultsPerPage': 20,
    }

    try:
        resp = requests.get(NVD_BASE_URL, params=params, headers=_nvd_headers(), timeout=30)
        resp.raise_for_status()
        data = resp.json()
        return data.get('vulnerabilities', [])
    except requests.RequestException as e:
        logger.warning(f'NVD query failed for "{keyword}": {e}')
        return None


def query_nvd_cve(cve_id: str) -> Optional[dict]:
    """Fetch a single CVE record from NVD by ID."""
    try:
        resp = requests.get(NVD_BASE_URL, params={'cveId': cve_id},
                            headers=_nvd_headers(), timeout=30)
        resp.raise_for_status()
        vulns = resp.json().get('vulnerabilities', [])
        return vulns[0] if vulns else None
    except requests.RequestException as e:
        logger.warning(f'NVD lookup failed for {cve_id}: {e}')
        return None


def parse_cvss(vuln_item: dict) -> tuple[Optional[float], str]:
    """Extract CVSS score and severity from NVD vulnerability item."""
    try:
        metrics = vuln_item['cve'].get('metrics', {})
        # Try CVSS v3.1 first, then v3.0, then v2
        for version in ['cvssMetricV31', 'cvssMetricV30', 'cvssMetricV2']:
            if version in metrics and metrics[version]:
                entry    = metrics[version][0]
                data     = entry['cvssData']
                score    = data.get('baseScore', 0.0)
                # v2 keeps baseSeverity outside cvssData
                severity = data.get('baseSeverity') or entry.get('baseSeverity', 'UNKNOWN')
                return score, severity
    except (KeyError, IndexError):
        pass
    return None, 'UNKNOWN'


def cpe_criteria(vuln_item: dict) -> list:
    """All CPE match strings in an NVD record's configurations."""
    out = []
    for config in vuln_item.get('cve', {}).get('configurations', []) or []:
        for node in config.get('nodes', []) or []:
            for m in node.get('cpeMatch', []) or []:
                if m.get('vulnerable', True) and m.get('criteria'):
                    out.append(m['criteria'].lower())
    return out


def cpe_status(vuln_item: dict, prefixes: list) -> str:
    """'match' if any CPE criterion starts with a prefix, 'no_match' if the
    record has CPEs but none match, 'unanalysed' if it has none yet."""
    criteria = cpe_criteria(vuln_item)
    if not criteria:
        return 'unanalysed'
    prefixes = [p.lower() for p in prefixes]
    if any(c.startswith(p) for c in criteria for p in prefixes):
        return 'match'
    return 'no_match'


# ── OSV Client ────────────────────────────────────────────────────────────────

def query_osv(ecosystem: str, package: str, version: str) -> Optional[list]:
    """Return OSV advisories affecting exactly this package version.
    None means the query failed (so the dep is not reported as clean)."""
    body = {'package': {'name': package, 'ecosystem': ecosystem}, 'version': version}
    try:
        resp = requests.post(OSV_QUERY_URL, json=body, timeout=30)
        resp.raise_for_status()
        return resp.json().get('vulns', []) or []
    except requests.RequestException as e:
        logger.warning(f'OSV query failed for {ecosystem}:{package}@{version}: {e}')
        return None


def osv_to_finding(adv: dict, dep: dict, kev_catalog: dict) -> dict:
    """Build a finding from an OSV advisory, scored from NVD where possible."""
    aliases = adv.get('aliases', []) or []
    cve_id  = next((a for a in aliases if a.startswith('CVE-')), None)
    if adv.get('id', '').startswith('CVE-'):
        cve_id = adv['id']

    score, severity, score_source = None, 'UNKNOWN', None
    if cve_id:
        nvd = query_nvd_cve(cve_id)
        if nvd:
            score, severity = parse_cvss(nvd)
            if score is not None:
                score_source = 'nvd'
    if score is None:
        ghsa_sev = str((adv.get('database_specific') or {}).get('severity', '')).upper()
        if ghsa_sev in GHSA_SEVERITY_SCORE:
            score, severity = GHSA_SEVERITY_SCORE[ghsa_sev]
            score_source = 'ghsa-severity'

    display_id  = cve_id or adv.get('id', 'UNKNOWN')
    description = adv.get('summary') or adv.get('details') or 'No description'
    return {
        'cve_id':       display_id,
        'advisory_id':  adv.get('id'),
        'description':  description[:300],
        'score':        score,
        'severity':     severity,
        'score_source': score_source,
        'published':    (adv.get('published') or '')[:10],
        'is_kev':       display_id in kev_catalog,
        'kev_detail':   kev_catalog.get(display_id, {}),
        'dep_name':     dep['name'],
        'dep_context':  dep['risk_context'],
        'match_source': f"osv:{dep['ecosystem']}:{dep['package']}@{dep['version']}",
    }


# ── KEV Client ────────────────────────────────────────────────────────────────

def fetch_kev_catalog() -> dict:
    """Fetch CISA Known Exploited Vulnerabilities catalog."""
    try:
        resp = requests.get(KEV_URL, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        # Return as dict keyed by CVE ID for fast lookup
        return {v['cveID']: v for v in data.get('vulnerabilities', [])}
    except requests.RequestException as e:
        logger.warning(f'KEV fetch failed: {e}')
        return {}


# ── Scanner ───────────────────────────────────────────────────────────────────

def _passes_threshold(score: Optional[float], min_cvss: float) -> bool:
    return score is not None and score >= min_cvss


def scan_dependency_osv(dep: dict, kev_catalog: dict, min_cvss: float) -> tuple[Optional[list], list]:
    """Returns (findings, unconfirmed). findings is None if the query failed."""
    advisories = query_osv(dep['ecosystem'], dep['package'], dep['version'])
    if advisories is None:
        return None, []
    findings = []
    for adv in advisories:
        f = osv_to_finding(adv, dep, kev_catalog)
        # A KEV-listed advisory is always reported, whatever its score.
        if f['is_kev'] or _passes_threshold(f['score'], min_cvss):
            findings.append(f)
    return findings, []


def scan_dependency_cpe(dep: dict, kev_catalog: dict, days_back: int,
                        min_cvss: float) -> tuple[Optional[list], list]:
    """NVD keyword search, kept only when the CVE's CPEs name this product.
    findings is None if every NVD query for this dep failed."""
    findings, unconfirmed, seen = [], [], set()
    keywords = dep.get('nvd_keywords', [])
    failed = 0
    for keyword in keywords:
        vulns = query_nvd(keyword, days_back)
        if vulns is None:
            failed += 1
            continue
        for v in vulns:
            cve_id = v['cve']['id']
            if cve_id in seen:
                continue
            seen.add(cve_id)

            score, severity = parse_cvss(v)
            if not _passes_threshold(score, min_cvss) and cve_id not in kev_catalog:
                continue

            status = cpe_status(v, dep.get('cpe_prefixes', []))
            if status == 'no_match':
                logger.info(f'  drop {cve_id}: CPEs do not name {dep["name"]}')
                continue

            description = v['cve'].get('descriptions', [{}])[0].get('value', 'No description')
            entry = {
                'cve_id':       cve_id,
                'description':  description[:300],
                'score':        score,
                'severity':     severity,
                'published':    v['cve'].get('published', '')[:10],
                'is_kev':       cve_id in kev_catalog,
                'kev_detail':   kev_catalog.get(cve_id, {}),
                'dep_name':     dep['name'],
                'dep_context':  dep['risk_context'],
                'keyword':      keyword,
                'match_source': 'nvd-cpe' if status == 'match' else 'nvd-keyword-unanalysed',
            }
            # KEV-listed CVEs are never parked as unconfirmed.
            if status == 'match' or entry['is_kev']:
                findings.append(entry)
            else:
                unconfirmed.append(entry)
    if keywords and failed == len(keywords):
        return None, []
    return findings, unconfirmed


def scan_dependencies(deps: list, days_back: int = DAYS_BACK,
                      min_cvss: float = MIN_CVSS_SCORE) -> dict:
    """Scan all dependencies against OSV / NVD and KEV. Returns structured report."""
    logger.info(f'Fetching CISA KEV catalog...')
    kev_catalog = fetch_kev_catalog()
    logger.info(f'KEV catalog loaded: {len(kev_catalog)} entries')

    report = {
        'generated_at': datetime.utcnow().isoformat(),
        'scan_window_days': days_back,
        'total_deps': len(deps),
        'findings': [],
        'unconfirmed': [],
        'scan_errors': [],
        'summary': {
            'critical': 0,
            'high':     0,
            'medium':   0,
            'low':      0,
            'kev_hits': 0,
            'clean':    0,
            'unconfirmed': 0,
        }
    }

    for dep in deps:
        mode = dep.get('match', 'none')
        logger.info(f'Scanning: {dep["name"]} ({mode})')

        if mode == 'osv':
            dep_findings, dep_unconfirmed = scan_dependency_osv(dep, kev_catalog, min_cvss)
            if dep_findings is None:
                report['scan_errors'].append(dep['name'])
                continue
        elif mode == 'cpe':
            dep_findings, dep_unconfirmed = scan_dependency_cpe(dep, kev_catalog, days_back, min_cvss)
            if dep_findings is None:
                report['scan_errors'].append(dep['name'])
                continue
        else:
            dep_findings, dep_unconfirmed = [], []

        for f in dep_findings:
            sev = str(f['severity']).upper()
            if sev == 'CRITICAL':   report['summary']['critical'] += 1
            elif sev == 'HIGH':     report['summary']['high']     += 1
            elif sev == 'MEDIUM':   report['summary']['medium']   += 1
            else:                   report['summary']['low']      += 1
            if f['is_kev']:         report['summary']['kev_hits'] += 1

        if not dep_findings:
            report['summary']['clean'] += 1

        report['findings'].extend(dep_findings)
        report['unconfirmed'].extend(dep_unconfirmed)

    report['summary']['unconfirmed'] = len(report['unconfirmed'])

    # Sort: KEV first, then by CVSS score descending
    report['findings'].sort(key=lambda x: (not x['is_kev'], -(x['score'] or 0)))

    logger.info(
        f"Scan complete — {len(report['findings'])} findings | "
        f"Critical: {report['summary']['critical']} | "
        f"High: {report['summary']['high']} | "
        f"KEV: {report['summary']['kev_hits']} | "
        f"Unconfirmed: {report['summary']['unconfirmed']} | "
        f"Errors: {len(report['scan_errors'])}"
    )
    return report


# ── Email Alert ───────────────────────────────────────────────────────────────

def _extra_notes_html(report: dict) -> str:
    """Small notes for CVEs NVD has not analysed yet and for failed lookups."""
    parts = []
    unconfirmed = report.get('unconfirmed', [])
    if unconfirmed:
        ids = ', '.join(f"{u['cve_id']} ({u['dep_name']})" for u in unconfirmed[:10])
        parts.append(
            f"<p style='color:#7a96b0;font-size:12px;font-family:monospace;margin-top:16px;'>"
            f"Not counted, NVD has not analysed affected products yet: {ids}</p>")
    errors = report.get('scan_errors', [])
    if errors:
        parts.append(
            f"<p style='color:#f59e0b;font-size:12px;font-family:monospace;margin-top:8px;'>"
            f"Lookup failed, not checked this run: {', '.join(errors)}</p>")
    return ''.join(parts)


def build_email_html(report: dict) -> str:
    """Build HTML email body for vulnerability report."""
    findings  = report['findings']
    summary   = report['summary']
    scan_date = report['generated_at'][:10]
    total     = len(findings)

    if total == 0 and report.get('scan_errors'):
        status_color = '#f59e0b'
        status_text  = 'INCOMPLETE'
        status_desc  = 'No findings, but some dependencies could not be checked this run.'
    elif total == 0:
        status_color = '#10b981'
        status_text  = 'ALL CLEAR'
        status_desc  = 'No vulnerabilities found in your site dependencies this week.'
    elif summary['critical'] > 0 or summary['kev_hits'] > 0:
        status_color = '#ef4444'
        status_text  = 'ACTION REQUIRED'
        status_desc  = f'{total} vulnerabilit{"y" if total == 1 else "ies"} found — including critical or actively exploited issues.'
    else:
        status_color = '#f59e0b'
        status_text  = 'REVIEW RECOMMENDED'
        status_desc  = f'{total} vulnerabilit{"y" if total == 1 else "ies"} found — no critical issues, but review advised.'

    rows = ''
    for f in findings[:20]:  # Cap at 20 in email
        kev_badge = '<span style="background:#ef4444;color:#fff;padding:2px 8px;border-radius:20px;font-size:11px;font-weight:700;">KEV</span> ' if f['is_kev'] else ''
        sev_color = {
            'CRITICAL': '#ef4444',
            'HIGH':     '#f97316',
            'MEDIUM':   '#f59e0b',
            'LOW':      '#10b981',
        }.get(f['severity'].upper(), '#94a3b8')

        rows += f"""
        <tr style="border-bottom:1px solid #1e3a5f;">
          <td style="padding:12px 8px;">
            {kev_badge}<a href="https://nvd.nist.gov/vuln/detail/{f['cve_id']}"
               style="color:#00d4c8;text-decoration:none;font-family:monospace;">{f['cve_id']}</a>
          </td>
          <td style="padding:12px 8px;color:#94a3b8;font-size:13px;">{f['dep_name']}</td>
          <td style="padding:12px 8px;">
            <span style="color:{sev_color};font-weight:700;">{f['severity']}</span>
            <span style="color:#94a3b8;font-size:12px;"> ({f['score']})</span>
          </td>
          <td style="padding:12px 8px;color:#cbd5e1;font-size:13px;">{f['description'][:120]}...</td>
          <td style="padding:12px 8px;color:#64748b;font-size:12px;font-family:monospace;">{f['published']}</td>
        </tr>"""

    return f"""<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"/></head>
<body style="margin:0;padding:0;background:#020b18;font-family:'Segoe UI',sans-serif;">
  <div style="max-width:800px;margin:0 auto;padding:40px 20px;">

    <!-- Header -->
    <div style="margin-bottom:32px;">
      <div style="font-size:22px;font-weight:800;color:#f0f4f8;letter-spacing:-0.02em;">
        Sept<span style="color:#00d4c8;">Zen</span>
        <span style="font-size:14px;font-weight:400;color:#7a96b0;margin-left:12px;">Site Vulnerability Report</span>
      </div>
      <div style="font-family:monospace;font-size:12px;color:#7a96b0;margin-top:4px;">
        Scan date: {scan_date} · Window: last {report['scan_window_days']} days · septzen.com dependencies
      </div>
    </div>

    <!-- Status Banner -->
    <div style="background:{status_color}18;border:1px solid {status_color}44;border-radius:8px;padding:20px;margin-bottom:32px;">
      <div style="font-size:13px;font-family:monospace;font-weight:700;color:{status_color};letter-spacing:0.15em;margin-bottom:6px;">
        // {status_text}
      </div>
      <div style="color:#f0f4f8;font-size:15px;">{status_desc}</div>
    </div>

    <!-- Summary -->
    <div style="display:flex;gap:16px;margin-bottom:32px;flex-wrap:wrap;">
      <div style="flex:1;min-width:100px;background:#071628;border:1px solid #0e2845;border-radius:8px;padding:16px;text-align:center;">
        <div style="font-size:28px;font-weight:800;color:#ef4444;font-family:monospace;">{summary['critical']}</div>
        <div style="font-size:11px;color:#7a96b0;text-transform:uppercase;letter-spacing:0.1em;">Critical</div>
      </div>
      <div style="flex:1;min-width:100px;background:#071628;border:1px solid #0e2845;border-radius:8px;padding:16px;text-align:center;">
        <div style="font-size:28px;font-weight:800;color:#f97316;font-family:monospace;">{summary['high']}</div>
        <div style="font-size:11px;color:#7a96b0;text-transform:uppercase;letter-spacing:0.1em;">High</div>
      </div>
      <div style="flex:1;min-width:100px;background:#071628;border:1px solid #0e2845;border-radius:8px;padding:16px;text-align:center;">
        <div style="font-size:28px;font-weight:800;color:#f59e0b;font-family:monospace;">{summary['medium']}</div>
        <div style="font-size:11px;color:#7a96b0;text-transform:uppercase;letter-spacing:0.1em;">Medium</div>
      </div>
      <div style="flex:1;min-width:100px;background:#071628;border:1px solid #0e2845;border-radius:8px;padding:16px;text-align:center;">
        <div style="font-size:28px;font-weight:800;color:#ef4444;font-family:monospace;">{summary['kev_hits']}</div>
        <div style="font-size:11px;color:#7a96b0;text-transform:uppercase;letter-spacing:0.1em;">KEV Hits</div>
      </div>
      <div style="flex:1;min-width:100px;background:#071628;border:1px solid #0e2845;border-radius:8px;padding:16px;text-align:center;">
        <div style="font-size:28px;font-weight:800;color:#10b981;font-family:monospace;">{summary['clean']}</div>
        <div style="font-size:11px;color:#7a96b0;text-transform:uppercase;letter-spacing:0.1em;">Clean Deps</div>
      </div>
    </div>

    <!-- Findings Table -->
    {"<p style='color:#10b981;font-family:monospace;font-size:14px;'>✓ No vulnerabilities found in the scan window. All dependencies appear clean.</p>" if total == 0 else f'''
    <table style="width:100%;border-collapse:collapse;background:#071628;border:1px solid #0e2845;border-radius:8px;overflow:hidden;">
      <thead>
        <tr style="background:#0a1e35;">
          <th style="padding:12px 8px;text-align:left;font-family:monospace;font-size:11px;color:#00d4c8;letter-spacing:0.1em;text-transform:uppercase;">CVE ID</th>
          <th style="padding:12px 8px;text-align:left;font-family:monospace;font-size:11px;color:#00d4c8;letter-spacing:0.1em;text-transform:uppercase;">Dependency</th>
          <th style="padding:12px 8px;text-align:left;font-family:monospace;font-size:11px;color:#00d4c8;letter-spacing:0.1em;text-transform:uppercase;">Severity</th>
          <th style="padding:12px 8px;text-align:left;font-family:monospace;font-size:11px;color:#00d4c8;letter-spacing:0.1em;text-transform:uppercase;">Description</th>
          <th style="padding:12px 8px;text-align:left;font-family:monospace;font-size:11px;color:#00d4c8;letter-spacing:0.1em;text-transform:uppercase;">Published</th>
        </tr>
      </thead>
      <tbody>{rows}</tbody>
    </table>
    {"<p style='color:#7a96b0;font-size:12px;font-family:monospace;margin-top:8px;'>Showing top 20 of " + str(total) + " findings. Run locally for full report.</p>" if total > 20 else ""}
    '''}

    {_extra_notes_html(report)}

    <!-- Footer -->
    <div style="margin-top:40px;padding-top:20px;border-top:1px solid #0e2845;font-family:monospace;font-size:11px;color:#7a96b0;">
      <div>SeptZen Automated Vulnerability Watcher · septzen.com</div>
      <div style="margin-top:4px;">Sources: OSV.dev · NVD API (NIST) · CISA KEV Catalog · Min CVSS: {MIN_CVSS_SCORE}</div>
      <div style="margin-top:4px;">To adjust scan settings, edit VULN_DAYS_BACK and MIN_CVSS_SCORE in your .env</div>
    </div>

  </div>
</body>
</html>"""


def send_alert_email(report: dict, dry_run: bool = False) -> bool:
    """Send vulnerability report email."""
    findings = report['findings']
    summary  = report['summary']
    total    = len(findings)

    subject_prefix = '🔴' if (summary['critical'] > 0 or summary['kev_hits'] > 0) else '🟡' if (total > 0 or report.get('scan_errors')) else '🟢'
    subject = f"{subject_prefix} SeptZen Site Vuln Report — {total} finding{'s' if total != 1 else ''} ({report['generated_at'][:10]})"

    html_body = build_email_html(report)

    if dry_run:
        logger.info(f'[DRY RUN] Would send email: "{subject}" to {ALERT_TO_EMAIL}')
        logger.info(f'[DRY RUN] Findings: {total} | Critical: {summary["critical"]} | KEV: {summary["kev_hits"]}')
        return True

    if not all([SMTP_USER, SMTP_PASSWORD, ALERT_TO_EMAIL]):
        logger.error('Email not configured. Set SMTP_USER, SMTP_PASSWORD, ALERT_TO_EMAIL in .env')
        return False

    try:
        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From']    = f'{ALERT_FROM_NAME} <{SMTP_USER}>'
        msg['To']      = ALERT_TO_EMAIL
        msg.attach(MIMEText(html_body, 'html'))

        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.ehlo()
            server.starttls()
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.sendmail(SMTP_USER, ALERT_TO_EMAIL, msg.as_string())

        logger.info(f'Email sent to {ALERT_TO_EMAIL}: {subject}')
        return True

    except Exception as e:
        logger.error(f'Email send failed: {e}')
        return False


# ── Report output for dashboard ───────────────────────────────────────────────

def save_report(report: dict, path: str):
    """Save JSON report for dashboard consumption."""
    with open(path, 'w') as f:
        json.dump(report, f, indent=2, default=str)
    logger.info(f'Report saved to {path}')


# ── CLI ───────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description='SeptZen site dependency vulnerability watcher')
    parser.add_argument('--dry-run',  action='store_true', help='Check without sending email')
    parser.add_argument('--output',   type=str, default='vuln-report.json', help='JSON report output path')
    parser.add_argument('--days',     type=int, default=DAYS_BACK, help=f'Days back to scan (default: {DAYS_BACK})')
    parser.add_argument('--min-cvss', type=float, default=MIN_CVSS_SCORE, help=f'Minimum CVSS score (default: {MIN_CVSS_SCORE})')
    parser.add_argument('--no-email', action='store_true', help='Skip email, just generate report')
    args = parser.parse_args()

    logger.info('=' * 60)
    logger.info('SeptZen Site Dependency Vulnerability Watcher')
    logger.info(f'Scanning {len(SITE_DEPENDENCIES)} dependencies | Last {args.days} days | Min CVSS {args.min_cvss}')
    logger.info('=' * 60)

    report = scan_dependencies(SITE_DEPENDENCIES, days_back=args.days, min_cvss=args.min_cvss)
    save_report(report, args.output)

    if not args.no_email:
        send_alert_email(report, dry_run=args.dry_run)

    # Exit code 1 if critical or KEV findings — useful for CI/CD gating
    if report['summary']['critical'] > 0 or report['summary']['kev_hits'] > 0:
        logger.warning('Critical or KEV vulnerabilities found — exit code 1')
        sys.exit(1)

    logger.info('Scan complete.')
    sys.exit(0)


if __name__ == '__main__':
    main()
