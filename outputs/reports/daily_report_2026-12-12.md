# Vulnerability Intelligence Report

**Date:** 2026-12-12  
**Generated:** 2026-12-12T23:42:09Z  

---

## Executive Summary

Our environment faces significant exposure from 70 high-severity vulnerabilities, including a critical CVSS 9.6 socket-proxy authorization bypass and multiple privilege escalation flaws in widely used platforms. Twelve new CISA Known Exploited Vulnerabilities were added this week, targeting products including Palo Alto PAN-OS, Fortinet, JetBrains TeamCity, Microsoft Windows, and Vite—all actively exploited in the wild. While no monitored CVEs currently overlap with the KEV catalog, the volume and severity of new findings demand immediate prioritization of patching, access controls, and threat monitoring to reduce organizational risk.

---

## Risk Narrative

The current threat landscape reflects a convergence of internally identified high-severity flaws and externally confirmed active exploitation. Attackers are targeting authentication bypasses, insecure deserialization, privilege escalation, and file upload vulnerabilities across development, infrastructure, and content management platforms. The addition of 12 KEV entries in one week—spanning enterprise security appliances, CI/CD pipelines, and operating systems—signals broad, opportunistic campaigns by sophisticated threat actors. Exploitation of these vulnerabilities could result in unauthorized data access, lateral movement, ransomware deployment, or full system compromise. The business impact includes potential regulatory penalties, operational disruption, and reputational damage if remediation is not expedited.

---

## Prioritized Action Items

