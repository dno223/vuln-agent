"""
Unit tests for the SeptZen site dependency watcher.

Fixtures mirror the false positives seen in December 2026, so the matching
rules stay honest. All HTTP is mocked.
"""

import unittest
from unittest.mock import MagicMock, patch

import site_watcher as sw


def nvd_item(cve_id, score=6.5, severity='MEDIUM', cpes=None, desc='desc'):
    item = {
        'cve': {
            'id': cve_id,
            'published': '2026-12-08T00:00:00.000',
            'descriptions': [{'lang': 'en', 'value': desc}],
            'metrics': {'cvssMetricV31': [{'cvssData': {'baseScore': score, 'baseSeverity': severity}}]},
        }
    }
    if cpes is not None:
        item['cve']['configurations'] = [
            {'nodes': [{'cpeMatch': [{'vulnerable': True, 'criteria': c} for c in cpes]}]}
        ]
    return item


def resp(json_data):
    r = MagicMock()
    r.json.return_value = json_data
    r.raise_for_status.return_value = None
    return r


EMAILJS = next(d for d in sw.SITE_DEPENDENCIES if d['name'] == 'EmailJS Browser SDK')
CF_PAGES = next(d for d in sw.SITE_DEPENDENCIES if d['name'] == 'Cloudflare Pages')
CF_DNS = next(d for d in sw.SITE_DEPENDENCIES if d['name'] == 'Cloudflare DNS over HTTPS API')


class TestDependencyConfig(unittest.TestCase):
    def test_every_dep_has_a_known_match_mode(self):
        for d in sw.SITE_DEPENDENCIES:
            self.assertIn(d.get('match'), ('osv', 'cpe', 'none'), d['name'])

    def test_emailjs_is_pinned_to_the_exact_site_version(self):
        self.assertEqual(EMAILJS['match'], 'osv')
        self.assertEqual(EMAILJS['package'], '@emailjs/browser')
        self.assertEqual(EMAILJS['version'], '4.4.1')


class TestCpeStatus(unittest.TestCase):
    prefixes = ['cpe:2.3:a:cloudflare:']

    def test_match(self):
        v = nvd_item('CVE-X', cpes=['cpe:2.3:a:cloudflare:warp:*:*:*:*:*:*:*:*'])
        self.assertEqual(sw.cpe_status(v, self.prefixes), 'match')

    def test_no_match_for_other_vendor(self):
        v = nvd_item('CVE-X', cpes=['cpe:2.3:a:eleith:emailjs:*:*:*:*:*:node.js:*:*'])
        self.assertEqual(sw.cpe_status(v, self.prefixes), 'no_match')

    def test_unanalysed_when_no_configurations(self):
        self.assertEqual(sw.cpe_status(nvd_item('CVE-X'), self.prefixes), 'unanalysed')


class TestOsvMatching(unittest.TestCase):
    @patch('site_watcher.requests.post')
    def test_queries_osv_with_exact_package_and_version(self, mock_post):
        mock_post.return_value = resp({})
        findings, _ = sw.scan_dependency_osv(EMAILJS, {}, 5.0)
        self.assertEqual(findings, [])
        body = mock_post.call_args.kwargs['json']
        self.assertEqual(body, {'package': {'name': '@emailjs/browser', 'ecosystem': 'npm'},
                                'version': '4.4.1'})

    @patch('site_watcher.requests.get')
    @patch('site_watcher.requests.post')
    def test_real_advisory_is_reported_with_nvd_score(self, mock_post, mock_get):
        mock_post.return_value = resp({'vulns': [{
            'id': 'GHSA-aaaa-bbbb-cccc', 'aliases': ['CVE-2099-0001'],
            'summary': 'XSS in @emailjs/browser', 'published': '2099-01-02T00:00:00Z',
        }]})
        mock_get.return_value = resp({'vulnerabilities': [nvd_item('CVE-2099-0001', 7.1, 'HIGH')]})
        findings, _ = sw.scan_dependency_osv(EMAILJS, {}, 5.0)
        self.assertEqual(len(findings), 1)
        f = findings[0]
        self.assertEqual((f['cve_id'], f['score'], f['severity'], f['score_source']),
                         ('CVE-2099-0001', 7.1, 'HIGH', 'nvd'))
        self.assertEqual(f['match_source'], 'osv:npm:@emailjs/browser@4.4.1')

    @patch('site_watcher.requests.get')
    @patch('site_watcher.requests.post')
    def test_ghsa_severity_fallback_without_cve(self, mock_post, mock_get):
        mock_post.return_value = resp({'vulns': [{
            'id': 'GHSA-zzzz-yyyy-xxxx', 'database_specific': {'severity': 'MODERATE'},
        }]})
        findings, _ = sw.scan_dependency_osv(EMAILJS, {}, 5.0)
        mock_get.assert_not_called()
        self.assertEqual((findings[0]['score'], findings[0]['severity']), (5.5, 'MEDIUM'))

    @patch('site_watcher.requests.post')
    def test_query_failure_is_not_clean(self, mock_post):
        mock_post.side_effect = sw.requests.RequestException('boom')
        findings, _ = sw.scan_dependency_osv(EMAILJS, {}, 5.0)
        self.assertIsNone(findings)


