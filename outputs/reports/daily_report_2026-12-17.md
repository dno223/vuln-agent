# Vulnerability Intelligence Report

**Date:** 2026-12-17  
**Generated:** 2026-12-17T14:52:37Z  

---

## Executive Summary

Our environment faces critical exposure across 81 high-severity CVEs, predominantly in PgBouncer connection pooling software, with multiple CVSS 9.8–9.9 scores indicating authentication bypass and remote code execution risks. A CISA Known Exploited Vulnerability (KEV) affecting Cisco ASA/FTD requires remediation by December 19, 2026. Additionally, 29 new KEV entries — including vulnerabilities in Apple, Google Chrome, SAP NetWeaver, and Vercel Next.js — signal active exploitation across widely deployed platforms. Immediate patching and configuration hardening are required to prevent unauthorized data access, service disruption, and potential network compromise.

---

## Risk Narrative

The organization faces a multi-vector threat landscape spanning database middleware, network security appliances, enterprise platforms, and endpoint software. PgBouncer vulnerabilities expose database authentication layers to bypass and hijacking attacks, risking mass data exposure. The actively exploited Cisco ASA/FTD flaw threatens perimeter integrity, while SAP NetWeaver exploitation could compromise core business applications. The concentration of KEV-listed vulnerabilities across Apple, Chrome, and Next.js indicates broad, opportunistic threat actor activity targeting both endpoints and web infrastructure. A CVSS 10.0 flaw in TOTOLINK network devices further elevates perimeter risk. Collectively, these vulnerabilities present significant potential for data breach, operational disruption, and regulatory liability.

---

## Prioritized Action Items

1. Immediately patch or mitigate the Cisco ASA/FTD heap-based buffer overflow (CVE-2026-131524) before the CISA KEV deadline of December 19, 2026.
2. Upgrade all PgBouncer instances to version 1.26.2 or later to remediate authentication bypass, connection hijacking, and denial-of-service vulnerabilities (CVE-2026-145678 through CVE-2026-145686).
3. Audit and patch SAP NetWeaver AS ABAP (CVE-2026-120017) and Vercel Next.js (CVE-2025-29927) deployments, as both are actively exploited per the CISA KEV catalog.
4. Apply available security updates for all Apple products and Google Chromium instances addressing KEV-listed CVEs (CVE-2022-32793, CVE-2022-26771, CVE-2024-3157).
5. Assess and remediate the TOTOLINK EX200 (CVSS 10.0) and UrBackup Server OS command injection (CVE-2026-154228) vulnerabilities affecting network-edge and backup infrastructure.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-145678 | 9.1 | 2026-12-16 | In PgBouncer 1.6.0 through 1.26.1, when auth_query returns a NULL password for a user, the string "md5" is stored as tha |
| CVE-2026-145679 | 9.8 | 2026-12-16 | In PgBouncer 1.25.0 through 1.26.1, with auth_type = hba and an HBA file containing ldap rules for non-replication conne |
| CVE-2026-145680 | 9.8 | 2026-12-16 | PgBouncer before 1.26.2 accepts a SCRAM login with an empty password for users whose stored password is empty. This incl |
| CVE-2026-145681 | 8.5 | 2026-12-16 | In PgBouncer 1.21.0 through 1.26.1, with prepared statement support enabled, an out-of-memory error while handling a Par |
| CVE-2026-145682 | 8.8 | 2026-12-16 | When auth_query is used, PgBouncer before 1.26.2 resumes a client's login before unlinking it from the auth_user server  |
| CVE-2026-145683 | 9.9 | 2026-12-16 | In transaction and statement pooling mode, PgBouncer before 1.26.2 can release a server connection back to the pool whil |
| CVE-2026-145684 | 8.4 | 2026-12-16 | When a database is killed, using KILL or by removing it from the configuration and reloading, PgBouncer before 1.26.2 ca |
| CVE-2026-145686 | 7.5 | 2026-12-16 | An unauthenticated remote attacker can make PgBouncer before 1.26.2 unresponsive for all clients, or crash it, by sendin |
| CVE-2026-153406 | 10.0 | 2026-12-16 | A vulnerability was identified in TOTOLINK EX200 5.2.3c.7200_B20190524. Affected by this vulnerability is the function s |
| CVE-2026-154228 | 8.8 | 2026-12-16 | UrBackup Server before 2.5.39 contains an OS command injection vulnerability that allows unauthenticated adjacent-networ |
| CVE-2026-73689 | 9.1 | 2026-12-16 | ICTBroadcast before 7.3.01 contains an unauthenticated SQL injection vulnerability in the response.php delivery and inbo |
| CVE-2026-73690 | 7.2 | 2026-12-16 | ICTBroadcast before 7.3.01 contains a PHP code injection vulnerability in node.php and trunk.php that allows authenticat |
| CVE-2026-73691 | 7.2 | 2026-12-16 | ICTBroadcast before 7.3.01 contains an OS command injection vulnerability that allows authenticated administrators to ex |
| CVE-2026-112711 | 7.8 | 2026-12-16 | A local privilege escalation vulnerability in a driver configuration involving lvalarmk.sys may allow a local authentica |
| CVE-2026-125639 | 8.1 | 2026-12-16 | Improper validation of unsafe equivalence in input vulnerability in Progress MOVEit Transfer.

