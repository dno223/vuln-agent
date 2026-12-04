# Vulnerability Intelligence Report

**Date:** 2026-12-04  
**Generated:** 2026-12-04T16:39:39Z  

---

## Executive Summary

Our environment faces significant cybersecurity exposure across 120 high-severity vulnerabilities, with 6 newly added CISA Known Exploited Vulnerabilities (KEVs) requiring immediate attention. Critical findings include an unauthenticated LDAP exploit in FreeIPA, multiple data source proxy abuse vulnerabilities in Grafana plugins, and a replication session flaw in 389-ds-base. Active exploitation has been confirmed by CISA for vulnerabilities in Acronis Backup, TYPO3 CMS, Rejetto HFS, and GeoServer. While no monitored CVEs currently overlap with the KEV catalog, the breadth of high-severity findings and active exploits in the wild represent a material risk to data confidentiality and system integrity.

---

## Risk Narrative

The current threat landscape reflects a convergence of unauthenticated attack vectors, insider-threat-capable data source abuses, and actively exploited third-party software vulnerabilities. Attackers exploiting FreeIPA or 389-ds-base flaws could gain unauthorized directory access, potentially compromising identity infrastructure. Grafana plugin vulnerabilities enable authenticated but low-privileged users to pivot beyond their intended access, risking data exfiltration from cloud monitoring services. CISA KEV entries confirm real-world exploitation of Acronis, TYPO3, Rejetto HFS, and GeoServer, increasing the likelihood of ransomware, data theft, or service disruption. Collectively, these vulnerabilities threaten data confidentiality, operational continuity, and regulatory compliance, warranting urgent prioritization.

---

## Prioritized Action Items