class TestCpeMatching(unittest.TestCase):
    @patch('site_watcher.query_nvd')
    def test_dec_2026_false_positives_are_dropped(self, mock_nvd):
        # WordPress media plugin CVE (hit on "cloudflare pages") and DockPanel
        # CVE (hit on "cloudflare dns"): both name other vendors in their CPEs.
        mock_nvd.return_value = [
            nvd_item('CVE-2026-128114', 7.2, 'HIGH',
                     cpes=['cpe:2.3:a:mediacloud:media_cloud:*:*:*:*:*:wordpress:*:*']),
            nvd_item('CVE-2026-147503', 6.5, 'MEDIUM',
                     cpes=['cpe:2.3:a:dockpanel:dockpanel:*:*:*:*:*:*:*:*']),
        ]
        for dep in (CF_PAGES, CF_DNS):
            findings, unconfirmed = sw.scan_dependency_cpe(dep, {}, 7, 5.0)
            self.assertEqual((findings, unconfirmed), ([], []), dep['name'])

    @patch('site_watcher.query_nvd')
    def test_cloudflare_cpe_is_reported(self, mock_nvd):
        mock_nvd.return_value = [nvd_item('CVE-2099-0002', 8.1, 'HIGH',
                                          cpes=['cpe:2.3:a:cloudflare:wrangler:*:*:*:*:*:node.js:*:*'])]
        findings, _ = sw.scan_dependency_cpe(CF_PAGES, {}, 7, 5.0)
        self.assertEqual([f['cve_id'] for f in findings], ['CVE-2099-0002'])
        self.assertEqual(findings[0]['match_source'], 'nvd-cpe')

    @patch('site_watcher.query_nvd')
    def test_unanalysed_cve_is_parked_not_counted(self, mock_nvd):
        mock_nvd.return_value = [nvd_item('CVE-2099-0003', 6.0, 'MEDIUM')]
        findings, unconfirmed = sw.scan_dependency_cpe(CF_PAGES, {}, 7, 5.0)
        self.assertEqual(findings, [])
        self.assertEqual([u['cve_id'] for u in unconfirmed], ['CVE-2099-0003'])

    @patch('site_watcher.query_nvd')
    def test_unanalysed_kev_cve_is_still_a_finding(self, mock_nvd):
        mock_nvd.return_value = [nvd_item('CVE-2099-0004', 6.0, 'MEDIUM')]
        findings, unconfirmed = sw.scan_dependency_cpe(CF_PAGES, {'CVE-2099-0004': {}}, 7, 5.0)
        self.assertEqual([f['cve_id'] for f in findings], ['CVE-2099-0004'])
        self.assertEqual(unconfirmed, [])

    @patch('site_watcher.query_nvd', return_value=None)
    def test_nvd_failure_is_not_clean(self, _nvd):
        findings, _ = sw.scan_dependency_cpe(CF_PAGES, {}, 7, 5.0)
        self.assertIsNone(findings)

    @patch('site_watcher.query_nvd')
    def test_duplicate_across_keywords_counted_once(self, mock_nvd):
        mock_nvd.return_value = [nvd_item('CVE-2099-0005', 9.8, 'CRITICAL',
                                          cpes=['cpe:2.3:a:cloudflare:pages:*:*:*:*:*:*:*:*'])]
        findings, _ = sw.scan_dependency_cpe(CF_PAGES, {}, 7, 5.0)  # two keywords
        self.assertEqual(len(findings), 1)


class TestScanDependencies(unittest.TestCase):
    @patch('site_watcher.fetch_kev_catalog', return_value={})
    @patch('site_watcher.query_nvd')
    @patch('site_watcher.requests.post')
    def test_dec_5_emailjs_scenario_is_clean(self, mock_post, mock_nvd, _kev):
        # NVD keyword "emailjs" would return the eleith/emailjs CVE, but the
        # browser SDK is now checked through OSV only.
        mock_post.return_value = resp({})
        mock_nvd.return_value = [nvd_item('CVE-2026-138293', 6.5, 'MEDIUM',
                                          cpes=['cpe:2.3:a:eleith:emailjs:*:*:*:*:*:node.js:*:*'])]
        report = sw.scan_dependencies(sw.SITE_DEPENDENCIES, days_back=7, min_cvss=5.0)
        self.assertEqual(report['findings'], [])
        self.assertEqual(report['summary']['clean'], len(sw.SITE_DEPENDENCIES))
        for call in mock_nvd.call_args_list:
            self.assertNotIn('emailjs', call.args[0])

    @patch('site_watcher.fetch_kev_catalog', return_value={})
    @patch('site_watcher.query_nvd', return_value=[])
    @patch('site_watcher.requests.post')
    def test_osv_failure_reported_as_error_and_email_flags_it(self, mock_post, _nvd, _kev):
        mock_post.side_effect = sw.requests.RequestException('down')
        report = sw.scan_dependencies(sw.SITE_DEPENDENCIES, days_back=7, min_cvss=5.0)
        self.assertEqual(report['scan_errors'], ['EmailJS Browser SDK'])
        self.assertEqual(report['summary']['clean'], len(sw.SITE_DEPENDENCIES) - 1)
        html = sw.build_email_html(report)
        self.assertIn('INCOMPLETE', html)
        self.assertIn('EmailJS Browser SDK', html)

    @patch('site_watcher.fetch_kev_catalog', return_value={})
    @patch('site_watcher.query_nvd', return_value=[])
    @patch('site_watcher.requests.post')
    def test_min_cvss_is_respected(self, mock_post, _nvd, _kev):
        mock_post.return_value = resp({'vulns': [{
            'id': 'GHSA-low', 'database_specific': {'severity': 'LOW'}}]})
        self.assertEqual(sw.scan_dependencies(sw.SITE_DEPENDENCIES, 7, min_cvss=5.0)['findings'], [])
        self.assertEqual(len(sw.scan_dependencies(sw.SITE_DEPENDENCIES, 7, min_cvss=2.0)['findings']), 1)


if __name__ == '__main__':
    unittest.main()