This issue affects MOVEit |
| CVE-2026-125641 | 7.5 | 2026-12-16 | Allocation of resources without limits or throttling vulnerability in Progress MOVEit Transfer.

This issue affects MOVE |
| CVE-2026-125642 | 7.5 | 2026-12-16 | Improper Session Invalidation vulnerability in Progress MOVEit Transfer.

This issue affects MOVEit Transfer: before 202 |
| CVE-2026-125643 | 7.4 | 2026-12-16 | Improper certificate validation vulnerability in Progress MOVEit Transfer.

This issue affects MOVEit Transfer: before 2 |
| CVE-2026-125644 | 7.1 | 2026-12-16 | Missing critical step in authentication vulnerability in Progress MOVEit Transfer.

This issue affects MOVEit Transfer:  |
| CVE-2026-125645 | 8.1 | 2026-12-16 | Reliance on reverse DNS resolution for a Security-Critical action vulnerability in Progress MOVEit Transfer.

This issue |
| CVE-2026-125646 | 7.5 | 2026-12-16 | Missing critical step in authentication vulnerability in Progress MOVEit Transfer.

This issue affects MOVEit Transfer:  |
| CVE-2026-125647 | 7.5 | 2026-12-16 | Improper Session Invalidation vulnerability in Progress MOVEit Transfer.

This issue affects MOVEit Transfer: before 202 |
| CVE-2026-125648 | 8.1 | 2026-12-16 | Improper validation of unsafe equivalence in input vulnerability in Progress MOVEit Transfer.

