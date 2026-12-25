# Vulnerability Intelligence Report

**Date:** 2026-12-25  
**Generated:** 2026-12-25T15:28:45Z  

---

## Executive Summary

Our environment faces significant exposure across 91 high-severity vulnerabilities, with 16 new entries added to CISA's Known Exploited Vulnerabilities catalog in the past seven days. Critical findings include unauthenticated access flaws in RuView and ProFTPD, remote code execution risks in treg and OpenShift PTP Operator, and stored cross-site scripting in Argo CD. While no monitored CVEs currently match the KEV catalog, the volume of high-severity issues and active exploitation of similar products in the wild demand immediate attention. Prioritized remediation and patch management actions should begin without delay.

---

## Risk Narrative

The current threat landscape reflects a convergence of unauthenticated access flaws, injection vulnerabilities, and privilege escalation paths that adversaries actively exploit. CISA's addition of 16 CVEs to the KEV catalog this week—spanning enterprise platforms like ServiceNow and media asset management tools like Quantum CatDV—signals active, in-the-wild exploitation of similar vulnerability classes. Business risks include unauthorized data access, service disruption, and potential lateral movement into critical infrastructure. The combination of a large high-severity backlog and an accelerating KEV catalog elevates organizational exposure significantly, particularly for internet-facing services and DevOps tooling such as Argo CD and OpenShift.

---

## Prioritized Action Items