1. Immediately patch or mitigate all 6 CISA KEV entries, prioritizing Acronis Backup and GeoServer vulnerabilities due to confirmed active exploitation.
2. Remediate CVE-2026-102498 in FreeIPA by restricting VLV ACI proxy rights to prevent unauthenticated LDAP client access.
3. Audit and restrict Grafana data source query permissions to mitigate proxy abuse vulnerabilities across Zabbix, Azure Data Explorer, Datadog, Dynatrace, and Wavefront integrations.
4. Address CVE-2026-121847 in 389-ds-base to eliminate the risk of privilege escalation via compromised replication bind DN sessions.
5. Establish a continuous KEV monitoring process to ensure any future overlap between internal CVEs and the CISA catalog triggers immediate escalation and patching.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-102498 | 8.1 | 2026-12-03 | A flaw was found in FreeIPA. The VLV feature entry's ACI grants the proxy right to unauthenticated clients. An unauthent |
| CVE-2026-106473 | 7.7 | 2026-12-03 | A user with query access to an Azure Data Explorer data source can override its cluster URL in a query or resource reque |
| CVE-2026-106474 | 7.1 | 2026-12-03 | A user with query access to an OpenSearch data source can use its resource proxy to send requests with arbitrary methods |
| CVE-2026-106476 | 7.1 | 2026-12-03 | A user with query access to an Amazon Managed Service for Prometheus data source can use its resource proxy to call arbi |
| CVE-2026-106477 | 7.1 | 2026-12-03 | A user with query access to an Azure Monitor Managed Service for Prometheus data source can use its resource proxy to ca |
| CVE-2026-106478 | 7.7 | 2026-12-03 | A user with query access to a Datadog data source can use its resource proxy to send GET requests to other Datadog API p |
| CVE-2026-106480 | 7.7 | 2026-12-03 | A user with query access to a Dynatrace data source can use its resource proxy to send GET requests to any path on the c |
| CVE-2026-106481 | 7.7 | 2026-12-03 | A user with query access to a Wavefront data source can use its resource proxy to send GET requests to any path on the c |
| CVE-2026-110338 | 8.2 | 2026-12-03 | A user with query access to a Zabbix data source can use its resource proxy to call Zabbix API methods with the data sou |
| CVE-2026-121847 | 7.2 | 2026-12-03 | A flaw was found in 389-ds-base. After a client authenticated as a replication bind DN establishes a replication session |
| CVE-2026-142651 | 8.6 | 2026-12-03 | WhoDB is an open source database management tool. From 0.47.0 until 0.134.0, legacy Bearer and Token cookie credentials  |
| CVE-2026-142652 | 7.7 | 2026-12-03 | Agenta is an open-source LLMOps platform. Prior to 0.122.5, the full-text content filter accepted by POST /api/spans/que |
| CVE-2026-142653 | 7.5 | 2026-12-03 | CloudBeaver is a cloud database manager. Prior to 26.1.3, the LDAP authentication provider does not safely neutralize in |
| CVE-2026-96433 | 8.7 | 2026-12-03 | A user with query access to a Snowflake data source can wrap PUT or GET commands in a SQL macro to get past the file-tra |
| CVE-2026-143860 | 7.3 | 2026-12-03 | A flaw has been found in macrozheng mall-swarm up to 1.0.3. Affected is the function MinioController.upload of the file  |
| CVE-2026-144268 | 8.8 | 2026-12-03 | Zealot 5.3.0 through 6.2.2 contains a missing authorization vulnerability in Api::CollaboratorsController#create that al |
| CVE-2026-144293 | 7.5 | 2026-12-03 | websocket-driver is a WebSocket protocol handler with pluggable input and output. Prior to 0.9.2, a server created with  |
| CVE-2026-144294 | 7.5 | 2026-12-03 | websocket-driver is a WebSocket protocol handler with pluggable input and output. Prior to 0.9.2, after a server calls c |
| CVE-2026-144295 | 7.5 | 2026-12-03 | websocket-driver is a WebSocket protocol handler with pluggable input and output. Prior to 0.8.3, a server with allowDra |
| CVE-2026-144302 | 7.5 | 2026-12-03 | websocket-driver is a WebSocket protocol handler with pluggable input and output. Prior to 0.8.3, after a server calls c |
| CVE-2026-144303 | 7.5 | 2026-12-03 | websocket-driver is a WebSocket protocol handler with pluggable input and output. Prior to 0.8.3, an application followi |
| CVE-2026-144306 | 7.5 | 2026-12-03 | Socket.IO enables bidirectional and low-latency communication for every platform. Prior to 6.6.13, the Engine.IO server  |
| CVE-2026-144324 | 7.0 | 2026-12-03 | i18n is a lightweight translation module for Node.js and Express.js with dynamic JSON storage. Prior to 0.15.4, i18n.__( |
| CVE-2026-124158 | 8.8 | 2026-12-03 | IBM i 7.3, 7.4, 7.5, and 7.6 could allow an authenticated user to gain elevated privileges due to an unqualified library |
| CVE-2026-143861 | 7.3 | 2026-12-03 | A vulnerability has been found in Deloitte Digital-T-Suite Enterprise Tax Platform up to 20261025. Affected by this vuln |
| CVE-2026-143862 | 8.3 | 2026-12-03 | A vulnerability was found in ProFTPD up to 1.3.10rc5. Affected by this issue is the function auth_user of the file modul |
| CVE-2026-143869 | 7.3 | 2026-12-03 | A weakness has been identified in OpenBMB Internet of Agents up to 9d78e88e47160eb42ee1ee8538c05e1c2c47877a. Impacted is |
| CVE-2026-143882 | 7.5 | 2026-12-03 | A weakness has been identified in Edimax BR-6208AC 1.03. This issue affects some unknown processing of the file /bin/web |
| CVE-2026-143883 | 9.1 | 2026-12-03 | A flaw has been found in Edimax BR-6208AC 1.03. The impacted element is the function formAccept of the file /goform/form |
| CVE-2026-144407 | 7.2 | 2026-12-03 | Vue I18n is the internationalization plugin for Vue.js. In versions 9.14.5 and 10.0.8, and from 11.1.10 until 11.4.19 an |
| CVE-2026-144408 | 7.2 | 2026-12-03 | Vue I18n is the internationalization plugin for Vue.js. In versions 9.14.5 and 10.0.8, and from 11.1.10 until 11.4.19 an |
| CVE-2026-144409 | 7.3 | 2026-12-03 | Vue I18n is the internationalization plugin for Vue.js. From 7.0.0 until 11.4.14 and from 12.0.0-alpha.1 until 12.0.0-al |
| CVE-2026-18155 | 9.6 | 2026-12-03 | IBM Financial Transaction Manager (FTM) 4.0.6.0 through 4.0.6.0 iFix6, 4.0.7.0, 4.0.8.0, 4.0.9.0, 4.0.10.0, and 4.0.11.0 |
| CVE-2026-18158 | 9.6 | 2026-12-03 | IBM Financial Transaction Manager (FTM) 4.0.6.0 through 4.0.6.0 iFix6, 4.0.7.0, 4.0.8.0, 4.0.9.0, 4.0.10.0, and 4.0.11.0 |
| CVE-2026-18160 | 9.6 | 2026-12-03 | IBM Financial Transaction Manager (FTM) 4.0.6.0 through 4.0.6.0 iFix6, 4.0.7.0, 4.0.8.0, 4.0.9.0, 4.0.10.0, and 4.0.11.0 |
| CVE-2026-18168 | 9.8 | 2026-12-03 | IBM Financial Transaction Manager (FTM) 4.0.6.0 through 4.0.6.0 iFix6, 4.0.7.0, 4.0.8.0, 4.0.9.0, 4.0.10.0,  and 4.0.11. |
| CVE-2026-86092 | 7.0 | 2026-12-03 | The user-mode verifier for the I2S configure system call, z_vrfy_i2s_configure() in drivers/i2s/i2s_handlers.c, validate |
| CVE-2026-108183 | 9.8 | 2026-12-03 | IBM i 7.3, 7.4, 7.5, and 7.6 could allow an unauthenticated remote attacker to execute arbitrary commands in Advanced Jo |
| CVE-2026-143935 | 9.1 | 2026-12-03 | A vulnerability has been found in Edimax BR-6208AC 1.03. This affects the function formWlbasic of the file /goform/formW |
| CVE-2026-144437 | 7.5 | 2026-12-03 | PAPPL through 1.4.13 contains a divide-by-zero vulnerability in papplJobFilterImage() in pappl/job-filter.c that allows  |
| CVE-2026-144438 | 7.5 | 2026-12-03 | PAPPL 1.2.0 through 1.4.13 contains an integer overflow vulnerability in papplJobFilterImage() in pappl/job-filter.c whe |
| CVE-2026-144441 | 7.5 | 2026-12-03 | Medusa 1.8.0 through 1.20.11 and 2.8.5 before 2.18.0 contains a prototype pollution vulnerability in buildOrder() (packa |
| CVE-2026-141347 | 7.1 | 2026-12-03 | A deserialization flaw in the BSON object-mapping component of the MongoDB Java Driver allows a type-name value carried  |
| CVE-2026-77300 | 7.1 | 2026-12-03 | ITFlow provides an IT documentation, ticketing and accounting system for small managed service providers. In versions 26 |
| CVE-2026-118743 | 9.6 | 2026-12-04 | Server-side request forgery in Microsoft Copilot allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-126604 | 7.4 | 2026-12-04 | sanitize-filename (PyPI) < 1.2.1 is vulnerable to path traversal attacks. sanitize() removed blacklisted characters befo |
| CVE-2026-133300 | 10.0 | 2026-12-04 | Incorrect authorization in Azure Center for SAP Solutions allows an unauthorized attacker to execute code over a network |
| CVE-2026-139934 | 9.8 | 2026-12-04 | Incorrect authorization in Azure API Management allows an unauthorized attacker to elevate privileges over a network. |
| CVE-2026-144446 | 7.8 | 2026-12-04 | bitproto before 1.3.3 contains a code injection vulnerability that allows attackers to inject code into generated source |
| CVE-2026-144447 | 7.8 | 2026-12-04 | MassCube before 1.2.23 contains an insecure deserialization vulnerability that allows attackers to execute code by suppl |
| CVE-2026-144448 | 7.8 | 2026-12-04 | Cell-ACDC through 1.9.0 contains a code injection vulnerability that allows attackers to execute code by supplying malic |
| CVE-2026-144449 | 7.8 | 2026-12-04 | NNPDF EKO through 0.15.8 contains a path traversal vulnerability in EKO.read that allows attackers to write files outsid |
| CVE-2026-144450 | 7.8 | 2026-12-04 | galpy through 1.12.2 contains an insecure deserialization vulnerability that allows attackers to execute code by supplyi |
| CVE-2026-144451 | 7.8 | 2026-12-04 | VIP (vip-hci) through 2.1.2 contains an unsafe deserialization vulnerability in Saveable.load that allows attackers to e |
| CVE-2026-144457 | 7.5 | 2026-12-04 | CERN ROOT before 6.40.00 contains a stack-based buffer overflow vulnerability in TAuthenticate::SecureRecv() in net/auth |
| CVE-2026-144458 | 7.8 | 2026-12-04 | CERN ROOT before 6.40.00 contains a heap-based buffer overflow vulnerability in the loops that decompress multi-block pa |
| CVE-2026-144468 | 7.3 | 2026-12-04 | NGINX Unit 1.29.0 through 1.35.0 and the FreeUnit fork before 1.37.2 contain an OS command injection vulnerability in th |
| CVE-2026-144473 | 7.0 | 2026-12-04 | Knot DNS 3.4.1 before 3.5.9 and 3.6.x before 3.6.1 contain a link following vulnerability in self_key() in src/libknot/q |
| CVE-2026-144474 | 7.5 | 2026-12-04 | Knot Resolver 6.0.9 before 6.5.1 contains a loop with unreachable exit condition in validate_keyset() in lib/layer/valid |
| CVE-2026-144475 | 7.5 | 2026-12-04 | readsb before 3.16.8 contains a NULL pointer dereference vulnerability in readProxy() in net_io.c that searches a PROXY  |
| CVE-2026-144476 | 7.5 | 2026-12-04 | readsb 3.14.1607 before 3.16.8 contains an improper length validation vulnerability in readAsterix() in net_io.c that tr |
| CVE-2026-144477 | 8.2 | 2026-12-04 | readsb 3.14.1607 before 3.16.8 contains a heap-based buffer overflow vulnerability in readFspec() in net_io.c that copie |
| CVE-2026-144499 | 8.1 | 2026-12-04 | ASN1SCC before 4.7.0.1 contains an out-of-bounds write vulnerability in the SequenceOf_decode template in StgC/xer_c.stg |
| CVE-2026-144500 | 8.1 | 2026-12-04 | ASN1SCC before 4.7.0.1 contains a buffer overflow vulnerability in Xer_DecodePrimitiveElement() in asn1crt/asn1crt_encod |
| CVE-2026-144501 | 8.8 | 2026-12-04 | Improperly controlled model selection in the license and generic JSON import of Hermine before 0.7.1 allows an authentic |
| CVE-2026-77417 | 8.8 | 2026-12-04 | Local CI is a ground-up rewrite of the GitHub Actions orchestration layer that runs entirely on a personal machine. From |
| CVE-2026-77418 | 8.8 | 2026-12-04 | Local CI is a ground-up rewrite of the GitHub Actions orchestration layer that runs entirely on a personal machine. From |
| CVE-2026-144572 | 7.5 | 2026-12-04 | @libp2p/kad-dht through 16.4.11 contains a record validation bypass in verifyRecord that allows unauthenticated remote p |
| CVE-2026-144574 | 7.5 | 2026-12-04 | geopy through 2.5.0 contains a regular expression denial of service vulnerability in Point.from_string() that allows rem |
| CVE-2026-144576 | 7.8 | 2026-12-04 | PDM through 2.29.8 contains a code execution vulnerability that allows malicious repositories to run scripts by shipping |
| CVE-2026-144579 | 8.6 | 2026-12-04 | curl_cffi 0.15.0 through 0.17.0 contains a server-side request forgery protection bypass in allow_redirects='safe' mode  |
| CVE-2026-144586 | 8.2 | 2026-12-04 | LangBot through 4.11.9 contains a symlink following vulnerability in MCP stdio workspace staging that allows sandboxed c |
| CVE-2026-144588 | 8.1 | 2026-12-04 | turbo-graph 2.8.9 before 3.0.0 contains a cross-site request forgery vulnerability that allows malicious web pages to ru |
| CVE-2026-144590 | 7.5 | 2026-12-04 | adm-zip through 0.6.1 contains a denial of service vulnerability that allows remote attackers to crash Node.js processes |
| CVE-2026-144598 | 8.1 | 2026-12-04 | Homebox 0.22.0-rc.2 through 0.27.1 contains an authentication bypass vulnerability in UserService.LoginOIDC that allows  |
| CVE-2026-144603 | 7.6 | 2026-12-04 | PostGIS before 3.7.0 contains an integer overflow vulnerability in rt_raster_generate_new_band that allows authenticated |
| CVE-2026-144607 | 8.3 | 2026-12-04 | Tencent WeKnora 0.3.2 through 0.9.1 contains an incorrect authorization vulnerability that allows any self-registered te |
| CVE-2026-144611 | 7.2 | 2026-12-04 | modified eCommerce Shopsoftware through 3.3.0 contains an SQL injection vulnerability that allows authenticated administ |
| CVE-2026-144622 | 7.5 | 2026-12-04 | tusd before 2.10.3 contains an improper access control vulnerability in the gcsstore backend that allows unauthenticated |
| CVE-2026-144663 | 7.5 | 2026-12-04 | MariaDB Server before 10.6.25, 10.7 through 10.11.x before 10.11.16, 11.0 through 11.4.x before 11.4.10, 11.5 through 11 |
| CVE-2026-144665 | 8.8 | 2026-12-04 | Supabase Studio before commit 0433eeb5f5cc (supabase/studio Docker image before 2026.06.01-sha-a4334a2) contains an SQL  |
| CVE-2026-144673 | 7.2 | 2026-12-04 | UVdesk core-framework through 1.1.7 contains a privilege escalation vulnerability that allows agents with the agent-mana |
| CVE-2026-144674 | 8.1 | 2026-12-04 | UVdesk core-framework through 1.1.7 contains a missing authorization vulnerability in EmailSettingsXHR::updateSettingsXH |
| CVE-2026-144677 | 7.7 | 2026-12-04 | Flagsmith 2.215.0 through 2.297.1 contains a credential exposure vulnerability that allows organisation members to leak  |
| CVE-2026-144679 | 7.4 | 2026-12-04 | Thanos through 0.42.5 contains a path traversal vulnerability in Receive that allows unauthenticated remote-write client |
| CVE-2026-80215 | 7.4 | 2026-12-04 | Mahara before 25.04.8 and 26.04.2 has a weak password recovery mechanism for a forgotten password. |
| CVE-2026-105101 | 8.8 | 2026-12-04 | An OS command injection vulnerability in the ping diagnostic function (InternetState.java) in Elinktek UZ801 4G LTE USB  |
| CVE-2026-105102 | 8.8 | 2026-12-04 | An authentication bypass vulnerability in the Boa web interface of BDCOM routers allows unauthenticated attackers to dow |
| CVE-2026-105103 | 9.8 | 2026-12-04 | A backdoor in Elinktek UZ801 4G LTE USB Dongle firmware UFI003S_V03_ZX_DD_250226 and earlier allows the manufacturer to  |
| CVE-2026-105104 | 9.8 | 2026-12-04 | Use of hard-coded credentials in Elinktek UZ801 4G LTE USB Dongle firmware UFI003S_V03_ZX_DD_250226 and earlier allows u |
| CVE-2026-136988 | 8.1 | 2026-12-04 | The Extra Product Options & Add-Ons for WooCommerce plugin for WordPress is vulnerable to Arbitrary File Upload in all v |
| CVE-2026-144510 | 7.3 | 2026-12-04 | A security vulnerability has been detected in Discourse up to 2026.10.1. This affects the function UserCreator.assign_si |
| CVE-2026-118966 | 8.8 | 2026-12-04 | A missing authentication vulnerability in the SSH server of Nokia SR Linux allows an unauthenticated attacker with adjac |
| CVE-2026-136044 | 7.1 | 2026-12-04 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Nks Responsive Fil |
| CVE-2026-137449 | 8.1 | 2026-12-04 | Cross-Site request forgery (CSRF) vulnerability in DivvyDrive Bilişim Teknolojileri A.Ş. DivvyDrive allows Cross Site Re |
| CVE-2026-138128 | 7.1 | 2026-12-04 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Nks Vertical News  |
| CVE-2026-81133 | 8.4 | 2026-12-04 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Certificate Validation |
| CVE-2026-81135 | 8.8 | 2026-12-04 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Neutralization of Spec |
| CVE-2026-81136 | 7.1 | 2026-12-04 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains a Missing Authentication for Criti |
| CVE-2026-81137 | 8.4 | 2026-12-04 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains a Server-Side Request Forgery (SSR |
| CVE-2026-81138 | 7.8 | 2026-12-04 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Neutralization of Spec |
| CVE-2026-81139 | 7.1 | 2026-12-04 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Limitation of a Pathna |
| CVE-2026-81143 | 7.1 | 2026-12-04 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains a Missing Authentication for Criti |
| CVE-2026-144467 | 8.1 | 2026-12-04 | Dolibarr ERP CRM 6.0.0 before 24.0.0 contains an insecure direct object reference vulnerability in htdocs/user/bank.php, |
| CVE-2026-119101 | 7.9 | 2026-12-04 | A flaw was found in runc. This vulnerability allows an attacker to break container isolation by supplying a malicious co |
| CVE-2026-119614 | 7.9 | 2026-12-04 | A flaw was found in CRIU. This vulnerability allows an attacker to break container isolation by supplying a malicious co |
| CVE-2026-121827 | 9.8 | 2026-12-04 | ZohoCorp ManageEngine Applications Manager versions 182800 and below were affected by an remote command execution vulner |
| CVE-2026-123027 | 8.0 | 2026-12-04 | ZohoCorp ManageEngine Applications Manager versions 182600 and below were affected by an improper authorization vulnerab |
| CVE-2026-125736 | 7.5 | 2026-12-04 | ZohoCorp ManageEngine Applications Manager versions 182000 and below were affected by an denial-of-service vulnerability |
| CVE-2026-130609 | 10.0 | 2026-12-04 | Deserialization of untrusted data vulnerability in DİA Yazılım Sanayi ve Ticaret A.Ş. DİA ERP allows Cross Frame Scripti |
| CVE-2026-139866 | 8.8 | 2026-12-04 | Authorization bypass through User-Controlled key vulnerability in TÜBİTAK BİLGEM Yazılım Teknolojileri Araştırma Enstitü |
| CVE-2026-139828 | 8.2 | 2026-12-04 | Improper neutralization of special elements used in an LDAP query ('LDAP injection') vulnerability in TÜBİTAK BİLGEM Yaz |
| CVE-2026-144944 | 8.1 | 2026-12-04 | Dolibarr ERP CRM versions 22.0.0 through 24.0.3 contain a broken object-level authorization vulnerability in the EventAt |
| CVE-2026-144743 | 7.5 | 2026-12-04 | A vulnerability has been found in D-Link DIR-878 1.20B05. This impacts the function GetCAPTCHAsetting of the file /bin/p |
| CVE-2026-144745 | 7.3 | 2026-12-04 | A vulnerability was determined in OpenBMB Internet of Agents up to 9d78e88e47160eb42ee1ee8538c05e1c2c47877a. Affected by |
| CVE-2026-144956 | 7.4 | 2026-12-04 | Hoverfly before 1.12.17 contains an improper certificate validation vulnerability in GetHttpClient in core/http.go that  |
| CVE-2026-144962 | 7.2 | 2026-12-04 | Nginx UI from 2.4.1 before 2.9.2 contains a directive denylist bypass in internal/config/validation.go that allows authe |
| CVE-2026-144965 | 7.5 | 2026-12-04 | Docutils before 0.23.1 contains a local file disclosure vulnerability in the HTML and ODT writers that embed image direc |
| CVE-2026-144969 | 8.1 | 2026-12-04 | ZITADEL 4.0.0 before 4.20.8 contains an account takeover vulnerability in Login V2 that allows unauthenticated attackers |
| CVE-2026-144971 | 7.1 | 2026-12-04 | compressing before 2.1.4 contains a symlink containment bypass in makeUncompressFn in lib/utils.js that lets attackers p |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-87887 | Acronis / Acronis Backup | 2026-12-03 | 2026-12-17 | Unknown |
| CVE-2026-125160 | TYPO3 / TYPO3 CMS | 2026-11-30 | 2026-12-14 | Unknown |
| CVE-2026-61500 | Rejetto / HTTP File Server (HFS) | 2026-11-30 | 2026-12-03 | Unknown |
| CVE-2026-120705 | OSGeo / GeoServer | 2026-11-27 | 2026-11-30 | Unknown |
| CVE-2026-129243 | OSGeo / GeoServer | 2026-11-27 | 2026-11-30 | Unknown |
| CVE-2026-136716 | Drupal / Core | 2026-11-27 | 2026-11-30 | Unknown |

---

*Total entries in CISA KEV catalog: 1811*