This issue affects MOVEit |
| CVE-2026-125649 | 8.8 | 2026-12-16 | Improper neutralization of input during web page generation ('cross-site scripting') vulnerability in Progress MOVEit Tr |
| CVE-2026-126341 | 7.1 | 2026-12-16 | A potential vulnerability was reported in the Lenovo Smart Paper Android application that could allow a third-party appl |
| CVE-2026-131524 | 10.0 | 2026-12-16 | A vulnerability in the VPN web server of Cisco Secure Firewall Adaptive Security Appliance (ASA) Software and Cisco Secu |
| CVE-2026-131525 | 7.4 | 2026-12-16 | A vulnerability in the remote access SSL VPN user authentication process of Cisco Secure Firewall ASA Software and Cisco |
| CVE-2026-86001 | 7.5 | 2026-12-16 | EleSync's web dashboard serves static assets without checking that the resolved file path stays within the assets direct |
| CVE-2026-146567 | 7.8 | 2026-12-16 | A flaw was found in SSSD. This flaw allows privilege escalation to root on host systems configured with the Microsoft En |
| CVE-2026-154139 | 9.6 | 2026-12-16 | A vulnerability was identified in Tenda AC6 15.03.05.16. The impacted element is the function R7WebsSecurityHandler of t |
| CVE-2026-154140 | 9.8 | 2026-12-16 | A security flaw has been discovered in Tenda AC18 15.03.05.05. This affects the function formGetPortStatus of the file / |
| CVE-2026-154227 | 8.5 | 2026-12-16 | Source review identified potential unauthorized control of shared Kafka eventing infrastructure through KnativeKafka res |
| CVE-2026-154347 | 7.5 | 2026-12-16 | fast-csv and @fast-csv/parse before 5.0.9 contain an inefficient algorithmic complexity vulnerability in CsvParserStream |
| CVE-2026-154351 | 7.8 | 2026-12-16 | nhwcodec through 0.3.7+5 contains a heap-based buffer overflow in decode_image() in decoder/nhw_decoder.c that allows at |
| CVE-2026-154353 | 7.8 | 2026-12-16 | xpopple through 3.04+git20260802 contains a heap-based buffer overflow in XPDFCore::updateTileData() that allows attacke |
| CVE-2026-154354 | 7.8 | 2026-12-16 | nomarch through 1.4 contains an out-of-bounds write vulnerability in readlzw.c that allows attackers to corrupt memory b |
| CVE-2026-154365 | 8.8 | 2026-12-16 | Many Notes before 0.19.0 contains an improper authentication vulnerability in OAuthController::store() that links OAuth  |
| CVE-2026-154368 | 8.1 | 2026-12-16 | FeatBit before 6.1.3 contains an authorization bypass vulnerability in DefaultPermissionChecker.IsGrantedAsync() that re |
| CVE-2026-154369 | 7.3 | 2026-12-16 | LibreCrawl before 2.70 contains an authorization bypass vulnerability in crawl history endpoints in main.py that skips o |
| CVE-2026-154373 | 8.8 | 2026-12-16 | Worklenz before 3.3.0 contains an sql injection vulnerability in PtTaskStatusesController.updateName that allows authent |
| CVE-2026-154382 | 7.5 | 2026-12-16 | Monibuca through 5.1.6 contains a path traversal vulnerability in the LogRotate plugin log download API that allows unau |
| CVE-2026-154385 | 7.5 | 2026-12-16 | Buildbot through 4.4.0rc1 contains an improper removal of sensitive information vulnerability that allows users with bui |
| CVE-2026-154389 | 7.2 | 2026-12-16 | nopCommerce 4.70.0 through 5.00.2 contains an incorrect authorization vulnerability in ImportManager.ImportCustomersFrom |
| CVE-2026-85466 | 7.7 | 2026-12-16 | A flaw was found in quay-bridge-operator. A low-privileged tenant can exploit this by manipulating a Build object's anno |
| CVE-2026-128092 | 8.4 | 2026-12-16 | In single-application-slot builds with MCUBOOT_VALIDATE_PRIMARY_SLOT_ONCE (CONFIG_BOOT_VALIDATE_SLOT0_ONCE), MCUboot cac |
| CVE-2026-149391 | 7.5 | 2026-12-16 | Missing Authentication for Critical Function Vulnerability in the SonicWall Email Security Capture ATP console allows a  |
| CVE-2026-149392 | 7.5 | 2026-12-16 | Missing Authentication for Critical Function Vulnerability in the SonicWall Email Security Capture ATP console allows a  |
| CVE-2026-149930 | 7.0 | 2026-12-16 | Improper neutralization of special elements used in an OS command in the external alias argument handling in AWS CLI bef |
| CVE-2026-149931 | 9.6 | 2026-12-16 | Incomplete list of disallowed inputs in the workflow script sandbox in Kiro Crew before 0.8.0 might allow a remote unaut |
| CVE-2026-152905 | 7.0 | 2026-12-16 | An omission in the list of command options that always require approval in Kiro CLI before 2.18.1 might allow an actor w |
| CVE-2026-154141 | 7.5 | 2026-12-16 | A weakness has been identified in Tenda AC18 15.03.05.19(6318). This impacts the function formGetSysToolDDNS of the comp |
| CVE-2026-154143 | 9.9 | 2026-12-16 | A vulnerability has been found in HestiaCP up to 1.10.5. This affects the function is_format_valid of the file func/main |
| CVE-2026-154146 | 9.9 | 2026-12-16 | A vulnerability was determined in HestiaCP up to 1.10.5. This issue affects the function add_web_config of the file func |
| CVE-2026-154152 | 7.3 | 2026-12-16 | A vulnerability was detected in SourceCodester Document Tracking System 1.0. This impacts an unknown function of the fil |
| CVE-2026-154156 | 7.3 | 2026-12-16 | A flaw has been found in PyTorch TorchServe up to 0.12.0. Affected is the function handle of the file ts/torch_handler/d |
| CVE-2026-154195 | 7.0 | 2026-12-16 | A flaw was found in cryptsetup. A local attacker could exploit this vulnerability by persuading a user or administrator  |
| CVE-2026-154197 | 7.0 | 2026-12-16 | A flaw was found in cryptsetup. An attacker who provides a crafted Linux Unified Key Setup (LUKS) disk image or modifies |
| CVE-2026-154329 | 8.5 | 2026-12-16 | A privilege escalation flaw was found in the Red Hat OpenShift Logging Operator (Cluster Logging Operator). When a Clust |
| CVE-2026-154395 | 7.5 | 2026-12-16 | An issue was discovered in fastify before 5.12.10. When HTTP/2 is enabled (http2: true), a remote unauthenticated client |
| CVE-2026-154399 | 7.5 | 2026-12-16 | AgileAADE3 3.0.2.2 does not inspect the HTTP status of an invoice submission to the AADE myDATA platform and moves the s |
| CVE-2026-154433 | 7.5 | 2026-12-16 | YT Zero before 2026.12.9 contains an authentication bypass vulnerability in oidcCallback that allows identity provider u |
| CVE-2026-154484 | 8.5 | 2026-12-16 | SigNoz from 0.52.0 before 0.154.1 contains a ClickHouse sql injection vulnerability that allows authenticated Viewer use |
| CVE-2026-28706 | 9.1 | 2026-12-16 | An unsafe default password exists for the Linux root user of Econolite Cobalt 03.02.20. Successful recovery of `/etc/sha |
| CVE-2026-32793 | 8.8 | 2026-12-16 | A privilege escalation vulnerability exists in the S02prescript functionality of Econolite Cobalt 03.02.20. A specially  |
| CVE-2026-33562 | 8.8 | 2026-12-16 | An authorization bypass vulnerability exists in the asc3app IsLocalhostCheck functionality of Econolite Cobalt 03.02.20. |
| CVE-2026-33564 | 7.6 | 2026-12-16 | A privilege escalation vulnerability exists in the S99local functionality of Econolite Cobalt 03.02.20. A specially craf |
| CVE-2026-35557 | 7.5 | 2026-12-16 | A denial of service vulnerability exists in the asc3app SNMP Websocket functionality of Econolite Cobalt 03.02.20. A spe |
| CVE-2026-40428 | 7.1 | 2026-12-16 | A stack-based buffer overflow vulnerability exists in the asc3app oer_decode functionality of Econolite Cobalt 03.02.20. |
| CVE-2026-40696 | 8.3 | 2026-12-16 | A buffer overflow vulnerability exists in the asc3app chk_pfxTyp functionality of Econolite Cobalt 03.02.20. A specially |
| CVE-2026-41638 | 8.8 | 2026-12-16 | A privilege escalation vulnerability exists in the S03apps functionality of Econolite Cobalt 03.02.20. A specially craft |
| CVE-2026-42053 | 7.3 | 2026-12-16 | An authorization bypass vulnerability exists in the asc3app SNMP functionality of Econolite Cobalt 03.02.20. A specially |
| CVE-2026-42054 | 7.3 | 2026-12-16 | An authorization bypass vulnerability exists in the asc3app SNMP functionality of Econolite Cobalt 03.02.20. A specially |
| CVE-2026-42059 | 7.1 | 2026-12-16 | A privilege escalation vulnerability exists in the S10EcoUsbHotplugd functionality of Econolite Cobalt 03.02.20. A speci |
| CVE-2026-42060 | 7.1 | 2026-12-16 | A privilege escalation vulnerability exists in the S10EcoUsbHotplugd functionality of Econolite Cobalt 03.02.20. A speci |
| CVE-2026-154158 | 8.8 | 2026-12-16 | A vulnerability was found in DirectAdmin up to 1.714. Affected by this issue is some unknown functionality of the compon |
| CVE-2026-154159 | 7.5 | 2026-12-16 | A vulnerability was determined in D-Link DIR-615 2.5.11. This affects the function parse_special_char in the library lib |
| CVE-2026-154632 | 9.9 | 2026-12-16 | Source review identified potential credential disclosure in 3scale Operator. Tenant-controlled resource references can m |
| CVE-2026-154639 | 8.4 | 2026-12-16 | Source review identified potential unauthorized cross-namespace actions in ActiveMQ Artemis Operator's scaledown control |
| CVE-2026-93692 | 7.6 | 2026-12-16 | In the agent-based installer, the connection from the agents to the assisted-service API is over plain HTTP. The agent p |
| CVE-2026-154160 | 10.0 | 2026-12-16 | A vulnerability was identified in D-Link DIR-615 5.11RU. This vulnerability affects the function FUN_0042cf54 of the fil |
| CVE-2026-154418 | 7.3 | 2026-12-17 | A weakness has been identified in awinogrodzki next-firebase-auth-edge 1.12.0/1.12.1/1.13.0-canary.1. This issue affects |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2022-32793 | Apple / Multiple Products | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2022-26771 | Apple / Multiple Products | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2024-3157 | Google / Chromium | 2026-12-16 | 2026-12-30 | Unknown |
| CVE-2026-120017 | SAP / NetWeaver AS ABAP and ABAP Platform | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2025-29927 | Vercel / Next.js | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2026-86934 | Claris / FileMaker Server | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2026-58072 | Veeam / Service Provider Console | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2026-58073 | Veeam / Service Provider Console | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2026-41225 | F5 / BIG-IP | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2025-54249 | Adobe / Experience Manager | 2026-12-16 | 2026-12-30 | Unknown |
| CVE-2025-4576 | Liferay / Portal and DXP | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2025-4123 | Grafana / Grafana | 2026-12-16 | 2026-12-30 | Unknown |
| CVE-2025-4388 | Liferay / Portal and DXP | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2025-46337 | ADOdb / ADOdb | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2024-38474 | Apache / HTTP Server | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2024-25608 | Liferay / Portal and DXP | 2026-12-16 | 2026-12-30 | Unknown |
| CVE-2024-37152 | Argo Project / Argo CD | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2023-45648 | Apache / Tomcat | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2022-0342 | Zyxel / Multiple Firewalls | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2026-142383 | Fortinet / FortiWeb | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2026-131524 | Cisco / Secure Firewall Adaptive Security Appliance (ASA) Software and Secure Firewall Threat Defense (FTD) Software | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2026-145705 | Microsoft / Windows | 2026-12-16 | 2026-12-19 | Unknown |
| CVE-2026-142119 | ONLYOFFICE / Workspace | 2026-12-15 | 2026-12-18 | Unknown |
| CVE-2026-123903 | Broadcom / VMware vCenter Server | 2026-12-15 | 2026-12-18 | Unknown |
| CVE-2026-140097 | Vite / Vite | 2026-12-11 | 2026-12-14 | Unknown |
| CVE-2026-136858 | JetBrains / TeamCity | 2026-12-10 | 2026-12-13 | Unknown |
| CVE-2026-147577 | Fortinet / FortiAnalyzer and FortiManager | 2026-12-10 | 2026-12-13 | Unknown |
| CVE-2026-0342 | Palo Alto Networks / PAN-OS | 2026-12-10 | 2026-12-24 | Unknown |
| CVE-2026-105519 | Microsoft / Windows | 2026-12-10 | 2026-12-13 | Unknown |

---

*Total entries in CISA KEV catalog: 1850*