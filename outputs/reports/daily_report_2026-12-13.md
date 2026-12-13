# Vulnerability Intelligence Report

**Date:** 2026-12-13  
**Generated:** 2026-12-13T23:29:30Z  

---

## Executive Summary

Our environment faces significant exposure from 75 high-severity vulnerabilities, including two rated CVSS 10.0 affecting NASA Core Flight System and BlackVue K970X Plus. Additionally, 12 new entries were added to the CISA Known Exploited Vulnerabilities catalog this week, targeting widely deployed platforms including Palo Alto Networks PAN-OS, Fortinet, JetBrains TeamCity, Microsoft Windows, and Vite. While no monitored CVEs currently match the KEV catalog, the volume and severity of new disclosures demand immediate attention. Organizations should prioritize patching internet-facing and critical infrastructure systems to reduce exploitation risk.

---

## Risk Narrative

The current threat landscape reflects accelerating exploitation of enterprise and embedded system vulnerabilities. Two CVSS 10.0 flaws represent worst-case scenarios allowing full system compromise without authentication. The 12 new KEV additions signal active, real-world exploitation of mainstream platforms like Windows and PAN-OS, which are prevalent across most enterprise environments. Threat actors routinely exploit KEV-listed vulnerabilities within hours of disclosure. Missing authentication flaws, integer overflows, and authorization bypasses across the remaining high-severity CVEs further expand the attack surface. Business risks include data breaches, ransomware deployment, operational disruption, and regulatory non-compliance, particularly if critical infrastructure or customer-facing systems are compromised.

---

## Prioritized Action Items

