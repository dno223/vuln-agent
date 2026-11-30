# Vulnerability Intelligence Report

**Date:** 2026-11-30  
**Generated:** 2026-11-30T20:50:19Z  

---

## Executive Summary

Our environment faces significant cybersecurity risk from 98 high-severity vulnerabilities, including a critical SQL injection flaw (CVSS 9.9) in Umami and multiple memory corruption issues in embedded kernel drivers. Twenty new entries were added to the CISA Known Exploited Vulnerabilities catalog this week, and one monitored vulnerability, CVE-2026-120705 affecting OSGeo GeoServer, is actively exploited in the wild with a remediation deadline of November 30, 2026. Immediate action is required to patch exploited vulnerabilities and address critical-severity flaws before adversaries can leverage them against business operations.

---

## Risk Narrative

The current threat landscape reflects a convergence of actively exploited public vulnerabilities and unpatched high-severity flaws that expand attacker opportunity. The presence of a CVSS 9.9 SQL injection vulnerability alongside kernel-level memory corruption issues indicates systemic risk across both application and system layers. CISA's addition of 20 exploited vulnerabilities this week signals active threat actor interest in similar technologies within our stack. A confirmed KEV match with an elapsed remediation deadline indicates exposure to known exploitation tooling. If left unaddressed, these vulnerabilities could result in unauthorized data access, service disruption, or full system compromise, with meaningful potential for regulatory, financial, and reputational harm to the organization.

---

## Prioritized Action Items