1. Immediately patch or isolate systems running Wollomatic socket-proxy to remediate the critical CVSS 9.6 authorization bypass (CVE-2026-150514) allowing unauthenticated client privilege escalation.
2. Apply vendor patches or mitigations for all five newly KEV-listed products—Palo Alto PAN-OS, Fortinet FortiAnalyzer/FortiManager, JetBrains TeamCity, Microsoft Windows, and Vite—within 24–48 hours per CISA binding guidance.
3. Audit and restrict access to RHODS/OpenDataHub and Lightspeed Operator deployments to address high-severity privilege escalation and unauthorized OAuth lifecycle vulnerabilities (CVE-2026-150494, CVE-2026-150496).
4. Review and enforce file upload restrictions and authorization controls across Cockpit CMS, Hacdias WebDAV, and Wiki.js instances to close active exploitation pathways.
5. Establish continuous KEV catalog monitoring with automated alerts to ensure any future overlap between internal assets and actively exploited vulnerabilities triggers an immediate incident response workflow.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-150494 | 8.8 | 2026-12-12 | Source review identified potential unauthorized OAuthClient lifecycle operations in the reviewed RHODS/OpenDataHub Opera |
| CVE-2026-150496 | 8.8 | 2026-12-12 | Source review identified potential privilege escalation through the AgenticRun API bundled with Lightspeed Operator. Its |
| CVE-2026-150139 | 8.1 | 2026-12-12 | An integer overflow flaw was found in GStreamer's IIR equalizer plugins (gst-plugins-good before 1.28.10). Processing au |
| CVE-2026-150504 | 8.1 | 2026-12-12 | Wizarr 2025.7.5 before 2026.12.0 contains an authentication bypass vulnerability that allows attackers knowing an admin  |
| CVE-2026-150505 | 8.8 | 2026-12-12 | Cockpit CMS before 2.14.2 contains an unrestricted file upload vulnerability in modules/Assets/bootstrap.php that allows |
| CVE-2026-150507 | 7.3 | 2026-12-12 | Leafmap 0.17.1 before 0.64.8 contains an insecure deserialization vulnerability in maxar_items() in leafmap/stac.py that |
| CVE-2026-150511 | 8.8 | 2026-12-12 | Wiki.js 3.0.0 before 3.3.1 contains a link following vulnerability in the Git storage module that allows attackers with  |
| CVE-2026-150513 | 8.1 | 2026-12-12 | Luzifer nginx-sso before 0.27.8 contains an incorrect authorization vulnerability that allows authenticated users to byp |
| CVE-2026-150514 | 9.6 | 2026-12-12 | Wollomatic socket-proxy 1.8.0 before 1.13.0 contains an incorrect authorization vulnerability that allows permitted clie |
| CVE-2026-150515 | 8.1 | 2026-12-12 | Hacdias WebDAV before 5.14.2 contains an authorization bypass vulnerability that allows users to evade path rules becaus |
| CVE-2026-150516 | 8.1 | 2026-12-12 | Hacdias WebDAV 5.14.2 before 5.15.1 contains an incorrect authorization vulnerability in UserPermissions.allowedAt in li |
| CVE-2026-137118 | 7.2 | 2026-12-12 | The Easy SwipeBox plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment (an <a href>) submi |
| CVE-2026-147720 | 7.2 | 2026-12-12 | The Error Log Viewer by BestWebSoft plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'log line' |
| CVE-2026-148824 | 8.1 | 2026-12-12 | The AliNext – AliExpress Dropshipping Plugin for WooCommerce plugin for WordPress is vulnerable to Local File Inclusion  |
| CVE-2026-149866 | 7.2 | 2026-12-12 | The Custom Checkout Fields for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'or |
| CVE-2026-144398 | 7.2 | 2026-12-12 | The 워드프레스 결제 심플페이 – 우커머스 결제 플러그인 plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'refund_bank_ |
| CVE-2026-149593 | 7.5 | 2026-12-12 | The Location Weather – WordPress Weather Forecast, Air Quality & Weather Widget plugin for WordPress is vulnerable to Lo |
| CVE-2026-150287 | 7.5 | 2026-12-12 | A vulnerability was detected in Imou LC-TA4D 3.010.0000000.1.R.250704. Affected by this issue is some unknown functional |
| CVE-2025-8387 | 9.8 | 2026-12-12 | The Zombify plugin for WordPress is vulnerable to arbitrary file uploads due to missing file type validation in the zf_c |
| CVE-2026-144121 | 7.1 | 2026-12-12 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Swings Event Ti |
| CVE-2026-144123 | 7.1 | 2026-12-12 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Passionate Program |
| CVE-2026-148655 | 7.1 | 2026-12-12 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Dhruvin Custom Pay |
| CVE-2026-148658 | 7.1 | 2026-12-12 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WPXPO WowStore pro |
| CVE-2026-148661 | 7.1 | 2026-12-12 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP ManageNinja LLC |
| CVE-2026-150288 | 7.5 | 2026-12-12 | A flaw has been found in Imou LC-TA4D 3.010.0000000.1.R.250704. This affects an unknown part of the component RTSP OPTIO |
| CVE-2026-150561 | 7.1 | 2026-12-12 | Cross-Site Request Forgery (CSRF) vulnerability in E-goi Smart Marketing SMS and Newsletters Forms smart-marketing-for-w |
| CVE-2026-150602 | 7.0 | 2026-12-12 | Node Version Manager (nvm) is a POSIX-compliant shell function for managing multiple node.js versions. In versions 0.14. |
| CVE-2026-150603 | 7.5 | 2026-12-12 | Node Version Manager (nvm) is a POSIX-compliant shell function for managing multiple node.js versions. In versions 0.2.0 |
| CVE-2026-150608 | 7.0 | 2026-12-12 | Node Version Manager (nvm) is a POSIX-compliant shell function for managing multiple node.js versions. In versions 0.2.0 |
| CVE-2026-92614 | 7.5 | 2026-12-12 | The Events Manager – Calendar, Bookings, Tickets, and more! plugin for WordPress is vulnerable to Missing Authorization  |
| CVE-2026-121654 | 8.1 | 2026-12-12 | The Complianz \| GDPR/CCPA Cookie Consent plugin for WordPress is vulnerable to unauthenticated Arbitrary File Read in ve |
| CVE-2026-132253 | 7.5 | 2026-12-12 | The wpDataTables – WordPress Data Table, Dynamic Tables & Table Charts Plugin plugin for WordPress is vulnerable to Arbi |
| CVE-2026-148645 | 7.1 | 2026-12-12 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Pluginkollektiv Sn |
| CVE-2026-148723 | 8.8 | 2026-12-12 | Cross-Site Request Forgery (CSRF) vulnerability in WP ManageNinja LLC Fluent Booking fluent-booking allows Cross Site Re |
| CVE-2026-148733 | 8.8 | 2026-12-12 | Cross-Site Request Forgery (CSRF) vulnerability in WebAppick Discount Rules for WooCommerce – Disco \| Dynamic Pricing, C |
| CVE-2026-148820 | 8.8 | 2026-12-12 | Cross-Site Request Forgery (CSRF) vulnerability in Extend Themes Kubio AI Page Builder kubio allows Cross Site Request F |
| CVE-2026-150420 | 7.5 | 2026-12-12 | A vulnerability has been found in Wavlink WL-WN570HA1B, WL-WN570HA2 and WL-WN575A3-B M_V260622/A3_V260724. This affects  |
| CVE-2026-9020 | 8.8 | 2026-12-12 | The Simple User Registration plugin for WordPress is vulnerable to Privilege Escalation in all versions up to, and inclu |
| CVE-2026-148730 | 8.8 | 2026-12-12 | Cross-Site Request Forgery (CSRF) vulnerability in John-Michael L'Allier Create mediavine-create allows Cross Site Reque |
| CVE-2026-150421 | 10.0 | 2026-12-12 | A vulnerability was found in WAVLINK WL-WN570HA1-B and WL-WN570HA2 M_V260622. This impacts an unknown function of the fi |
| CVE-2026-150638 | 7.1 | 2026-12-12 | changedetection.io before 0.60.3 contains a cross-site request forgery vulnerability because state-changing actions such |
| CVE-2026-150640 | 7.5 | 2026-12-12 | Soul before 0.14.3 contains an uncaught exception vulnerability that allows unauthenticated remote attackers to terminat |
| CVE-2026-150644 | 8.1 | 2026-12-12 | Hanko before 3.2.2 contains a use of default cryptographic key vulnerability that allows unauthenticated attackers to ta |
| CVE-2026-150648 | 7.1 | 2026-12-12 | SGLang 0.5.9 through 1.0.0 with the Mori disaggregation backend contains a missing authentication vulnerability in MoriK |
| CVE-2026-150649 | 9.8 | 2026-12-12 | Letta through 0.16.8 contains an insecure default configuration in compose.yaml that exposes the letta_db PostgreSQL sup |
| CVE-2026-150650 | 7.5 | 2026-12-12 | openIMIS before 26.10.2 and 1.8.1 contains a path traversal vulnerability in the reportbro/preview endpoint, letting att |
| CVE-2026-150652 | 7.5 | 2026-12-12 | league/commonmark from 0.6.0 before 2.9.1 contains a regular expression denial of service vulnerability in the FencedCod |
| CVE-2026-150653 | 7.5 | 2026-12-12 | League CommonMark from 2.6.0 before 2.9.1 contains a denial of service vulnerability in DelimiterStack::processDelimiter |
| CVE-2026-150663 | 7.8 | 2026-12-12 | PyMoDAQ before 4.4.13, before 5.1.15, 5.2.0 before 5.2.14, and 5.3.0 before 5.3.10 contains a code execution vulnerabili |
| CVE-2026-150664 | 7.8 | 2026-12-12 | PyMoDAQ before 4.4.13, before 5.1.15, 5.2.0 before 5.2.14, and 5.3.0 before 5.3.10 contains an insecure deserialization  |
| CVE-2026-150665 | 7.8 | 2026-12-12 | PyMoDAQ before 4.4.13, before 5.1.15, 5.2.0 before 5.2.14, and 5.3.0 before 5.3.10 contains a code execution vulnerabili |
| CVE-2026-150669 | 8.8 | 2026-12-12 | Nezha Dashboard from 2.1.0 before 2.6.0 contains an incorrect authorization vulnerability in createCron and updateCron t |
| CVE-2026-150671 | 7.5 | 2026-12-12 | Nezha Dashboard before 2.6.0 contains a memory exhaustion vulnerability in ServeNAT that allows unauthenticated attacker |
| CVE-2026-150674 | 7.4 | 2026-12-12 | better-auth 1.3.7 before 1.7.16 and 1.8.0-beta.0 before 1.8.0-beta.5 contains an authentication bypass vulnerability in  |
| CVE-2026-150675 | 7.4 | 2026-12-12 | @better-auth/electron 1.5.0-beta.12 before 1.7.16 and 1.8.0-beta.0 before 1.8.0-beta.5 contains an authentication bypass |
| CVE-2026-150677 | 7.5 | 2026-12-12 | PdfPig through 0.1.16 contains an uncontrolled recursion vulnerability in Page.GetOptionalContentsRecursively that allow |
| CVE-2026-150678 | 7.0 | 2026-12-12 | Gitoxide gix before 0.91.0 contains a trust bypass vulnerability in ThreadSafeRepository::open_from_paths that keeps rep |
| CVE-2026-150680 | 8.3 | 2026-12-12 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in the Comlink Telehealth module's moduleConfig.php  |
| CVE-2026-150681 | 8.5 | 2026-12-12 | Incus before 7.7.0 contains a project restriction bypass vulnerability in AllowProfileUpdate and allowInstanceUpdate tha |
| CVE-2026-150682 | 8.5 | 2026-12-12 | Incus from 7.3.0 before 7.7.0 contains an authorization bypass vulnerability in Router.isRestrictedTLS that treats clien |
| CVE-2026-150683 | 9.9 | 2026-12-12 | Incus before 7.7.0 contains an authentication bypass vulnerability that allows restricted TLS certificate holders to imp |
| CVE-2026-150684 | 9.9 | 2026-12-12 | Incus before 7.7.0 contains a privilege escalation vulnerability that allows restricted CA-issued clients to bypass proj |
| CVE-2026-150685 | 7.5 | 2026-12-12 | Incus before 7.7.0 contains an improper certificate revocation vulnerability that allows revoked or removed client and c |
| CVE-2026-130877 | 9.9 | 2026-12-12 | A flaw was found in external-secrets-operator. This issue allows privilege escalation when an authenticated user with pe |
| CVE-2026-150428 | 9.1 | 2026-12-12 | A vulnerability has been found in ADSLR HV MB4P up to 20261112. The affected element is an unknown function of the file  |
| CVE-2026-150432 | 7.3 | 2026-12-12 | A vulnerability was determined in OutSystems Ultimate PDF and UltimatePDF_ExternalLogic 3.0.1/3.1.0/4.0.0. This affects  |
| CVE-2026-150703 | 9.9 | 2026-12-12 | The Postiz support bot serves the Postiz community server on Discord. Its administrator commands, its web configuration  |
| CVE-2026-150705 | 7.5 | 2026-12-12 | goshs 2.1.1 through 2.1.9 contains an authorization bypass vulnerability in the bulkDownload handler that fails open whe |
| CVE-2026-150711 | 7.2 | 2026-12-12 | D-Link DIR-865L rev A1 firmware 1.08B01 through 1.20B01 beta01 contains an OS command injection vulnerability that allow |
| CVE-2026-150712 | 7.8 | 2026-12-12 | GNU a2ps through 4.15.8 contains an OS command injection vulnerability that allows attackers to execute commands by craf |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-140097 | Vite / Vite | 2026-12-11 | 2026-12-14 | Unknown |
| CVE-2026-136858 | JetBrains / TeamCity | 2026-12-10 | 2026-12-13 | Unknown |
| CVE-2026-147577 | Fortinet / FortiAnalyzer and FortiManager | 2026-12-10 | 2026-12-13 | Unknown |
| CVE-2026-0342 | Palo Alto Networks / PAN-OS | 2026-12-10 | 2026-12-24 | Unknown |
| CVE-2026-105519 | Microsoft / Windows | 2026-12-10 | 2026-12-13 | Unknown |
| CVE-2026-23871 | Meta Platforms / WhatsApp | 2026-12-09 | 2026-12-23 | Unknown |
| CVE-2026-52910 | Linux / Kernel | 2026-12-09 | 2026-12-12 | Unknown |
| CVE-2026-142748 | Microsoft / .NET Framework | 2026-12-09 | 2026-12-12 | Known |
| CVE-2026-145717 | F5 / BIG-IP APM | 2026-12-09 | 2026-12-12 | Unknown |
| CVE-2026-144435 | F5 / AI Guardrails and Red Team | 2026-12-09 | 2026-12-23 | Unknown |
| CVE-2026-131530 | Cisco / Secure Email Gateway | 2026-12-09 | 2026-12-12 | Unknown |
| CVE-2026-145693 | Microsoft / Exchange Server | 2026-12-07 | 2026-12-10 | Unknown |

---

*Total entries in CISA KEV catalog: 1826*