1. Immediately patch or isolate systems affected by CVSS 10.0 vulnerabilities CVE-2026-150454 and CVE-2026-150458 to prevent critical remote compromise.
2. Apply available patches for all five newly KEV-listed products—Palo Alto PAN-OS, Fortinet FortiAnalyzer/FortiManager, JetBrains TeamCity, Microsoft Windows, and Vite—within 24-48 hours.
3. Conduct an urgent asset inventory to confirm whether any BlackVue, Microweber, or OutSystems components are deployed and exposed to untrusted networks.
4. Implement enhanced monitoring and anomaly detection across all systems running software referenced in this week's KEV additions to detect active exploitation attempts.
5. Establish a recurring weekly vulnerability review process to track new KEV entries and ensure monitored CVE lists remain current and comprehensive.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-150439 | 7.3 | 2026-12-13 | A vulnerability was detected in OutSystems Ultimate PDF up to 15.0.1. Affected is an unknown function of the file /Ultim |
| CVE-2026-150440 | 7.3 | 2026-12-13 | A flaw has been found in PromtEngineer localGPT-Vision up to f9fa76c55a8b512a2dd3e23e00bb864994acecbe. Affected by this  |
| CVE-2026-150454 | 10.0 | 2026-12-13 | A vulnerability has been found in NASA Core Flight System up to 7.0.2-rc2-oss. Affected by this issue is the function TO |
| CVE-2026-150456 | 7.3 | 2026-12-13 | A vulnerability was determined in Microweber up to 2.0.20. This vulnerability affects unknown code. Executing a manipula |
| CVE-2026-150457 | 8.8 | 2026-12-13 | A vulnerability was identified in BlackVue DR590X-2CH 1.010. This issue affects some unknown processing of the file /mnt |
| CVE-2026-150458 | 10.0 | 2026-12-13 | A security flaw has been discovered in BlackVue K970X Plus 1.003. Impacted is the function main of the file /res/System/ |
| CVE-2026-150462 | 7.3 | 2026-12-13 | A vulnerability was detected in code-projects Inventory Management System 1.0. This affects an unknown function of the f |
| CVE-2026-150761 | 7.6 | 2026-12-13 | SpeexDSP through 1.2.1 contains an integer overflow vulnerability in update_filter() in libspeexdsp/resample.c that allo |
| CVE-2026-150763 | 7.1 | 2026-12-13 | ntfy before 2.38.2 contains an incorrect authorization vulnerability in otherAccessCount() that allows authenticated use |
| CVE-2026-150765 | 7.1 | 2026-12-13 | changedetection.io before 0.71.3 contains a permissive cross-origin resource sharing vulnerability that allows malicious |
| CVE-2026-151019 | 7.0 | 2026-12-13 | FFmpeg through 9.1 contains a heap out-of-bounds write vulnerability in filter_frame() in libavfilter/f_drawgraph.c that |
| CVE-2026-151021 | 7.0 | 2026-12-13 | FFmpeg through 9.1 contains a heap out-of-bounds write vulnerability in the remap slice functions in libavfilter/vf_v360 |
| CVE-2026-151025 | 7.0 | 2026-12-13 | FFmpeg 3.0 through 9.1 contains a heap out-of-bounds access vulnerability in filter_frame() in libavfilter/vf_stereo3d.c |
| CVE-2026-151029 | 7.0 | 2026-12-13 | FFmpeg through 9.1 contains a heap out-of-bounds write vulnerability in plot_freq() in libavfilter/avf_showfreqs.c that  |
| CVE-2026-151034 | 7.0 | 2026-12-13 | FFmpeg through 9.1 contains a heap out-of-bounds write vulnerability in drawtext() in libavfilter/avf_showvolume.c that  |
| CVE-2026-151035 | 7.0 | 2026-12-13 | FFmpeg through 9.1 contains an access of uninitialized pointer vulnerability in load_mask() in libavfilter/vf_removelogo |
| CVE-2026-151036 | 7.0 | 2026-12-13 | FFmpeg through 9.1 contains a heap out-of-bounds write vulnerability in graticule_row() and graticule16_row() in libavfi |
| CVE-2026-151040 | 7.0 | 2026-12-13 | FFmpeg through 9.1 contains a heap out-of-bounds write vulnerability in convert_coeffs() in libavfilter/af_headphone.c t |
| CVE-2026-151041 | 7.0 | 2026-12-13 | FFmpeg through 9.1 contains a heap out-of-bounds write vulnerability in config_input() in libavfilter/vf_dctdnoiz.c that |
| CVE-2026-151042 | 7.0 | 2026-12-13 | FFmpeg through 9.1 contains a heap out-of-bounds write vulnerability in filter_frame() in libavfilter/vf_dctdnoiz.c that |
| CVE-2026-111176 | 8.1 | 2026-12-13 | The PTP stack's tlv_mgmt_pre_send() in subsys/net/lib/ptp/tlv.c recovers the TLV container for a CLOCK_DESCRIPTION manag |
| CVE-2026-150618 | 7.3 | 2026-12-13 | A flaw has been found in Jinher OA 1.0. This issue affects some unknown processing of the file /C6/jhsoft.web.workflat/R |
| CVE-2026-136086 | 7.1 | 2026-12-13 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Magepeople inc. Wp |
| CVE-2026-141003 | 7.1 | 2026-12-13 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WPMU DEV Branda br |
| CVE-2026-148743 | 8.8 | 2026-12-13 | Cross-Site Request Forgery (CSRF) vulnerability in TrackShip TrackShip for WooCommerce trackship-for-woocommerce allows  |
| CVE-2026-148745 | 7.1 | 2026-12-13 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Cozmoslabs Paid Me |
| CVE-2026-148749 | 8.8 | 2026-12-13 | Cross-Site Request Forgery (CSRF) vulnerability in WPDeveloper NotificationX notificationx allows Cross Site Request For |
| CVE-2026-148756 | 7.1 | 2026-12-13 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WC Lovers WCFM Mem |
| CVE-2026-148761 | 8.8 | 2026-12-13 | Cross-Site Request Forgery (CSRF) vulnerability in teastudio.pl WP Posts Carousel wp-posts-carousel allows Cross Site Re |
| CVE-2026-148775 | 7.1 | 2026-12-13 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Wham Custom Pri |
| CVE-2026-148777 | 7.1 | 2026-12-13 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in King Addons King A |
| CVE-2026-148795 | 8.8 | 2026-12-13 | Cross-Site Request Forgery (CSRF) vulnerability in Uncanny Owl Uncanny Automator uncanny-automator allows Cross Site Req |
| CVE-2026-148796 | 8.8 | 2026-12-13 | Cross-Site Request Forgery (CSRF) vulnerability in miniOrange Secure MCP Server for Claude, ChatGPT, Gemini and other AI |
| CVE-2026-148797 | 8.8 | 2026-12-13 | Cross-Site Request Forgery (CSRF) vulnerability in TrackShip TrackShip for WooCommerce trackship-for-woocommerce allows  |
| CVE-2026-148799 | 8.8 | 2026-12-13 | Deserialization of Untrusted Data vulnerability in King Addons King Addons for Elementor king-addons allows Object Injec |
| CVE-2026-148803 | 8.8 | 2026-12-13 | Cross-Site Request Forgery (CSRF) vulnerability in hippooo Hippoo Mobile App for WooCommerce hippoo allows Cross Site Re |
| CVE-2026-148818 | 8.8 | 2026-12-13 | Cross-Site Request Forgery (CSRF) vulnerability in iConvert iConvert Promoter iconvert-promoter allows Cross Site Reques |
| CVE-2026-148819 | 8.8 | 2026-12-13 | Cross-Site Request Forgery (CSRF) vulnerability in DePay AG Web3 Cryptocurrency Payments by DePay for WooCommerce depay- |
| CVE-2026-150634 | 7.3 | 2026-12-13 | A vulnerability was determined in ngzxing IntellectKindergarten_Managamenet_System up to e01c2d383d08e78a4b96a923d6e7952 |
| CVE-2026-150635 | 7.3 | 2026-12-13 | A vulnerability was identified in ngzxing IntellectKindergarten_Managamenet_System up to e01c2d383d08e78a4b96a923d6e7952 |
| CVE-2026-150636 | 7.3 | 2026-12-13 | A security flaw has been discovered in ngzxing IntellectKindergarten_Managamenet_System up to e01c2d383d08e78a4b96a923d6 |
| CVE-2026-150637 | 7.3 | 2026-12-13 | A weakness has been identified in PHPGurukul User Management System 1.0. This affects an unknown part of the file /ums-s |
| CVE-2026-150702 | 7.3 | 2026-12-13 | A vulnerability has been found in Dev-syphax LANserve up to 1.0.2. This vulnerability affects the function handleGet/han |
| CVE-2026-150717 | 7.8 | 2026-12-13 | A security flaw has been discovered in PureVPN up to 7.2.1 on macOS. The impacted element is the function connectWithPat |
| CVE-2026-150719 | 7.3 | 2026-12-13 | A security vulnerability has been detected in chenfan0 fideo-live-record 1.1.0/2.0.0/2.1.0. This impacts the function st |
| CVE-2026-150720 | 7.3 | 2026-12-13 | A vulnerability was detected in BlueBubblesApp bluebubbles-server 1.9.9. Affected is an unknown function of the componen |
| CVE-2026-144105 | 7.1 | 2026-12-13 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Ahmad JS Help Desk |
| CVE-2026-148781 | 7.1 | 2026-12-13 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Ads by WPQuads Ads |
| CVE-2026-150721 | 7.3 | 2026-12-13 | A flaw has been found in BlueBubblesApp bluebubbles-server up to 1.9.9. Affected by this vulnerability is the function g |
| CVE-2026-150724 | 9.1 | 2026-12-13 | A vulnerability was determined in D-Link E15 1.20. This vulnerability affects the function nf_handle_time of the file /b |
| CVE-2026-151059 | 8.8 | 2026-12-13 | SiYuan 3.9.0 before 3.9.1 contains a stored cross-site scripting vulnerability in renderFlashcardV2AnkiTemplate() that a |
| CVE-2026-151060 | 7.6 | 2026-12-13 | Higress 2.0.0 before 2.2.8 contains an authentication bypass by spoofing vulnerability in the basic-auth, hmac-auth and  |
| CVE-2026-151061 | 7.8 | 2026-12-13 | OpenIDEA 0.1.57 before 0.1.58 contains a missing consent vulnerability in the Agent Plugins hub that allows malicious pl |
| CVE-2026-151063 | 8.8 | 2026-12-13 | SD.Next through 2026-12-01 contains a cross-site request forgery vulnerability that allows a malicious web page to execu |
| CVE-2026-151064 | 7.4 | 2026-12-13 | Question2Answer through 1.8.8 contains a weak password recovery vulnerability that allows unauthenticated attackers to t |
| CVE-2026-151066 | 9.1 | 2026-12-13 | D-Link DIR-820L rev B1 firmware 2.02B04 through 2.03B01 contains a path traversal vulnerability in the jjhttpd multipart |
| CVE-2026-151067 | 7.5 | 2026-12-13 | pypiserver through 2.4.3 contains an allocation of resources without limits vulnerability in handle_rpc() that allows un |
| CVE-2026-151073 | 9.8 | 2026-12-13 | D-Link DIR-820LW rev A1 firmware through 1.01ALB12 contains an os command injection vulnerability in the ncc2 mydlink di |
| CVE-2026-112367 | 7.6 | 2026-12-13 | An insecure direct object reference vulnerability in the API Key Creation API endpoint of Crafty Controller allows a rem |
| CVE-2026-114465 | 8.2 | 2026-12-13 | An insecure direct object reference vulnerability in the Server Tasks API component of Crafty Controller allows a remote |
| CVE-2026-126603 | 8.2 | 2026-12-13 | An insecure direct object reference vulnerability in the Webhook API component of Crafty Controller allows a remote, aut |
| CVE-2026-148787 | 7.1 | 2026-12-13 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Realtyna Realtyna  |
| CVE-2026-150725 | 7.5 | 2026-12-13 | A vulnerability was identified in D-Link E15 1.20.01. This issue affects some unknown processing of the file /bin/httpd  |
| CVE-2026-150734 | 7.3 | 2026-12-13 | A weakness has been identified in pinpoint-apm pinpoint up to 4.0.1. This issue affects some unknown processing of the f |
| CVE-2026-150737 | 9.9 | 2026-12-13 | A flaw has been found in Tenda AC8 02.03.01.90_multi. The impacted element is an unknown function of the file /goform/se |
| CVE-2026-150741 | 7.3 | 2026-12-13 | A vulnerability was determined in tinybirdco mcp-tinybird 1.0.0/1.0.1/1.0.2/1.0.3. This affects the function main of the |
| CVE-2026-150745 | 7.3 | 2026-12-13 | A security vulnerability has been detected in hua1995116 webchat up to 2.2.0. Affected by this issue is some unknown fun |
| CVE-2026-151096 | 8.8 | 2026-12-13 | MagnusBilling 7 through 7.8.5.9 and 8 through 8.0.0.27 contains a CRLF injection vulnerability that allows authenticated |
| CVE-2026-151097 | 8.8 | 2026-12-13 | MagnusBilling 7 through 7.8.5.9 and 8 through 8.0.0.27 contains a missing authorization vulnerability in the DID Destina |
| CVE-2026-150746 | 7.3 | 2026-12-13 | A vulnerability was detected in itsourcecode Laundry Management System 1.0. This affects an unknown part of the file /ma |
| CVE-2026-150767 | 7.3 | 2026-12-13 | A vulnerability was found in C4illin ConvertX up to 0.20.0. This vulnerability affects unknown code of the file src/serv |
| CVE-2026-150768 | 7.3 | 2026-12-13 | A vulnerability was determined in Aklivity Zilla 2.6.0/2.7.1/2.8.4. This issue affects the function enterQualified_name  |
| CVE-2026-150769 | 7.3 | 2026-12-13 | A vulnerability was identified in samanhappy MCPHub up to 1.3.1. Impacted is the function resolveBetterAuthUser of the f |
| CVE-2026-150770 | 7.3 | 2026-12-13 | A security flaw has been discovered in EKKOLearnAI ekko-studio up to 0.8.41. The affected element is the function bootst |
| CVE-2026-150771 | 7.3 | 2026-12-13 | A weakness has been identified in whiteguo233 OpenBiliClaw up to 0.3.228. The impacted element is the function bilibili_ |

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