1. Patch or mitigate CVE-2026-120705 (GeoServer XML Injection) immediately, as it is actively exploited and the CISA remediation deadline has passed.
2. Apply emergency patches for CVE-2026-138445 (Umami SQL Injection, CVSS 9.9) to prevent unauthorized database access and data exfiltration.
3. Remediate CVE-2026-104378 and CVE-2026-130477 (CVSS 8.8 kernel vulnerabilities) to eliminate memory corruption and use-after-free attack vectors.
4. Audit and patch all 20 newly added CISA KEV entries, prioritizing TYPO3, Drupal Core, and remaining GeoServer instances across the environment.
5. Conduct a full inventory of applications affected by the remaining 94 high-severity CVEs and establish a risk-prioritized patch schedule within 30 days.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-104376 | 7.7 | 2026-11-29 | The kernel object core framework (kernel/obj_core.c) linked every participating kernel object (semaphores, mutexes, mess |
| CVE-2026-104378 | 8.8 | 2026-11-29 | The Synopsys DesignWare I3C controller driver (drivers/i3c/i3c_dw.c) builds one command descriptor per target when issui |
| CVE-2026-105415 | 7.0 | 2026-11-29 | The Espressif MCPWM PWM driver (drivers/pwm/pwm_mc_esp32.c) indexed its per-channel configuration array config->channel_ |
| CVE-2026-130477 | 8.8 | 2026-11-29 | In the kernel's user-mode object management, unref_check() in kernel/userspace/userspace.c frees a dynamically allocated |
| CVE-2026-138311 | 7.5 | 2026-11-29 | A weakness has been identified in RT-Thread 5.3.0. This impacts the function get_rx_value64_of of the file components/df |
| CVE-2026-138331 | 7.3 | 2026-11-29 | A security flaw has been discovered in GopeedLab Gopeed up to 2.0.0-beta.3. The affected element is the function DoProxy |
| CVE-2026-138332 | 7.3 | 2026-11-29 | A weakness has been identified in xlang-ai OpenAgents up to ff2e46440699af1324eb25655b622c4a131265bb. The impacted eleme |
| CVE-2026-138444 | 7.8 | 2026-11-29 | CHGNet through 0.4.2 contains an insecure deserialization vulnerability that allows attackers to execute code because CH |
| CVE-2026-138445 | 9.9 | 2026-11-29 | Umami through 3.5.0 contains an sql injection vulnerability that allows share token holders or authenticated users to in |
| CVE-2026-138335 | 7.3 | 2026-11-30 | A flaw has been found in cshum imagor up to 1.9.12. Affected is the function Path of the file storage/filestorage/filest |
| CVE-2026-138354 | 9.9 | 2026-11-30 | A flaw has been found in Tenda AC6 15.03.05.19. This affects the function GetValue in the library libCfm.so of the file  |
| CVE-2026-138355 | 10.0 | 2026-11-30 | A vulnerability has been found in D-Link R95 1.04B04Beta. This impacts the function SetTriggerPPPoEValidate of the file  |
| CVE-2026-138356 | 9.1 | 2026-11-30 | A vulnerability was found in D-Link DMS-3130 and DXS-3130 1.20.P006. Affected is an unknown function of the file applica |
| CVE-2026-138357 | 9.9 | 2026-11-30 | A vulnerability was determined in D-Link DMS-3130 and DXS-3130 1.20.P006. Affected by this vulnerability is an unknown f |
| CVE-2026-138358 | 9.9 | 2026-11-30 | A vulnerability was identified in D-Link DMS-3130 and DXS-3130 1.20.P006. Affected by this issue is the function http_im |
| CVE-2026-138361 | 10.0 | 2026-11-30 | A security vulnerability has been detected in D-Link R18 1.20.B01. This issue affects the function is_session_valid of t |
| CVE-2026-138362 | 10.0 | 2026-11-30 | A vulnerability was detected in D-Link R18 A1 1.20.B01. Impacted is the function GetDeviceSettings of the component http |
| CVE-2026-136125 | 8.7 | 2026-11-30 | A flaw was found in OpenShift's cluster-ingress-operator. The `openshift-ingress-operator-sail-library` ClusterRole, app |
| CVE-2026-138365 | 10.0 | 2026-11-30 | A vulnerability was found in D-Link R18 A1 1.20.B01. This affects the function is_session_valid of the file /bin/httpd.  |
| CVE-2026-138366 | 10.0 | 2026-11-30 | A vulnerability was determined in D-Link R18 A1 1.20.B01. This impacts the function GetDeviceSettings_put of the compone |
| CVE-2026-138600 | 8.1 | 2026-11-30 | PteroCA pterodactyl-addon (aka the pteroca-com/pterodactyl-addon Composer package) before 0.1.4 allows a non-admin user  |
| CVE-2026-138389 | 7.3 | 2026-11-30 | A vulnerability was detected in agent0ai agent-zero up to 2.16. Affected is the function requires_auth of the file helpe |
| CVE-2026-138391 | 10.0 | 2026-11-30 | A vulnerability has been found in D-Link DI-8100 16.07.26A1. Affected by this issue is the function httpd_do_recv of the |
| CVE-2026-138392 | 9.9 | 2026-11-30 | A vulnerability was found in Tenda CP3 Pro 27.5.52.101. This affects the function CNetApp::OnConfigNetwork of the file / |
| CVE-2026-138394 | 7.3 | 2026-11-30 | A vulnerability was identified in romzes13 WorkOrderCMS 0.1.0. This issue affects the function deleteWorkorder of the fi |
| CVE-2026-138395 | 7.3 | 2026-11-30 | A security flaw has been discovered in Black-coffe easy-php-cms 4ca1f761d05fd819b202daf1355ff46881a8f93a/acbb257b2afbf14 |
| CVE-2026-138650 | 8.8 | 2026-11-30 | Property Management System developed by ChanGate has a SQL Injection vulnerability. Authenticated remote attackers can i |
| CVE-2026-138651 | 8.8 | 2026-11-30 | Property Management System developed by ChanGate has a SQL Injection vulnerability, allowing authenticated remote attack |
| CVE-2026-138396 | 7.3 | 2026-11-30 | A weakness has been identified in Black-Coffe easy-php-cms 4ca1f761d05fd819b202daf1355ff46881a8f93a/acbb257b2afbf148c8e1 |
| CVE-2026-138397 | 7.3 | 2026-11-30 | A security vulnerability has been detected in anshikasharma09 Blood-Bank-Management-System 1.0. The impacted element is  |
| CVE-2026-90638 | 8.2 | 2026-11-30 | An uncontrolled memory access in the PDF export code of Apache OpenOffice versions through 4.1.16 allows a crafted CFF f |
| CVE-2026-127071 | 8.1 | 2026-11-30 | The affected products contain a use-after-free vulnerability in the WebSocket handling of the web server component. An u |
| CVE-2026-127072 | 7.5 | 2026-11-30 | The affected products perform insufficient validation of length values when processing WebVisu HTTP or WebSocket request |
| CVE-2026-127148 | 9.8 | 2026-11-30 | The CmpChannelMgr and CmpChannelMgrEmbedded components of the CODESYS Control runtime system performs improper length ch |
| CVE-2026-127149 | 7.1 | 2026-11-30 | The CmpRedundancy component of the CODESYS Control runtime system does not sufficiently verify authorization for redunda |
| CVE-2026-127167 | 7.2 | 2026-11-30 | The CmpLinuxRTDiag component of the CODESYS Control runtime system for Linux performs improper length checking when hand |
| CVE-2026-127169 | 7.5 | 2026-11-30 | The affected products do not properly handle certain return values generated during TCP connection processing. An unauth |
| CVE-2026-127170 | 7.5 | 2026-11-30 | The affected products contain a memory leak in the packet processing of the network stack. An unauthenticated remote att |
| CVE-2026-138402 | 7.3 | 2026-11-30 | A vulnerability was determined in anshikasharma09 Blood-Bank-Management-System up to 39e2aab0cd81a811e520cb63caab68d9dc2 |
| CVE-2026-138407 | 10.0 | 2026-11-30 | A vulnerability has been found in Beetel 777VR1 Broadband Router 01.00.09/01.00.09_55. This issue affects some unknown p |
| CVE-2026-79626 | 7.5 | 2026-11-30 | The affected products contain a use-after-free vulnerability in the WebSocket handling of the web server component. An u |
| CVE-2026-93583 | 7.6 | 2026-11-30 | A stored Cross-Site Scripting (XSS) vulnerability has been identified in EV Observe before 2026.2. An authenticated user |
| CVE-2026-138412 | 7.3 | 2026-11-30 | A security vulnerability has been detected in 0957822 reserve-system ad5e485ad450fdf51485ff4753fbd63e40699152. Affected  |
| CVE-2026-81057 | 7.8 | 2026-11-30 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Privilege Management v |
| CVE-2026-81060 | 7.8 | 2026-11-30 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Limitation of a Pathna |
| CVE-2026-115404 | 7.2 | 2026-11-30 | An OS command injection in the ubr_restore endpoint allows a remote attacker with administrative privileges to inject ar |
| CVE-2026-115405 | 7.5 | 2026-11-30 | An out-of-bounds read in the BACnet NPDU parser of the bacrouter service allows an unauthenticated remote attacker to cr |
| CVE-2026-115406 | 7.5 | 2026-11-30 | An out-of-bounds read in the BACnet NPDU parser of the bacrouter service allows an unauthenticated remote attacker to cr |
| CVE-2026-138416 | 9.9 | 2026-11-30 | A vulnerability was found in D-Link R15 1.22.01. This vulnerability affects the function save_CSID_SetDeviceSettings of  |
| CVE-2026-138417 | 10.0 | 2026-11-30 | A vulnerability was determined in Tenda AX9 22.03.01.46. This issue affects the function system of the file /goform/setM |
| CVE-2026-81062 | 8.4 | 2026-11-30 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Neutralization of Spec |
| CVE-2026-81066 | 7.7 | 2026-11-30 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Neutralization of Spec |
| CVE-2026-81068 | 9.1 | 2026-11-30 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Certificate Validation |
| CVE-2026-133637 | 8.8 | 2026-11-30 | Improper neutralization of special elements used in an expression language statement ('Expression Language Injection') v |
| CVE-2026-138424 | 10.0 | 2026-11-30 | A vulnerability has been found in TOTOLINK N350RT 9.3.5u.6466/9.3.5u.6468. Affected by this vulnerability is an unknown  |
| CVE-2026-56476 | 7.5 | 2026-11-30 | HCL Telco Observability is affected by an Improper Verification of Cryptographic Signature vulnerability in its JWT veri |
| CVE-2026-56477 | 8.8 | 2026-11-30 | HCL Telco Observability is affected by an Improper Authorization vulnerability in its admin endpoint access-control chec |
| CVE-2026-129973 | 7.2 | 2026-11-30 | Velociraptor allows administrators to restrict server-side VQL native file access to approved host directories. Plugins  |
| CVE-2026-137903 | 9.8 | 2026-11-30 | Improper neutralization of special elements used in an SQL command ('SQL injection') vulnerability in Yirmibeş Yazılım v |
| CVE-2026-138427 | 7.3 | 2026-11-30 | A vulnerability was identified in SourceCodester Real Estate Property Listing App 1.0. This vulnerability affects unknow |
| CVE-2026-138429 | 7.3 | 2026-11-30 | A weakness has been identified in sosedoff pgweb up to 0.17.0. Impacted is the function RunQuery of the file pkg/api/rou |
| CVE-2026-138700 | 7.5 | 2026-11-30 | A flaw was found in sstp-client. A stack-based buffer overflow in sstp_http_get() can be triggered when parsing HTTP hea |
| CVE-2026-138781 | 7.8 | 2026-11-30 | A flaw was found in the file-psd plugin in GIMP. Incorrect bounds checks when loading PSD alpha channel metadata can cau |
| CVE-2026-105966 | 7.5 | 2026-11-30 | Missing Authorization vulnerability in Apache Camel Undertow component.



This issue affects Apache Camel: from 4.0.0 b |
| CVE-2026-138434 | 7.3 | 2026-11-30 | A vulnerability was found in Zylon PrivateGPT up to 1.0.1. Affected is the function authenticated of the file private_gp |
| CVE-2026-138436 | 9.1 | 2026-11-30 | A vulnerability was identified in TRENDnet TEW-824DRU 1.00b18. Affected by this issue is some unknown functionality of t |
| CVE-2026-138437 | 7.3 | 2026-11-30 | A security flaw has been discovered in Tiandy Easy7 Integrated Management Platform up to 20261031. This affects the func |
| CVE-2026-107691 | 8.8 | 2026-11-30 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') in Black Duck Coverity Connect allo |
| CVE-2026-137018 | 9.8 | 2026-11-30 | Enclave OS Mini is a Rust-based runtime for confidential applications inside Intel SGX enclaves. Prior to base version 0 |
| CVE-2026-137019 | 9.1 | 2026-11-30 | Enclave OS Mini is a Rust-based runtime for confidential applications inside Intel SGX enclaves. Prior to enclave-os-min |
| CVE-2026-137021 | 8.2 | 2026-11-30 | Enclave OS Mini is a Rust-based runtime for confidential applications inside Intel SGX enclaves. Prior to enclave-vaults |
| CVE-2026-138438 | 7.3 | 2026-11-30 | A weakness has been identified in RackTables up to 0.22.0. This vulnerability affects the function init_config of the fi |
| CVE-2026-139872 | 8.1 | 2026-11-30 | Armatiek XSLWeb through 4.2.0 contains a path traversal vulnerability in the unzip XPath extension function that allows  |
| CVE-2026-139877 | 7.4 | 2026-11-30 | mysql2 before 3.25.0 contains an sql injection vulnerability in Connection.format() and Connection.escape() because quot |
| CVE-2026-139878 | 7.0 | 2026-11-30 | Cykooz fast_image_resize before 6.2.0 contains an integer overflow vulnerability in check_crop_box() that allows attacke |
| CVE-2026-139905 | 7.0 | 2026-11-30 | Intego NetUpdate through X9 contains a time-of-check time-of-use race condition that allows local unprivileged users to  |
| CVE-2026-100281 | 7.8 | 2026-11-30 | Improper validation of a file path in the WD Drive Manager service (WDDriveService.exe), installed by Western Digital WD |
| CVE-2026-102735 | 7.5 | 2026-11-30 | mcp-server-kubernetes is a Model Context Protocol server for Kubernetes cluster management. Prior to version 4.0.8, the  |
| CVE-2026-120705 | 8.6 | 2026-11-30 | GeoServer is an open source server that allows users to share and edit geospatial data. Prior to "org.geoserver:gs-wfs-c |
| CVE-2026-137022 | 7.4 | 2026-11-30 | Enclave OS Mini is a Rust-based runtime for confidential applications inside Intel SGX enclaves. Prior to enclave-os-min |
| CVE-2026-137024 | 7.5 | 2026-11-30 | Enclave OS Mini is a Rust-based runtime for confidential applications inside Intel SGX enclaves. Prior to enclave-os-min |
| CVE-2026-137025 | 7.5 | 2026-11-30 | Enclave OS Mini is a Rust-based runtime for confidential applications inside Intel SGX enclaves. Prior to enclave-os-min |
| CVE-2026-137026 | 7.7 | 2026-11-30 | Enclave OS Mini is a Rust-based runtime for confidential applications inside Intel SGX enclaves. Prior to enclave-os-min |
| CVE-2026-137031 | 7.5 | 2026-11-30 | arduino-esp32 is an Arduino core for the ESP32, ESP32-S2, ESP32-S3, ESP32-C3, ESP32-C6 and ESP32-H2 microcontrollers. Pr |
| CVE-2026-137179 | 9.1 | 2026-11-30 | arduino-esp32 is an Arduino core for the ESP32, ESP32-S2, ESP32-S3, ESP32-C3, ESP32-C6 and ESP32-H2 microcontrollers. Pr |
| CVE-2026-137180 | 9.9 | 2026-11-30 | Breeze is an open source IT platform combining remote monitoring and management, professional services automation, and a |
| CVE-2026-137182 | 9.1 | 2026-11-30 | Tinyauth is an authentication and authorization server. From 5.0.5 until 5.2.0, the /api/auth/nginx endpoint trusts a cl |
| CVE-2026-138670 | 9.8 | 2026-11-30 | A weakness has been identified in TOTOLINK X6000R up to 9.4.0cu.1458_B20250708. The impacted element is the function set |
| CVE-2023-54424 | 7.5 | 2026-11-30 | JIESHUN JieLink+ Intelligent Terminal Operation Platform contains a SQL injection vulnerability that allows unauthentica |
| CVE-2023-54425 | 9.8 | 2026-11-30 | Kedacom Phoenix surveillance platform streaming media server through 1R2SP8Fix5L contains an unrestricted file upload vu |
| CVE-2026-137183 | 8.5 | 2026-11-30 | Databasement is a self-hosted database backup management application. From 1.2.0 until 1.7.2, authenticated users with v |
| CVE-2026-137184 | 7.8 | 2026-11-30 | PowerShell MCP is a Model Context Protocol server for headless Windows operations. Prior to 0.5.3, the winrm_exec tool p |
| CVE-2026-137185 | 7.3 | 2026-11-30 | Code Graph RAG is an AI-powered knowledge graph and retrieval system for querying, understanding, and editing multi-lang |
| CVE-2026-139817 | 7.3 | 2026-11-30 | A security flaw has been discovered in DeepSeek-AI DeepGEMM 2.8.1/2.8.2. The affected element is the function fp8_fp4_mq |
| CVE-2026-139989 | 7.8 | 2026-11-30 | Languagemodels 1.0.0 contains a template injection vulnerability in Config.use_hf_model that allows remote attackers to  |
| CVE-2026-139990 | 7.5 | 2026-11-30 | GLPI 11.0.0 before 11.0.9 contains an unauthenticated sql injection vulnerability in the planning availability check via |
| CVE-2026-125628 | 7.5 | 2026-11-30 | A **type confusion** has been found in the ldapsrv_do_call() function in ldap_backend.c of the LDAP server in the **Samb |
| CVE-2026-140033 | 8.4 | 2026-11-30 | Shift Crypto BitBox02 firmware before 9.26.2 and bootloader before 1.2.0 contain an out-of-bounds write in hid_req() tha |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-125160 | TYPO3 / TYPO3 CMS | 2026-11-30 | 2026-12-14 | Unknown |
| CVE-2026-61500 | Rejetto / HTTP File Server (HFS) | 2026-11-30 | 2026-12-03 | Unknown |
| CVE-2026-120705 | OSGeo / GeoServer | 2026-11-27 | 2026-11-30 | Unknown |
| CVE-2026-129243 | OSGeo / GeoServer | 2026-11-27 | 2026-11-30 | Unknown |
| CVE-2026-136716 | Drupal / Core | 2026-11-27 | 2026-11-30 | Unknown |
| CVE-2026-103406 | Hewlett Packard Enterprise (HPE) / Juniper Session Smart Conductor and Session Smart Router | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2026-133469 | Vates / Xen Orchestra | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2025-41450 | Danfoss / AK-SM 800A Series | 2026-11-25 | 2026-12-09 | Unknown |
| CVE-2023-25914 | Danfoss / AK-SM 800A Series | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2023-25915 | Danfoss / AK-SM 800A Series | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2026-133324 | Mitel / MiCollab | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2026-133275 | Mitel / MiCollab | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2026-133311 | Mitel / MiCollab | 2026-11-25 | 2026-12-09 | Unknown |
| CVE-2026-133303 | Mitel / MiCollab | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2026-133323 | Mitel / MiCollab | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2026-132224 | Optimizely / Web Experimentation | 2026-11-24 | 2026-11-27 | Unknown |
| CVE-2026-131914 | Idunno / AntiCsrf | 2026-11-24 | 2026-11-27 | Unknown |
| CVE-2026-132165 | Drupal / Core | 2026-11-24 | 2026-11-27 | Unknown |
| CVE-2026-133968 | Project MONAI / MONAI Label | 2026-11-23 | 2026-11-26 | Unknown |
| CVE-2026-134624 | N-able / MailAssure | 2026-11-23 | 2026-11-26 | Unknown |

---

*Total entries in CISA KEV catalog: 1810*