1. Immediately patch or mitigate ProFTPD (CVE-2026-159552) and RuView wifi-densepose-sensing-server (CVE-2026-159508) to eliminate unauthenticated attack vectors.
2. Upgrade treg to version 0.28.0 or later and OpenShift PTP Operator to remediate remote code execution and privilege escalation risks (CVE-2026-159510, CVE-2026-159548).
3. Apply available Argo CD patches across all affected versions (2.8.0–3.6.3) to close the stored XSS vulnerability (CVE-2026-159537) in internet-facing environments.
4. Assess and remediate missing authorization flaws in Rebacklogs and injection vulnerabilities in SepineTam, alldatacenter, and GalleryCMS to reduce lateral movement risk.
5. Establish continuous monitoring against the CISA KEV catalog and verify none of the 16 newly listed exploited vulnerabilities (including Quantum CatDV and ServiceNow) are present in the environment.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-159508 | 7.5 | 2026-12-24 | RuView wifi-densepose-sensing-server 0.3.1 through 0.3.4 contains a missing authentication vulnerability in the require_ |
| CVE-2026-159510 | 8.8 | 2026-12-24 | treg (tools-registry) 0.1.0 before 0.28.0 contains an argument injection vulnerability in run_tool_server() that allows  |
| CVE-2026-159511 | 7.1 | 2026-12-24 | Rebacklogs before 4.3.5 contains a missing authorization vulnerability in TicketsController, SprintsController, ProjectT |
| CVE-2026-159269 | 7.3 | 2026-12-24 | A vulnerability was identified in SepineTam mcp-for-stata up to 1.22.0. This affects the function _execute_windows/_exec |
| CVE-2026-159270 | 7.3 | 2026-12-24 | A security flaw has been discovered in alldatacenter alldata up to 0.7.1. This vulnerability affects the function add/ex |
| CVE-2026-159271 | 7.3 | 2026-12-24 | A weakness has been identified in the-book-group_admin edu_mall_java_api up to 20261211. This issue affects some unknown |
| CVE-2026-159537 | 8.1 | 2026-12-24 | Argo CD 2.8.0 before 3.4.15, 3.5.0 before 3.5.9 and 3.6.0 before 3.6.3 contains a stored cross-site scripting vulnerabil |
| CVE-2026-159272 | 7.3 | 2026-12-24 | A security vulnerability has been detected in bensonarts GalleryCMS 2.0. Impacted is an unknown function of the file app |
| CVE-2026-159548 | 8.8 | 2026-12-24 | A flaw was found in the OpenShift PTP Operator. When OLMv0 role aggregation is enabled, a user with namespace edit or ad |
| CVE-2026-159552 | 7.5 | 2026-12-24 | In ProFTPD through 1.3.9g and 1.3.10rc1 through 1.3.10rc7, unauthenticated clients can cause a service outage related to |
| CVE-2026-159274 | 7.3 | 2026-12-24 | A flaw has been found in alldatacenter alldata up to 0.7.1. The impacted element is the function getColumnsByQuerySql/ge |
| CVE-2026-124757 | 7.8 | 2026-12-24 | A flaw was found in needrestart. An unprivileged local attacker can exploit this vulnerability to achieve privilege esca |
| CVE-2026-159283 | 7.3 | 2026-12-24 | A vulnerability was identified in Canner WrenAI GenBI Classic up to 0.29.2. Affected by this vulnerability is the functi |
| CVE-2026-159594 | 7.4 | 2026-12-24 | A flaw was found in bluez. An integer overflow exists in encode_pdu() within src/shared/att.c when calculating the outgo |
| CVE-2026-159562 | 9.9 | 2026-12-24 | Argo CD 1.8.0 before 3.4.19, 3.5.0 before 3.5.13, and 3.6.0 before 3.6.7 lets the repo-server, and the commit-server whe |
| CVE-2026-159564 | 9.9 | 2026-12-24 | Argo CD 2.1.0 before 3.4.19, 3.5.0 before 3.5.13, and 3.6.0 before 3.6.7 contains an argument injection vulnerability th |
| CVE-2026-159566 | 7.5 | 2026-12-24 | Argo CD from 0.5.0 before 3.4.15, 3.5.0 before 3.5.9, and 3.6.0 before 3.6.3 contains a nil pointer dereference in argoc |
| CVE-2026-159568 | 8.7 | 2026-12-24 | Argo CD from 1.2.0 before 3.4.19, 3.5.x before 3.5.13, and 3.6.x before 3.6.7 contains a stored cross-site scripting vul |
| CVE-2026-159570 | 7.7 | 2026-12-24 | Argo CD 2.x from 2.14.0, 3.x before 3.4.15, 3.5.x before 3.5.9, and 3.6.x before 3.6.3 contain an authorization flaw whe |
| CVE-2026-159571 | 8.2 | 2026-12-24 | Argo CD from 2.9.0 before 3.4.19, 3.5.13, and 3.6.7 forwards client-supplied identity and target cluster headers to prox |
| CVE-2026-159572 | 8.5 | 2026-12-24 | Argo CD 2.4.0 and later 2.x releases, 3.x before 3.3.16, 3.4.x before 3.4.11, 3.5.x before 3.5.5, and 3.6.0-rc1 and 3.6. |
| CVE-2026-159576 | 7.1 | 2026-12-24 | Argo CD 2.8.0 before 3.4.15, 3.5.x before 3.5.9, and 3.6.x before 3.6.3 contains an authorization bypass because the API |
| CVE-2026-159577 | 7.5 | 2026-12-24 | Argo CD from 0.4.0 before 3.1.0 contains an improper array index validation in getURLRegex in util/webhook, which indexe |
| CVE-2026-159579 | 7.7 | 2026-12-24 | Argo CD 2.4.0 and later 2.x versions, 3.x before 3.3.19, 3.4.x before 3.4.13, 3.5.x before 3.5.7, and 3.6.0 pre-releases |
| CVE-2026-159580 | 8.5 | 2026-12-24 | Argo CD from 2.8.0 before 2.10.0 fails to enforce the --allowed-scm-providers allowlist for Bitbucket Cloud and Azure De |
| CVE-2026-159295 | 7.3 | 2026-12-25 | A security vulnerability has been detected in D-Link DIR-1260 up to 4.5.2. Affected by this issue is the function cpe_en |
| CVE-2026-159296 | 7.5 | 2026-12-25 | A vulnerability was detected in Linksys MR7350 1.1.7.216943. This affects an unknown part of the file /etc/init.d/servic |
| CVE-2026-159331 | 7.3 | 2026-12-25 | A vulnerability was identified in Securo-Finance Securo up to 0.19.0. Affected by this issue is some unknown functionali |
| CVE-2026-159612 | 9.6 | 2026-12-25 | An information exposure weakness in the Ops Manager public administrative backup API may cause backing-store connection  |
| CVE-2026-159651 | 7.0 | 2026-12-25 | anacron 2.3-46 through 2.3-53, including 2.3-50ubuntu1 in Ubuntu 26.10 (Stonking), has a local code-execution backdoor,  |
| CVE-2026-159334 | 8.3 | 2026-12-25 | A security vulnerability has been detected in HarnessRouter up to 0.44.4. This issue affects some unknown processing of  |
| CVE-2026-159336 | 7.3 | 2026-12-25 | A flaw has been found in itsourcecode Stock Management System 1.0. The affected element is an unknown function of the fi |
| CVE-2026-159341 | 7.3 | 2026-12-25 | A security flaw has been discovered in PENTAMIS MIS-Final-Project up to 700fdefad283a7778efce8ee5d40ada43cf7543a. Affect |
| CVE-2026-159342 | 7.3 | 2026-12-25 | A weakness has been identified in PENTAMIS MIS-Final-Project up to 700fdefad283a7778efce8ee5d40ada43cf7543a. Affected by |
| CVE-2026-159345 | 7.3 | 2026-12-25 | A flaw has been found in PENTAMIS MIS-Final-Project up to 700fdefad283a7778efce8ee5d40ada43cf7543a. This issue affects t |
| CVE-2026-159624 | 7.5 | 2026-12-25 | Kamailio 6.1.0 through 6.1.6 contains a stack-based buffer overflow in the auth module that allows unauthenticated remot |
| CVE-2026-159625 | 8.2 | 2026-12-25 | Kamailio through 6.1.6 contains a stack-based buffer overflow vulnerability in imc_inv_callback() of the imc module that |
| CVE-2026-159626 | 8.2 | 2026-12-25 | HAProxy 3.5.0 before 3.5.2 contains a heap-based buffer overflow in ssl_ocsp_create_request_details() that serializes OC |
| CVE-2026-159629 | 9.1 | 2026-12-25 | The ccsds CFDP module 0.4.0 through 1.0.8 contains a path traversal vulnerability in FilesystemBasedFilestore.constructT |
| CVE-2026-159630 | 7.5 | 2026-12-25 | @libp2p/kad-dht before 16.4.16 contains an allocation of resources without limits vulnerability that allows unauthentica |
| CVE-2026-159631 | 7.8 | 2026-12-25 | Robbyant lingbot-map from commit f9b3ae4 through commit 238d9d7 contains an insecure deserialization vulnerability that  |
| CVE-2026-159632 | 7.4 | 2026-12-25 | @yawlabs/fetch-mcp 0.3.0 before 0.7.1 contains a server-side request forgery vulnerability in httpRequest() and sendHop( |
| CVE-2026-159635 | 8.8 | 2026-12-25 | PGYER CodeFever before commit 2c86ec4 contains an OS command injection vulnerability in GitCommand::showTagCommit() that |
| CVE-2026-159640 | 9.9 | 2026-12-25 | Dokploy 0.28.0 before 0.31.0 contains an OS command injection and path traversal vulnerability in generateApplyPatchesCo |
| CVE-2026-159645 | 8.0 | 2026-12-25 | Huginn before 2026.12.25 contains an improper removal of sensitive information vulnerability in WebhookAgent#receive_web |
| CVE-2026-159646 | 7.1 | 2026-12-25 | Huginn before 2026.12.25 contains an authorization bypass vulnerability in LiquidInterpolatable#valid? that treats Agent |
| CVE-2026-159689 | 7.1 | 2026-12-25 | Pages CMS through 2.1.8 contains an incorrect authorization vulnerability in the actions route POST handler that allows  |
| CVE-2026-159691 | 8.1 | 2026-12-25 | Pages CMS through 2.1.8 contains an incorrect authorization vulnerability in the files route settings branch that only c |
| CVE-2026-84726 | 7.8 | 2026-12-25 | OS Command Injection Vulnerability in HA Monitor Option.

This issue affects HA Monitor Option: before 4.2.6. |
| CVE-2026-159350 | 7.3 | 2026-12-25 | A vulnerability was identified in ImageCMS up to 4.12.1. This affects an unknown function of the file application/third_ |
| CVE-2026-159353 | 7.3 | 2026-12-25 | A security vulnerability has been detected in ngzxing IntellectKindergarten_Managamenet_System up to e01c2d383d08e78a4b9 |
| CVE-2026-159358 | 7.3 | 2026-12-25 | A vulnerability was determined in ExpressLRS ExpressLRS-Configurator up to 1.8.3. Impacted is an unknown function of the |
| CVE-2026-159359 | 7.3 | 2026-12-25 | A vulnerability was identified in GuMengYu music-you up to 3.0.1. The affected element is an unknown function of the fil |
| CVE-2026-159363 | 7.5 | 2026-12-25 | A weakness has been identified in OpenAirInterface oai-cn5g-amf up to 2.2.2. This affects the function n1_n2_message_tra |
| CVE-2026-159364 | 7.5 | 2026-12-25 | A security vulnerability has been detected in OpenAirInterface oai-cn5g-amf up to 2.2.1. This impacts the function n1_n2 |
| CVE-2026-159543 | 7.5 | 2026-12-25 | A vulnerability was determined in D-Link DIR-1260 4.0.1. Affected by this issue is some unknown functionality of the com |
| CVE-2026-159545 | 7.5 | 2026-12-25 | A security flaw has been discovered in D-Link DIR-X3000Z 1.0.3.250716. This vulnerability affects the function urldecode |
| CVE-2026-159657 | 7.5 | 2026-12-25 | A vulnerability was identified in OpenAirInterface oai-cn5g-smf up to 2.2.2. Affected is an unknown function of the file |
| CVE-2022-51037 | 7.5 | 2026-12-25 | node-fetch 3.0.0 through 3.3.2 and 4.0.0-beta.1 through 4.0.0-beta.4 contains an uncaught exception vulnerability in the |
| CVE-2023-54429 | 7.5 | 2026-12-25 | http-proxy 0.5.10 through 1.18.1 contains an uncaught exception vulnerability in setupOutgoing() in lib/http-proxy/commo |
| CVE-2026-159660 | 7.3 | 2026-12-25 | A security vulnerability has been detected in COROS APEX 2 Pro up to 3.1808.0. This affects an unknown part of the compo |
| CVE-2026-159661 | 7.3 | 2026-12-25 | A vulnerability was detected in COROS APEX 2 Pro up to 3.1808.0. This vulnerability affects unknown code of the componen |
| CVE-2026-159697 | 8.8 | 2026-12-25 | NocoBase @nocobase/plugin-file-manager before 2.2.65 contains an incorrect authorization vulnerability in the attachment |
| CVE-2026-159698 | 7.5 | 2026-12-25 | TastyIgniter ti-theme-orange 4.1.5 before 4.6.2 contains an improper workflow enforcement vulnerability in Checkout::onC |
| CVE-2026-159700 | 8.7 | 2026-12-25 | TastyIgniter core 4.0.0 before 4.6.5 contains a stored cross-site scripting vulnerability in the admin Table widget that |
| CVE-2026-159701 | 8.1 | 2026-12-25 | TastyIgniter ti-ext-api 4.0.0 before 4.6.6 contains a missing authorization vulnerability in AbstractRepository::setMode |
| CVE-2026-159702 | 8.8 | 2026-12-25 | TastyIgniter ti-ext-user 4.0.0 before 4.4.3 and core 4.0.0 before 4.6.5 contain a mass assignment privilege escalation v |
| CVE-2026-159713 | 7.5 | 2026-12-25 | In JetBrains Hub before 2026.3.2121 an unauthenticated DoS attack was possible via recursive field expansion in the REST |
| CVE-2026-159714 | 8.8 | 2026-12-25 | In JetBrains Hub before 2026.3.2121 group synchronization identified Google Workspace groups by name instead of ID, enab |
| CVE-2026-150905 | 8.8 | 2026-12-25 | Cross-Site Request Forgery (CSRF) vulnerability in ThimPress Thim Elementor Kit thim-elementor-kit allows Cross Site Req |
| CVE-2026-152581 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Bold Grid weForms  |
| CVE-2026-152587 | 7.5 | 2026-12-25 | Missing Authorization vulnerability in WPIndeed Development Ultimate Membership Pro indeed-membership-pro allows Exploit |
| CVE-2026-157009 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Archetyped Favicon |
| CVE-2026-150978 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Magepeople inc. Ca |
| CVE-2026-152469 | 8.8 | 2026-12-25 | Cross-Site Request Forgery (CSRF) vulnerability in Tyche software Abandoned Cart Lite for WooCommerce woocommerce-abando |
| CVE-2026-152474 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in ThimPress Thim Ele |
| CVE-2026-152525 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Everestthemes Ever |
| CVE-2026-152531 | 8.8 | 2026-12-25 | Cross-Site Request Forgery (CSRF) vulnerability in Noptin Newsletter Team Noptin newsletter-optin-box allows Cross Site  |
| CVE-2026-152540 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Patrick Posner Sim |
| CVE-2026-152554 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in KA3 Intelligent Di |
| CVE-2026-152560 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Ahmad Majestic Sup |
| CVE-2026-152561 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Desk Flexible S |
| CVE-2026-152578 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Webba Plugins Webb |
| CVE-2026-157142 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in nuagelab Automatic |
| CVE-2026-157153 | 8.8 | 2026-12-25 | Cross-Site Request Forgery (CSRF) vulnerability in LeadConnector LeadConnector leadconnector allows Cross Site Request F |
| CVE-2026-157189 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Conversios Convers |
| CVE-2026-158153 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Jose Mortellaro Fr |
| CVE-2026-158503 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Themefic Ultra Add |
| CVE-2026-158654 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Mamunur Rashid Tes |
| CVE-2026-158662 | 7.2 | 2026-12-25 | Server-Side Request Forgery (SSRF) vulnerability in bPlugins MailChimp Block block-for-mailchimp allows Server Side Requ |
| CVE-2026-157196 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Amauri.IO WPMobile |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-156442 | Quantum / CatDV | 2026-12-23 | 2026-12-26 | Unknown |
| CVE-2026-156441 | Quantum / CatDV | 2026-12-23 | 2026-12-26 | Unknown |
| CVE-2026-125615 | Six Apart / Movable Type | 2026-12-23 | 2026-12-26 | Unknown |
| CVE-2026-144980 | Six Apart / Movable Type | 2026-12-23 | 2026-12-26 | Unknown |
| CVE-2026-138442 | ServiceNow / ServiceNow AI Platform | 2026-12-22 | 2026-12-25 | Unknown |
| CVE-2026-145459 | Apple / iOS and iPadOS | 2026-12-22 | 2026-12-25 | Unknown |
| CVE-2026-152070 | Acronis / Acronis Backup | 2026-12-18 | 2027-01-01 | Unknown |
| CVE-2026-152079 | Acronis / Acronis Backup | 2026-12-18 | 2027-01-01 | Unknown |
| CVE-2026-146888 | Mitel / MiCollab | 2026-12-18 | 2026-12-21 | Unknown |
| CVE-2026-146879 | Mitel / MiCollab | 2026-12-18 | 2026-12-21 | Unknown |
| CVE-2026-146868 | Mitel / MiCollab and MiVoice | 2026-12-18 | 2026-12-21 | Unknown |
| CVE-2026-146859 | Mitel / MiCollab | 2026-12-18 | 2026-12-21 | Unknown |
| CVE-2026-146857 | Mitel / MiCollab | 2026-12-18 | 2026-12-21 | Unknown |
| CVE-2026-155117 | Mitel / MiCollab | 2026-12-18 | 2026-12-21 | Unknown |
| CVE-2026-155111 | Mitel / MiCollab | 2026-12-18 | 2026-12-21 | Unknown |
| CVE-2026-155112 | Mitel / MiCollab | 2026-12-18 | 2026-12-21 | Unknown |

---

*Total entries in CISA KEV catalog: 1867*