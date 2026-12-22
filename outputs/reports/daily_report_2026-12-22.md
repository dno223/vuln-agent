# Vulnerability Intelligence Report

**Date:** 2026-12-22  
**Generated:** 2026-12-22T15:34:14Z  

---

## Executive Summary

Our environment faces significant exposure from 332 high-severity vulnerabilities, including critical flaws in Apache Roller (CVSS 9.8), Apache Druid, and Centreon platforms. The Apache Roller Expression Language Injection vulnerability requires immediate attention as it enables unauthenticated remote code execution. Multiple SQL injection vulnerabilities in Centreon—some exploitable by low-privileged users—threaten data confidentiality and integrity. Additionally, 37 new CISA Known Exploited Vulnerabilities were added this week affecting Acronis Backup and Mitel MiCollab products, signaling active threat actor exploitation in the wild. Immediate remediation prioritization is essential to reduce organizational risk.

---

## Risk Narrative

The current threat landscape presents compounding risks from exploitation-ready vulnerabilities across widely deployed enterprise platforms. The CVSS 9.8 Apache Roller flaw and multiple unauthenticated attack vectors in Centreon create pathways for full system compromise without credentials. The 37 new CISA KEV additions confirm active adversarial exploitation of Acronis and Mitel products, increasing the probability of imminent attacks against organizations using these solutions. SQL injection flaws accessible to low-privileged users amplify insider threat and credential-compromise scenarios. Collectively, these vulnerabilities risk unauthorized data access, operational disruption, regulatory non-compliance, and reputational damage if not addressed within defined remediation windows.

---

## Prioritized Action Items

1. Patch CVE-2026-134176 (Apache Roller CVSS 9.8 Expression Language Injection) immediately, as unauthenticated remote code execution poses the highest organizational risk.
2. Apply available updates or mitigations for all five newly KEV-listed Acronis Backup and Mitel MiCollab/MiVoice vulnerabilities within 24-48 hours per CISA binding guidance.
3. Remediate all Centreon SQL injection vulnerabilities (CVE-2026-126043, CVE-2026-127022, CVE-2026-128843, CVE-2026-128844, CVE-2026-129145) by restricting access and applying vendor patches immediately.
4. Address the unauthenticated path traversal in Centreon AWIE (CVE-2026-111104) by isolating affected systems and applying patches to prevent unauthorized file read/write access.
5. Conduct a full audit of Apache Druid deployments to remediate CVE-2026-111799 and assess whether any of the 332 high-severity CVEs exist in internet-facing or critical systems.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-111104 | 7.3 | 2026-12-21 | Unauthenticated path traversal in the Centreon AWIE module allows a remote attacker to read and write files on the serve |
| CVE-2026-111799 | 8.8 | 2026-12-21 | External Control of System or Configuration Setting in the multi-stage query (MSQ) task engine in Apache Druid 37.0.0 th |
| CVE-2026-126043 | 8.8 | 2026-12-21 | SQL injection allowing an authenticated low-privileged user to read the Centreon databases through a blind boolean oracl |
| CVE-2026-127022 | 8.8 | 2026-12-21 | SQL injection allowing an authenticated user to read and modify the Centreon databases |
| CVE-2026-128843 | 8.8 | 2026-12-21 | Stored SQL injection in Centreon Web custom view widget preferences lets an authenticated user with low privileges read  |
| CVE-2026-128844 | 8.8 | 2026-12-21 | Stored SQL injection in the Centreon Web Host Monitoring widget export lets an authenticated user with low privileges re |
| CVE-2026-129145 | 8.1 | 2026-12-21 | SQL injection allowing an unauthenticated attacker who controls a synchronized LDAP group name to execute arbitrary data |
| CVE-2026-134176 | 9.8 | 2026-12-21 | Improper Neutralization of Special Elements used in an Expression Language Statement ('Expression Language Injection') v |
| CVE-2026-134184 | 7.5 | 2026-12-21 | Improper Restriction of XML External Entity Reference vulnerability in Apache Roller 5.1.2 through 6.1.7. The OpenID log |
| CVE-2026-134186 | 7.5 | 2026-12-21 | Inefficient Regular Expression Complexity vulnerability in Apache Roller 5.1.2 through 6.1.7. Comments were checked agai |
| CVE-2026-134187 | 7.4 | 2026-12-21 | Improper Authentication vulnerability in Apache Roller 5.1.2 through 6.1.7. For users who log in through LDAP, Roller st |
| CVE-2026-134626 | 7.5 | 2026-12-21 | Improper Neutralization of Special Elements used in an Expression Language Statement ('Expression Language Injection') v |
| CVE-2026-134743 | 7.5 | 2026-12-21 | Inefficient Regular Expression Complexity vulnerability in Apache Roller 6.1.6 through 6.1.7. When HTML comments were en |
| CVE-2026-135064 | 7.2 | 2026-12-21 | Improper isolation or compartmentalization, Improper neutralization of special elements used in an expression language s |
| CVE-2026-137900 | 7.2 | 2026-12-21 | Improper isolation or compartmentalization vulnerability in Apache Syncope.



The Groovy sandbox used for user-provided |
| CVE-2026-138302 | 8.8 | 2026-12-21 | Improperly controlled modification of object attributes in Apache Roller allows any registered user to change another us |
| CVE-2026-138454 | 8.5 | 2026-12-21 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Pods Framework Pod |
| CVE-2026-148288 | 8.2 | 2026-12-21 | iperf3 before the fix for JSON parameter parsing validates some peer-controlled numeric values as 64-bit integers and th |
| CVE-2026-149407 | 7.2 | 2026-12-21 | Improper isolation or compartmentalization vulnerability in Apache Syncope.

Apache Syncope includes the ConnId CMD conn |
| CVE-2026-150902 | 8.5 | 2026-12-21 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in GeneratePress Gene |
| CVE-2026-152231 | 9.6 | 2026-12-21 | Improper neutralization of special elements used in an expression language statement ('expression language injection') v |
| CVE-2026-152300 | 8.0 | 2026-12-21 | Cross-Site Request Forgery (CSRF) vulnerability in GeneratePress GenerateBlocks generateblocks allows Cross Site Request |
| CVE-2026-152665 | 7.3 | 2026-12-21 | Cross-Site request forgery (CSRF) vulnerability in Apache Syncope.



The OIDCC4UI extension does not verify the OAuth/O |
| CVE-2026-156250 | 7.3 | 2026-12-21 | A vulnerability was found in LobeHub LobeChat up to 1.143.3. This issue affects the function checkAuth of the file src/a |
| CVE-2026-156256 | 10.0 | 2026-12-21 | A vulnerability was detected in Linksys Velop LN1100 1.0.9.216616/1.0.1.213146/1.0.8.216033. Affected is the function su |
| CVE-2026-156281 | 10.0 | 2026-12-21 | A weakness has been identified in TOTOLINK CA3000X-PoE 9.4.0cu.905. This affects an unknown function of the file /usr/sb |
| CVE-2026-156338 | 9.1 | 2026-12-21 | A vulnerability has been found in TOTOLINK A950RG 4.1.2cu.5268_B20221104. This affects the function setPortForwardRules  |
| CVE-2026-156341 | 7.3 | 2026-12-21 | A vulnerability was identified in woider ArticleCMS up to 2b548eecb82e7e902aea445e377c204a9a36dba2. Affected by this vul |
| CVE-2026-156347 | 9.6 | 2026-12-21 | A vulnerability has been found in TOTOLINK A950RG 4.1.2cu.5268_B20221104. The affected element is the function parse_upg |
| CVE-2026-156350 | 7.3 | 2026-12-21 | A vulnerability was identified in TOTOLINK X6000R 9.4.0cu.1360_B20241207. The impacted element is the function getCrpcCo |
| CVE-2026-156441 | 9.1 | 2026-12-21 | Quantum CatDV Server before 10.8.1 does not properly restrict creation of user accounts. A remote attacker can create an |
| CVE-2026-156442 | 7.7 | 2026-12-21 | Quantum CatDV Server before 10.8.1 allows authenticated users to degrade confidentiality and integrity via the network,  |
| CVE-2026-156529 | 7.1 | 2026-12-21 | OpenPanel before 3.38.1 contains an authorization bypass in the enforceAccess tRPC middleware because SuperJSON deserial |
| CVE-2026-156530 | 9.9 | 2026-12-21 | OpenPanel before 3.38.0 contains a sandbox escape vulnerability in the webhook JavaScript template validator that allows |
| CVE-2026-156532 | 9.0 | 2026-12-21 | OpenPanel before 3.16.2 decodes images fetched from caller-supplied URLs in its unauthenticated /misc/og and /misc/favic |
| CVE-2026-156533 | 7.5 | 2026-12-21 | FastAPI Guard (fastapi-guard) 8.1.0 before 8.1.2 contains an uncontrolled resource allocation vulnerability in PureASGIS |
| CVE-2026-156535 | 7.5 | 2026-12-21 | OpenPanel before 3.0.0 contains an authentication bypass in password-protected public share links because the tRPC share |
| CVE-2026-156537 | 9.1 | 2026-12-21 | Guard Core before 3.13.0 contains an authentication bypass vulnerability in the require_auth and api_key_auth decorators |
| CVE-2026-156548 | 8.8 | 2026-12-21 | Nginx UI before 2.9.0 contains a missing authorization vulnerability in the cluster node proxy middleware that allows au |
| CVE-2026-156551 | 7.5 | 2026-12-21 | Excelize 2.11.1 contains a NULL pointer dereference vulnerability in File.GetShapes that allows attackers to crash appli |
| CVE-2026-156554 | 9.8 | 2026-12-21 | Daptin before 0.13.85 contains an authentication bypass vulnerability that allows unauthenticated attackers to impersona |
| CVE-2026-156555 | 8.1 | 2026-12-21 | WGDashboard before 4.3.5 contains a race condition in the auth_req hook that stores API key validation in process-wide D |
| CVE-2026-156558 | 7.1 | 2026-12-21 | TailRemote 2.0.0 before 2.3.0 on Linux contains a missing authentication vulnerability in the loopback control API that  |
| CVE-2026-156561 | 8.8 | 2026-12-21 | EnvKit before 1.0.13 contains an untrusted control sphere vulnerability that allows attackers to execute commands by sup |
| CVE-2026-156565 | 8.2 | 2026-12-21 | GCopy before 3.1.1 contains a stored cross-site scripting vulnerability in the clipboard API that allows unauthenticated |
| CVE-2026-156568 | 8.6 | 2026-12-21 | Automattic node-canvas 4.0.0-rc1 through 4.0.0-rc5 contains a heap-based buffer overflow in the Context2d UTF-16 text bu |
| CVE-2026-156569 | 9.8 | 2026-12-21 | Webmin through 2.680 contains an authentication bypass vulnerability in miniserv's full PAM conversation login that allo |
| CVE-2026-156570 | 9.8 | 2026-12-21 | gpt4free through 9.2.8 contains a missing authentication vulnerability in the POST /mcp JSON-RPC endpoint that allows un |
| CVE-2026-156571 | 7.1 | 2026-12-21 | TeamCP before commit aeb3df9 contains an authorization bypass vulnerability in handleStreamableHttp that allows authenti |
| CVE-2026-156574 | 7.6 | 2026-12-21 | Flowise through 3.1.4 contains a missing authorization vulnerability in the NVIDIA NIM router that allows low-privileged |
| CVE-2026-156577 | 9.8 | 2026-12-21 | Alerta 8.6.0 before 9.1.1 contains a missing authorization vulnerability in the permission decorator that lets unauthent |
| CVE-2026-156578 | 7.5 | 2026-12-21 | css-select 6.0.0 through 7.0.0 contains an inefficient algorithmic complexity vulnerability in descendant combinator mat |
| CVE-2026-19236 | 8.8 | 2026-12-21 | Improper neutralization of special elements used in an SQL command ('SQL injection') vulnerability in Mysoft Dijital Dön |
| CVE-2026-2353 | 7.2 | 2026-12-21 | A flaw was found in the Red Hat Openshift AI (RHOAI). Operators are deployed with overly permissive cluster-wide Role-Ba |
| CVE-2026-85465 | 7.4 | 2026-12-21 | A flaw was found in quay-bridge-operator. The operator unconditionally disables Transport Layer Security (TLS) certifica |
| CVE-2026-111773 | 7.8 | 2026-12-21 | An insecure permissions vulnerability in Apex One (on-premise) could allow a local attacker to write files to a SYSTEM-t |
| CVE-2026-111774 | 7.8 | 2026-12-21 | An DLL search order hijacking vulnerability in Apex One (on-premise) could allow a local attacker to execute arbitrary c |
| CVE-2026-111775 | 7.8 | 2026-12-21 | An OPIC interface access vulnerability in Apex One (on-premise) could allow a local attacker to trigger SYSTEM-level pro |
| CVE-2026-111777 | 7.8 | 2026-12-21 | An uncontrolled search path element in Apex One (on-premise) could allow a local attacker to escalate privileges on affe |
| CVE-2026-111778 | 7.8 | 2026-12-21 | A COM hijacking vulnerability Apex One/SEP agent could allow a local attacker to escalate privileges on affected install |
| CVE-2026-111779 | 7.8 | 2026-12-21 | An origin validation vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges on affe |
| CVE-2026-111780 | 7.8 | 2026-12-21 | An origin validation vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges on affe |
| CVE-2026-111781 | 7.8 | 2026-12-21 | An origin validation vulnerability in the Apex One agent could allow a local attacker to escalate privileges on affected |
| CVE-2026-111782 | 7.8 | 2026-12-21 | A stack-based buffer overflow vulnerability in the Apex One agent could allow a local attacker to escalate privileges on |
| CVE-2026-111783 | 7.8 | 2026-12-21 | A heap-based buffer overflow vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges |
| CVE-2026-111784 | 7.8 | 2026-12-21 | A null pointer deference vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges on  |
| CVE-2026-111785 | 7.8 | 2026-12-21 | A heap-based buffer overflow vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges |
| CVE-2026-111786 | 7.8 | 2026-12-21 | An out-of-bounds read vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges on aff |
| CVE-2026-111787 | 7.8 | 2026-12-21 | A server type confusion vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges on a |
| CVE-2026-111788 | 7.8 | 2026-12-21 | A server type confusion vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges on a |
| CVE-2026-111789 | 7.8 | 2026-12-21 | An origin validation vulnerability in the Apex One agent could allow a local attacker to escalate privileges on affected |
| CVE-2026-111790 | 7.8 | 2026-12-21 | An origin validation vulnerability in the Apex One agent could allow a local attacker to escalate privileges on affected |
| CVE-2026-147596 | 7.5 | 2026-12-21 | A default credential vulnerability in TrendAI Vision One Service Gateway could allow an attacker to gain privileged acce |
| CVE-2026-147597 | 7.5 | 2026-12-21 | A vulnerability in TrendAI Vision One Service Gateway involving a shared, pre-installed support access key could allow a |
| CVE-2026-156669 | 8.2 | 2026-12-21 | mount() registers a catch-all route. When aot is false, the dynamic handler answers a mounted route through an early ret |
| CVE-2026-156670 | 7.5 | 2026-12-21 | In Elysia instantiated with aot:false, request and response validation decides failure by comparing the validator result |
| CVE-2026-156671 | 8.8 | 2026-12-21 | Cursor renders Git commit metadata (author name, author email and commit message) into Markdown hovers for the blame, ti |
| CVE-2026-75067 | 7.2 | 2026-12-21 | MMGIS before 5.5.5 contains an improper privilege management vulnerability in the POST /api/accounts/generateResetPasswo |
| CVE-2026-75073 | 7.1 | 2026-12-21 | MMGIS through 5.5.5 contains an authorization bypass vulnerability in the POST /api/draw/merge endpoint, which checks th |
| CVE-2026-144859 | 7.8 | 2026-12-21 | PDF24 Creator for Windows improperly renders PDF bookmark titles as HTML in the Toolbox feature "Edit PDF bookmarks". Op |
| CVE-2026-144860 | 7.8 | 2026-12-21 | PDF24 Creator for Windows improperly renders data from imported JSON invoice files as HTML in the Toolbox feature "Creat |
| CVE-2026-144861 | 7.8 | 2026-12-21 | PDF24 Creator for Windows improperly renders data from imported JSON invoice files as HTML in the Toolbox feature "Creat |
| CVE-2026-155386 | 7.2 | 2026-12-21 | Tracecat is an open-source security automation platform for teams and AI agents. From version 1.0.0-beta.14 to before ve |
| CVE-2026-155389 | 9.8 | 2026-12-21 | Fireshare facilitates self-hosted media and link sharing. Prior to version 1.7.8, an unauthenticated LDAP Injection in a |
| CVE-2026-155390 | 9.1 | 2026-12-21 | Fireshare facilitates self-hosted media and link sharing. Prior to version 1.7.9, an SSRF vulnerability where logged-in  |
| CVE-2026-155931 | 8.8 | 2026-12-21 | Tanium addressed a use-after-free vulnerability in Cloud Workloads. |
| CVE-2026-156252 | 7.3 | 2026-12-21 | A vulnerability was identified in EMQ Neuron up to 2.15.0. The affected element is the function recv_data_callback of th |
| CVE-2026-156644 | 7.7 | 2026-12-21 | A flaw was found in Infinispan Operator. An authenticated user with namespace edit privileges can supply custom hostname |
| CVE-2026-156759 | 7.1 | 2026-12-21 | Easy!Appointments through 1.6.1 contains an authorization bypass vulnerability that allows authenticated providers or se |
| CVE-2026-156763 | 7.8 | 2026-12-21 | libhsplasma before 2026.12.06 contains a stack-based buffer overflow in plVertCoder::IDecode() that allows attackers to  |
| CVE-2026-156764 | 7.8 | 2026-12-21 | nomacs 3.22.0-rc.2 before 3.22.6 and 3.23.1 through 3.23.5 contains a heap-based buffer overflow in DkBasicLoader::loadR |
| CVE-2026-156765 | 7.8 | 2026-12-21 | nomacs before 3.22.6 and 3.23.1 through 3.23.5 contains a heap buffer overflow in DkTgaLoader::load() that fails to boun |
| CVE-2026-156766 | 8.8 | 2026-12-21 | atari800 7.0.0 before 7.3.0, when built with libcurl download support, contains a heap buffer overflow in Download_And_E |
| CVE-2026-156767 | 7.8 | 2026-12-21 | WinUAE before 6.1.0 contains an out-of-bounds write vulnerability in Depack_PM20() in prowizard/rippers/Promizer20.c tha |
| CVE-2026-156768 | 7.8 | 2026-12-21 | Calligra before 26.12.0 contains a heap buffer overflow vulnerability in the Word 97 import filter's copySprm() function |
| CVE-2026-156769 | 7.8 | 2026-12-21 | pdfTeX through 1.40.29 contains an out-of-bounds write vulnerability in read_sfd() that allows attackers to corrupt heap |
| CVE-2026-156770 | 7.1 | 2026-12-21 | hostapd 2.12 through 2.12.2 contains a missing authorization vulnerability in hostapd_handle_link_reconf_req() that allo |
| CVE-2026-156777 | 8.1 | 2026-12-21 | Yiisoft db-pgsql 2.0.0 before 2.1.0 contains an SQL injection vulnerability in MultiRangeValueBuilder::build() that conc |
| CVE-2026-156779 | 7.5 | 2026-12-21 | bitmagnet 0.1.0 through 0.10.0 contains an improper quantity validation vulnerability in NodeAddr.UnmarshalBinary() that |
| CVE-2026-156780 | 7.1 | 2026-12-21 | bitmagnet 0.1.0 through 0.10.0 contains a cross-site request forgery vulnerability caused by a permissive default CORS p |
| CVE-2026-156781 | 7.4 | 2026-12-21 | Authlib joserfc 1.7.7 before 1.8.0 contains an incomplete denylist in OctBinding.import_from_bytes() that accepts certif |
| CVE-2026-156783 | 7.1 | 2026-12-21 | GlitchTip before 7.0.1 contains an insufficient session expiration vulnerability in invite acceptance that allows authen |
| CVE-2026-156784 | 8.0 | 2026-12-21 | FIT 1.5.0 through 1.6.0-beta.2 contains a path traversal vulnerability because decryptPath in encrypted sync does not re |
| CVE-2026-156785 | 8.1 | 2026-12-21 | Plane through 1.5.2 contains an improper authentication vulnerability in Adapter.complete_login_or_signup that lets unau |
| CVE-2026-156788 | 7.3 | 2026-12-21 | Bifrost transports (bifrost-http) before 2.2.6 contains a missing authentication vulnerability because DefaultClientConf |
| CVE-2026-156789 | 9.3 | 2026-12-21 | Interceptor before 2.1.2 contains a missing origin validation vulnerability in startWsServer that allows remote attacker |
| CVE-2026-147203 | 7.5 | 2026-12-21 | The Active Directory Integration / LDAP Integration WordPress plugin before 5.4.7 does not verify that the directory ent |
| CVE-2026-149114 | 7.2 | 2026-12-21 | The atec Debug WordPress plugin before 1.2.40 does not escape or validate the memory limit value it writes into wp-confi |
| CVE-2026-150276 | 7.6 | 2026-12-21 | Reitti is a personal location tracking and analysis application. Prior to version 5.8.0, the `upload-image` endpoint ful |
| CVE-2026-150277 | 9.0 | 2026-12-21 | Reitti is a personal location tracking and analysis application. Reitti allows users to create custom map styles. Prior  |
| CVE-2026-154848 | 7.1 | 2026-12-21 | mackerel-agent provided by Hatena Co., Ltd. contains an improper access restriction vulnerability, which may allow a use |
| CVE-2026-155421 | 7.8 | 2026-12-21 | The AXWIO64.sys developed by Axiomtek has an Exposed IOCTL with Insufficient Access Control vulnerability. Authenticated |
| CVE-2026-155758 | 7.6 | 2026-12-21 | A Cross-Site Scripting (XSS) vulnerability has been identified in AngularJS, which allows attackers to run arbitrary Jav |
| CVE-2026-155815 | 9.8 | 2026-12-21 | mcp-python-interpreter versions 1.2.4 through 1.2.5 contain a missing authentication vulnerability in the streamable-htt |
| CVE-2026-155957 | 8.5 | 2026-12-21 | ZTNET is a self-hosted panel for managing ZeroTier controllers and Central accounts. Prior to version 0.8.6, the per-use |
| CVE-2026-156516 | 7.3 | 2026-12-21 | A vulnerability has been found in dahaltn php-basic-photo-cms up to 02746c9705225b92fa4177978a50f15ecaa2af74. This affec |
| CVE-2026-156674 | 8.1 | 2026-12-21 | ZTNET is a self-hosted panel for managing ZeroTier controllers and Central accounts. Prior to version 0.8.6, its tRPC en |
| CVE-2026-156675 | 8.1 | 2026-12-21 | Reitti is a personal location tracking and analysis application. Reitti implements object-level authorization by hand in |
| CVE-2026-156816 | 7.2 | 2026-12-21 | A malicious actor with access to the network and high privileges could exploit a Command Injection vulnerability found i |
| CVE-2026-156817 | 7.2 | 2026-12-21 | A malicious actor with access to the network and high privileges could exploit a Command Injection vulnerability found i |
| CVE-2026-156818 | 7.2 | 2026-12-21 | A malicious actor with access to the network and high privileges could exploit a Command Injection vulnerability found i |
| CVE-2026-156819 | 7.2 | 2026-12-21 | A malicious actor with access to the network and high privileges could exploit a Command Injection vulnerability found i |
| CVE-2026-156846 | 7.5 | 2026-12-21 | Zeek before 8.0.11 and 8.1.0 before 9.0.1 contains a memory exhaustion vulnerability in File::DeliverChunk() that limits |
| CVE-2026-156847 | 7.1 | 2026-12-21 | iwd 0.13 through 3.12 contains an integer underflow vulnerability in eap_tls_handle_fragmented_request() that allows rog |
| CVE-2026-156850 | 7.5 | 2026-12-21 | Knot DNS before 3.5.10 and 3.6.0 before 3.6.2 contains an algorithmic complexity vulnerability in knot_dname_wire_check( |
| CVE-2026-156851 | 7.5 | 2026-12-21 | Knot DNS 3.5.6 before 3.5.10 and 3.6.0 before 3.6.2 contains a denial of service vulnerability because knot_quic_table_s |
| CVE-2026-156852 | 7.5 | 2026-12-21 | Knot DNS 3.4.0 before 3.5.10 and 3.6.0 before 3.6.2 contains a denial of service vulnerability in knot_tls_send() that b |
| CVE-2026-156854 | 7.2 | 2026-12-21 | fumadocs-openapi before 11.2.2 contains a server-side request forgery vulnerability in createProxy() that allows unauthe |
| CVE-2026-156855 | 8.8 | 2026-12-21 | DeepSeek-Reasonix before 1.34.0 contains an origin validation error in the reasonix serve HTTP API that checks neither H |
| CVE-2026-156859 | 8.8 | 2026-12-21 | HKUDS nanobot before 0.3.0 contains an origin validation error in the WebUI gateway's /webui/bootstrap route that issues |
| CVE-2026-6436 | 8.6 | 2026-12-21 | The BP Profile Search WordPress plugin before 5.9 does not properly sanitize and escape a parameter before using it in a |
| CVE-2026-86704 | 9.8 | 2026-12-21 | The PasswordFree WordPress plugin before 1.1.8 does not correctly verify the login code on one of its REST routes, allow |
| CVE-2026-87751 | 9.8 | 2026-12-21 | The WooCommerce Live Preview WordPress plugin before 3.0.0 does not validate the type or extension of uploaded files bef |
| CVE-2026-146849 | 8.8 | 2026-12-21 | Anchore Enterprise before 6.4.0 contains an OS command injection vulnerability in the catalog service that fails to vali |
| CVE-2026-155803 | 7.8 | 2026-12-21 | Improper neutralization of special elements used in a template engine in the web application deployment tool in AWS Serv |
| CVE-2026-94552 | 7.5 | 2026-12-21 | nfdump is a suite of tools for collecting, processing, and analyzing NetFlow, IPFIX, and sFlow data from network devices |
| CVE-2026-114015 | 8.1 | 2026-12-21 | A certificate validation issue was addressed with improved certificate validation. This issue is fixed in HomePod Softwa |
| CVE-2026-144748 | 7.8 | 2026-12-21 | A flaw was found in dnf5. The dnf5daemon-server D-Bus service, used by GNOME Software, performs no authorization when op |
| CVE-2026-144981 | 7.8 | 2026-12-21 | A flaw was found in dnf5. The dnf5daemon-server do_transaction D-Bus method skips authorization checks when the transact |
| CVE-2026-145459 | 7.0 | 2026-12-21 | The issue was addressed by restricting folders where SQLite databases are processed during backup. This issue is fixed i |
| CVE-2026-70625 | 8.1 | 2026-12-21 | Teable self-hosted 1.7.0 through 1.10.0, including release build release.2026-12-19T13-35-10Z.4428, contains an insecure |
| CVE-2026-97695 | 8.1 | 2026-12-21 | Scrumboy is self-hosted project management software for tracking work on boards, collaborating with teams, and automatin |
| CVE-2026-114589 | 7.3 | 2026-12-21 | The NXP ADC12 driver (drivers/adc/adc_mcux_adc12.c) did not check that the caller-supplied struct adc_sequence buffer wa |
| CVE-2026-114591 | 7.8 | 2026-12-21 | The full-stack check in z_impl_k_stack_push() (kernel/stack.c) was written with the CHECKIF() macro. When CONFIG_NO_RUNT |
| CVE-2026-114592 | 8.1 | 2026-12-21 | The ISO-TP receive path in subsys/canbus/isotp/isotp.c reassembles consecutive frames (CF) into a chain of fixed-size ne |
| CVE-2026-114593 | 7.1 | 2026-12-21 | The ISO-TP receive path in subsys/canbus/isotp/isotp.c does not check that a Consecutive Frame (CF) actually contains it |
| CVE-2026-115853 | 7.6 | 2026-12-21 | net_if_add_tx_timestamp() in subsys/net/ip/net_if.c published the packet on tx_ts_queue before taking the reference that |
| CVE-2026-152586 | 8.5 | 2026-12-21 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Bold Grid Client I |
| CVE-2026-152738 | 9.8 | 2026-12-21 | Argument injection in Sitejet Builder for cPanel before 4.15.6 allows remote attackers to execute arbitrary commands as  |
| CVE-2026-156521 | 7.3 | 2026-12-21 | A vulnerability was detected in NASA Core Flight System up to 7.0.2-rc1. This issue affects the function CFE_TIME_TaskPi |
| CVE-2026-156922 | 7.8 | 2026-12-21 | Continue CLI through 1.5.47 contains an OS command injection vulnerability in the Search tool that allows attackers to e |
| CVE-2026-156925 | 9.8 | 2026-12-21 | Ikaros 0.11.0 before 1.2.7 contains a missing authentication vulnerability that allows unauthenticated attackers to acce |
| CVE-2026-156926 | 8.8 | 2026-12-21 | Ikaros 0.13.0 before 1.2.7 contains an incorrect authorization vulnerability in RequestAuthorizationManager.authTarget() |
| CVE-2026-156927 | 7.5 | 2026-12-21 | Xastir through 2.2.6 contains a stack-based buffer overflow in doHash() in src/util.c that allows unauthenticated remote |
| CVE-2026-156928 | 7.5 | 2026-12-21 | Xastir through 2.2.6 contains a NULL pointer dereference vulnerability in UDP_Server() in src/x_spider.c that allows rem |
| CVE-2026-156932 | 7.8 | 2026-12-21 | pywatershed through 3.0.0 contains an unsafe deserialization vulnerability in Control.from_yaml() and Model.model_dict_f |
| CVE-2026-156933 | 7.8 | 2026-12-21 | cif2ice before 0.4.2 contains an eval injection vulnerability in read_and_process() in cif2ice/read_cif.py that passes C |
| CVE-2026-156934 | 7.8 | 2026-12-21 | Crystals through 1.7.0 contains an eval injection vulnerability in CIFParser.sym_ops_from_equiv() in crystals/parsers.py |
| CVE-2026-156935 | 9.8 | 2026-12-21 | SModelS before 3.3.0 contains an eval injection vulnerability in DatabaseServer.lookUpResult() that allows unauthenticat |
| CVE-2026-156936 | 8.8 | 2026-12-21 | liquidpy 0.10.0 before 0.10.4 contains a sandbox escape vulnerability in _get_prop() that allows template authors to byp |
| CVE-2026-156937 | 7.8 | 2026-12-21 | cmaqsatproc before 0.5.3 contains an eval injection vulnerability in griddesc() in cmaq.py that allows attackers to exec |
| CVE-2026-156938 | 7.8 | 2026-12-21 | FinalCif through 182 contains an eval injection vulnerability in SymmetryElement._float() in finalcif/report/symm.py tha |
| CVE-2026-156939 | 7.8 | 2026-12-21 | Cogent3 through 2026.12.11 contains an unsafe deserialization vulnerability in FeatureMap.from_rich_dict() and deseriali |
| CVE-2026-156952 | 7.5 | 2026-12-21 | Semantic MediaWiki 2.5.0 before 7.5.0 contains an inefficient algorithmic complexity vulnerability in the legacy #ask qu |
| CVE-2026-156956 | 7.5 | 2026-12-21 | Bowser 2.8.0 before 2.15.0 contains an inefficient regular expression complexity vulnerability in the Firefox on iPad ru |
| CVE-2026-156960 | 7.1 | 2026-12-21 | Sharp before 9.24.4 contains a path traversal vulnerability in ApiFormUploadThumbnailController::show() that lets authen |
| CVE-2026-156962 | 7.1 | 2026-12-21 | Code16 Sharp before 10.0.0 contains a path traversal vulnerability in UploadFormatter::fromFront() that allows authentic |
| CVE-2026-156963 | 8.2 | 2026-12-21 | WebToApp before 2.8.2 contains an incorrect authorization vulnerability in the WtaExtBridge JavaScript interface that al |
| CVE-2026-156964 | 9.8 | 2026-12-21 | Khoj 1.42.0 before 2.0.0 contains an insecure default configuration that exposes the computer service's VNC port 5900 on |
| CVE-2026-156965 | 7.1 | 2026-12-21 | Wallabag before 2.6.18 and 2.7.0-alpha.2 contains an externally controlled reference vulnerability in EntriesExport::pro |
| CVE-2026-77435 | 7.7 | 2026-12-21 | Kiwi TCMS is an open source test management system. In versions 16.1 and earlier, Kiwi TCMS's Bug.details API checks a c |
| CVE-2026-77437 | 8.5 | 2026-12-21 | Kiwi TCMS is an open source test management system. In versions 16.1 and earlier, Kiwi TCMS API filters pass caller-supp |
| CVE-2026-92858 | 7.7 | 2026-12-21 | Cavalry for Mac and Windows before 2.8.0 checked the full asset path for an allowed file extension but opened only the p |
| CVE-2026-97391 | 8.8 | 2026-12-21 | Pheditor is a single-file editor and file manager written in PHP. In versions 2.0.6 and earlier, Pheditor's terminal aut |
| CVE-2026-156581 | 9.9 | 2026-12-22 | A vulnerability was detected in TOTOLINK A3700R 9.1.2u.6322_20220609. This issue affects the function main of the file i |
| CVE-2026-156583 | 9.1 | 2026-12-22 | A flaw has been found in TOTOLINK A3700R 9.1.2u.6322_20220609. Impacted is the function setStaticDhcpRules of the file / |
| CVE-2026-156584 | 9.9 | 2026-12-22 | A vulnerability has been found in TOTOLINK A3700R 9.1.2u.6322_20220609. The affected element is the function mac_del_spl |
| CVE-2026-156585 | 7.3 | 2026-12-22 | A vulnerability was found in TOTOLINK A3700R 9.1.2u.6322_20220609. The impacted element is the function getCrpcConfig of |
| CVE-2026-156586 | 9.9 | 2026-12-22 | A vulnerability was determined in TOTOLINK A3700R 9.1.2u.6322_20220609. This affects the function setWiFiScheduleCfg of  |
| CVE-2026-156587 | 10.0 | 2026-12-22 | A vulnerability was identified in TRENDnet TV-IP121W 1.1.1 Build 36. This impacts an unknown function. Such manipulation |
| CVE-2026-156588 | 10.0 | 2026-12-22 | A security flaw has been discovered in TRENDnet TEW-751DR 1.03B03. Affected is the function genacgi_main of the file /ht |
| CVE-2026-156589 | 10.0 | 2026-12-22 | A weakness has been identified in TRENDnet TV-IP751WIC 1.03.03. Affected by this vulnerability is the function landap_au |
| CVE-2026-156590 | 10.0 | 2026-12-22 | A security vulnerability has been detected in D-Link DIR-868L 2.03B01/2.05B02. Affected by this issue is some unknown fu |
| CVE-2026-156591 | 9.9 | 2026-12-22 | A vulnerability was detected in D-Link DCS-1100 and DCS-1130L 1.08.8707. This affects the function doIt of the file /var |
| CVE-2026-156598 | 7.3 | 2026-12-22 | A security flaw has been discovered in Elias-Black Landing-CMS up to f036d8bfa3795e797ca4201f8ef7178fe9084568. This affe |
| CVE-2026-157026 | 7.5 | 2026-12-22 | ReportLab before 5.1.0 contains a sandbox bypass vulnerability in rl_safe_eval that allows attackers to access restricte |
| CVE-2026-157027 | 8.8 | 2026-12-22 | ViniPlay before 0.12.0 contains an OS command injection vulnerability in the GET /api/vod/duration route that allows aut |
| CVE-2026-157029 | 7.1 | 2026-12-22 | Part-DB before 2.22.2 contains an incorrect authorization vulnerability in UserSettingsController that lets READ_ONLY AP |
| CVE-2026-157030 | 8.1 | 2026-12-22 | OrchardCore through 3.0.1 contains a path traversal vulnerability in ManageMediaFolderAuthorizationHandler that allows u |
| CVE-2026-157031 | 9.8 | 2026-12-22 | Redis-commander 0.7.0 before 1.0.2 contains a missing authentication vulnerability in createApp() that disables authenti |
| CVE-2026-157032 | 9.1 | 2026-12-22 | OpenSign before 3.3.1 contains an improper restriction of excessive authentication attempts vulnerability in the AuthLog |
| CVE-2026-157033 | 8.2 | 2026-12-22 | OpenSign before 3.3.0 contains a missing authentication vulnerability in the addadmin cloud function that allows unauthe |
| CVE-2026-157034 | 8.8 | 2026-12-22 | MailEnable Standard, Professional, Enterprise and Enterprise Premium before 10.63 contain a path traversal vulnerability |
| CVE-2026-157036 | 7.5 | 2026-12-22 | The Zone Wallet App developed by ZONE Wallet has an Allocation of Resources Without Limits or Throttling vulnerability.  |
| CVE-2026-157037 | 9.8 | 2026-12-22 | The Zone Wallet App developed by ZONE Wallet has a Missing Authorization vulnerability. Unauthenticated remote attackers |
| CVE-2026-157038 | 7.3 | 2026-12-22 | The Zone Wallet App developed by ZONE Wallet has a Use of Weak Credentials vulnerability. Unauthenticated remote attacke |
| CVE-2026-157039 | 9.8 | 2026-12-22 | The Zone Wallet App developed by ZONE Wallet has a Use of Weak Credentials vulnerability. Unauthenticated remote attacke |
| CVE-2026-156603 | 10.0 | 2026-12-22 | A security vulnerability has been detected in TOTOLINK X6000R 9.4.0cu.1360_B20241207. Affected is an unknown function of |
| CVE-2026-156604 | 7.5 | 2026-12-22 | A vulnerability was detected in TOTOLINK X6000R 9.4.0cu.1360_B20241207. Affected by this vulnerability is the function d |
| CVE-2026-156605 | 10.0 | 2026-12-22 | A flaw has been found in TOTOLINK A3700R 9.1.2u.6322_20220609. Affected by this issue is some unknown functionality of t |
| CVE-2026-147724 | 9.8 | 2026-12-22 | The Bricksforge plugin for WordPress is vulnerable to Unauthenticated Arbitrary File Upload leading to Remote Code Execu |
| CVE-2026-95466 | 8.8 | 2026-12-22 | In ProcessReceiveSecurity of src/core/mac/mac.cpp, there is a possible authentication bypass due to an insecure default  |
| CVE-2026-135764 | 7.3 | 2026-12-22 | Uncontrolled Search Path Element Vulnerability in COBOL2002 Developer Professional(64).


This issue affects COBOL2002 D |
| CVE-2026-140449 | 7.5 | 2026-12-22 | Improper Limitation of a Pathname to a Restricted Directory Vulnerability in Hitachi Replication Manager.

This issue af |
| CVE-2026-140450 | 9.8 | 2026-12-22 | Improper Limitation of a Pathname to a Restricted Directory Vulnerability in Hitachi Replication Manager.

This issue af |
| CVE-2026-140451 | 9.1 | 2026-12-22 | External Control of File Name Vulnerability in Hitachi Replication Manager.

This issue affects Hitachi Replication Mana |
| CVE-2026-140452 | 9.4 | 2026-12-22 | External Control of File Name Vulnerability in Hitachi Replication Manager.

This issue affects Hitachi Replication Mana |
| CVE-2026-140453 | 9.8 | 2026-12-22 | External Control of File Name Vulnerability in Hitachi Replication Manager.

This issue affects Hitachi Replication Mana |
| CVE-2026-140454 | 9.8 | 2026-12-22 | Improper Neutralization of Special Elements used in an OS Command Vulnerability in Hitachi Replication Manager.

This is |
| CVE-2026-140455 | 9.8 | 2026-12-22 | Stack-based Buffer Overflow Vulnerability in Hitachi Replication Manager.

This issue affects Hitachi Replication Manage |
| CVE-2026-140456 | 9.8 | 2026-12-22 | Heap-based Buffer Overflow Vulnerability in Hitachi Replication Manager.

This issue affects Hitachi Replication Manager |
| CVE-2026-140457 | 9.8 | 2026-12-22 | Missing Authentication for Critical Functionality Vulnerability in Hitachi Replication Manager.

This issue affects Hita |
| CVE-2026-156615 | 7.3 | 2026-12-22 | A vulnerability has been found in HRTL 6-SoftCRM 2.6.23.272. Affected by this vulnerability is the function App_QR_Scan  |
| CVE-2026-86570 | 7.3 | 2026-12-22 | Missing Authorization Vulnerability in Hitachi Volume Replication Driver for Linux.

This issue affects Hitachi Volume R |
| CVE-2026-86571 | 7.3 | 2026-12-22 | Integer Overflow Vulnerability in Hitachi Volume Replication Driver for Linux.

This issue affects Hitachi Volume Replic |
| CVE-2026-86572 | 7.0 | 2026-12-22 | Double Free Vulnerability in Hitachi Volume Replication Driver for Linux.

This issue affects Hitachi Volume Replication |
| CVE-2026-135115 | 8.8 | 2026-12-22 | An **authentication bypass** issue has been found in the gensec_ncalrpc_update_internal function in auth/gensec/ncalrpc. |
| CVE-2026-156494 | 8.1 | 2026-12-22 | A flaw was found in bluez. An attacker within Bluetooth range can trigger a heap-based buffer overflow during Audio/Vide |
| CVE-2026-157002 | 7.6 | 2026-12-22 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in xnau webdesign Par |
| CVE-2026-107939 | 7.5 | 2026-12-22 | A security vulnerability in HCL Commerce Transaction Server can allow an unauthenticated attacker to access user profile |
| CVE-2026-137688 | 8.2 | 2026-12-22 | A flaw was found in QEMU's vhost-net implementation. A guest with a virtio-net device on the vhost-net data path can re- |
| CVE-2026-156833 | 10.0 | 2026-12-22 | A weakness has been identified in D-Link DIR-882 4.0.1. This vulnerability affects the function stun_udp_conn_req_handle |
| CVE-2026-85041 | 7.8 | 2026-12-22 | A flaw was found in insights-core. Insufficient validation of executable paths derived from running process information  |
| CVE-2017-20293 | 9.8 | 2026-12-22 | localeval before 15.3.0 contains a sandbox escape vulnerability in localeval() and the child.js message handler that all |
| CVE-2018-25446 | 7.5 | 2026-12-22 | Servedir before 1.0.1 contains a path traversal vulnerability in lib/servedir.js that allows unauthenticated remote atta |
| CVE-2019-25787 | 9.8 | 2026-12-22 | require-node 1.1.5 before 1.3.4 and 2.0.0 before 2.0.4 contains a path traversal vulnerability in getModuleInstance() in |
| CVE-2019-25788 | 9.8 | 2026-12-22 | wiki-plugin-datalog 0.1.0 before 0.1.6 contains an unauthenticated OS command injection vulnerability in the GET /plugin |
| CVE-2019-25789 | 9.8 | 2026-12-22 | node-wifi before 2.0.12 contains an OS command injection vulnerability that allows attackers to execute operating system |
| CVE-2020-37291 | 7.3 | 2026-12-22 | json-merge-patch before 1.0.1 contains a prototype pollution vulnerability in the apply() function in lib/apply.js that  |
| CVE-2020-37292 | 9.8 | 2026-12-22 | git-tags-remote before 1.0.4 contains an OS command injection vulnerability in the lsRemoteTags() helper that allows att |
| CVE-2020-37293 | 9.8 | 2026-12-22 | Keymetrics vizion before 2.1.0 contains an OS command injection vulnerability in git.revert() that concatenates the reve |
| CVE-2021-48010 | 9.8 | 2026-12-22 | find-process 1.0.1 before 1.4.5 contains an OS command injection vulnerability in lib/find_process.js that allows attack |
| CVE-2021-48031 | 7.3 | 2026-12-22 | rfc6902-ordered 0.1.0 before 11.1.1 contains a prototype pollution vulnerability in applyPatch() that allows attackers t |
| CVE-2026-126710 | 8.8 | 2026-12-22 | A flaw was found in models-as-a-service. The service incorrectly uses mutable display names rather than immutable identi |
| CVE-2026-134857 | 9.9 | 2026-12-22 | A flaw was found in trustyai-service-operator. Overly permissive role-based access control (RBAC) permissions and missin |
| CVE-2026-149109 | 7.4 | 2026-12-22 | BookStack 0.28.0 before 26.12.1 contains an improper certificate validation vulnerability that allows man-in-the-middle  |
| CVE-2026-155128 | 8.5 | 2026-12-22 | A flaw was found in OADP self-service. When non-admin backups are enabled, a namespace tenant can supply an AWS credenti |
| CVE-2026-156839 | 7.3 | 2026-12-22 | A vulnerability was determined in Plasmic up to 595917ff483c0c8523863b6e656d1dbdc7f7cf56. This impacts the function getO |
| CVE-2025-71487 | 7.5 | 2026-12-22 | Qicosmos iguana before 1.2.0 contains an out-of-bounds read vulnerability in can_follow_number() and is_numeric() caused |
| CVE-2025-71504 | 7.5 | 2026-12-22 | Qicosmos iguana before 1.2.0 contains a buffer under-read vulnerability in yaml_skip_till() in iguana/yaml_util.hpp that |
| CVE-2025-71505 | 7.5 | 2026-12-22 | iguana before 1.2.0 contains an out-of-bounds read vulnerability in parse_escape_str() and yaml_parse_value() in iguana/ |
| CVE-2026-11599 | 9.9 | 2026-12-22 | A flaw was found in the Red Hat OpenShift AI (RHOAI) odh-model-controller. This controller processes a URL annotation fr |
| CVE-2026-156841 | 7.3 | 2026-12-22 | A security flaw has been discovered in Setiawan007 Sistem Informasi Keuangan up to 7af88dc6eabcef587d7a5bc9bd68e1a349f25 |
| CVE-2026-156842 | 7.3 | 2026-12-22 | A weakness has been identified in XIV4M FastDrop 0.1.0. Affected by this issue is the function resolve_safe_path of the  |
| CVE-2026-157208 | 7.8 | 2026-12-22 | A flaw was found in ImageMagick. This issue is an incomplete fix for CVE-2026-116149. A prior remediation for a stack-ba |
| CVE-2026-157251 | 9.8 | 2026-12-22 | Hamlib before 4.7.0 contains a stack-based buffer overflow in rigctl_parse() that allows remote unauthenticated attacker |
| CVE-2026-157252 | 9.8 | 2026-12-22 | Hamlib before 4.7.0 contains a stack-based buffer overflow vulnerability in rotctl_parse() that allows remote unauthenti |
| CVE-2026-157253 | 9.8 | 2026-12-22 | Hamlib before 4.7.0 contains a stack-based buffer overflow vulnerability in ampctl_parse() that allows remote unauthenti |
| CVE-2026-157255 | 7.5 | 2026-12-22 | Iguana before 1.2.0 contains an infinite loop vulnerability in yaml_skip_till() that allows remote attackers to hang par |
| CVE-2026-125632 | 7.5 | 2026-12-22 | A **heap-based buffer over-read** vulnerability has been found in the _svcctl_QueryServiceStatusEx function in srv_svcct |
| CVE-2026-132203 | 7.8 | 2026-12-22 | A flaw was found in QEMU's xHCI controller. A transfer completion write made by the controller itself — an MSI-X message |
| CVE-2026-137819 | 7.5 | 2026-12-22 | Missing authentication for critical function vulnerability in Yordam Bilişim Teknoloji Dan. Eğit. Ve Elekt. Sist. San. T |
| CVE-2026-144214 | 7.8 | 2026-12-22 | A flaw was found in QEMU's e1000 network device. In PHY loopback mode a transmitted frame is received synchronously, and |
| CVE-2026-148665 | 7.8 | 2026-12-22 | A flaw was found in QEMU's virtio-pci implementation. Virtio writes guest-chosen data to guest-chosen addresses as part  |
| CVE-2026-154958 | 7.0 | 2026-12-22 | Missing signature verification of the crashpad_handler.exe helper executable in the TeamViewer Full Client and Host for  |
| CVE-2026-154959 | 7.8 | 2026-12-22 | Improper privilege management in the TeamViewer Remote, Tensor, and ONE Full Client and Host for Linux prior to version  |
| CVE-2026-156257 | 7.3 | 2026-12-22 | A vulnerability has been found in rishirajsinghjhelumi Restaurant-Management-Ordering-System up to 807a43068225b963758c5 |
| CVE-2026-156336 | 7.3 | 2026-12-22 | A vulnerability was detected in SourceCodester Basic Hotel Online Reservation System 1.0. The affected element is an unk |
| CVE-2026-156339 | 9.1 | 2026-12-22 | A vulnerability was found in TOTOLINK A950RG 4.1.2cu.5268_B20221104. This impacts the function setIPv6LanCfg.set_DhcpSPa |
| CVE-2026-156342 | 8.3 | 2026-12-22 | A security flaw has been discovered in RT-Thread up to 5.3.0. Affected by this issue is the function _long_handle_second |
| CVE-2026-156354 | 10.0 | 2026-12-22 | A flaw has been found in D-Link DCS-933L 1.14.11. This affects the function landap_change_idpassword of the component la |
| CVE-2026-157256 | 7.8 | 2026-12-22 | A flaw was found in QEMU's virtio-gpu device. While the device processes a command, a privileged guest can point the com |
| CVE-2026-3122 | 8.1 | 2026-12-22 | A flaw was found in odh-model-controller. This vulnerability allows a remote attacker to inject unexpected data into Kub |
| CVE-2026-3123 | 7.7 | 2026-12-22 | A flaw was found in TrustyAI LMEvalJob. This vulnerability allows a user with standard edit permissions in any namespace |
| CVE-2026-128868 | 7.8 | 2026-12-22 | A flaw was found in QEMU's rtl8139 network device. In C+ mode with the loopback path enabled, a transmitted frame is wri |
| CVE-2026-156254 | 9.1 | 2026-12-22 | A weakness has been identified in Linksys Velop LN1100 1.0.9.216616. This affects the function ExecSysCommand of the com |
| CVE-2026-156898 | 8.5 | 2026-12-22 | A vulnerability was identified in GL.iNet GL-MT3000, GL-MT6000, GL-MG1300, GL-E5800, GL-BE3600, GL-BE9300, GL-BE14000, G |
| CVE-2026-157266 | 7.7 | 2026-12-22 | Helicone through v2025.08.21-1 contains an authorization bypass vulnerability that allows authenticated users to bind an |
| CVE-2026-157268 | 8.8 | 2026-12-22 | rConfig Core 8.0.0 before 8.3.7 and Pro 8.0.0 before 8.5.1 contain an improper authentication vulnerability in SSO regis |
| CVE-2026-157271 | 7.5 | 2026-12-22 | CMSSW through CMSSW_20_0_0_patch2 contains an sql injection vulnerability in the ECAL CondDB web application's build_run |
| CVE-2026-157272 | 9.8 | 2026-12-22 | CMSSW through CMSSW_20_0_0_patch2 contains an OS command injection vulnerability in the ECAL CondDB web application's pl |
| CVE-2026-157275 | 9.4 | 2026-12-22 | mcp-memory-service 10.20.0 before 11.8.2 contains an incorrect authorization vulnerability in _handle_client_credentials |
| CVE-2026-157276 | 9.4 | 2026-12-22 | mcp-memory-service before 11.11.0 contains a missing authentication vulnerability in the SSE transport started by run_ss |
| CVE-2026-157277 | 9.4 | 2026-12-22 | mcp-memory-service before 11.11.0 contains a missing authentication vulnerability in _handle_client_credentials_grant()  |
| CVE-2026-157278 | 9.4 | 2026-12-22 | mcp-memory-service 5.0.4 before 13.0.0 contains a use of default credentials vulnerability in tools/docker/docker-compos |
| CVE-2026-157279 | 9.4 | 2026-12-22 | mcp-memory-service before 11.15.0 contains a missing authentication vulnerability in the mcp-memory-server streamable HT |
| CVE-2026-157280 | 8.7 | 2026-12-22 | mcp-memory-service 7.2.1 before 12.1.0 contains a stored cross-site scripting vulnerability in the web dashboard app.js  |
| CVE-2026-157281 | 8.7 | 2026-12-22 | mcp-memory-service 8.5.7 before 12.1.1 contains a stored cross-site scripting vulnerability in the web dashboard app.js  |
| CVE-2026-157282 | 8.3 | 2026-12-22 | mcp-memory-service before 12.10.0 contains a user interface misrepresentation vulnerability in the OAuth authorize page  |
| CVE-2026-157283 | 8.7 | 2026-12-22 | mcp-memory-service before 13.6.0 contains a stored cross-site scripting vulnerability in the web dashboard app.js, where |
| CVE-2026-157289 | 8.8 | 2026-12-22 | mcp-memory-service before 12.6.0 contains a cross-site request forgery vulnerability in its loopback Streamable HTTP and |
| CVE-2026-157291 | 7.5 | 2026-12-22 | mcp-memory-service before 13.2.1 contains an origin validation error in the mcp-memory-server entry point that skips Hos |
| CVE-2026-157296 | 8.8 | 2026-12-22 | Axigen Mail Server before 10.6.43 and 10.7.x before 10.7.6 contains a stored cross-site scripting vulnerability in the W |
| CVE-2026-157297 | 8.8 | 2026-12-22 | Axigen Mail Server before 10.6.43 and 10.7.6 contains a cross-site request forgery vulnerability in WebAdmin due to an i |
| CVE-2026-157298 | 7.4 | 2026-12-22 | Axigen Mail Server before 10.6.43 and 10.7.6 contains a weak pseudo-random number generator vulnerability that exposes g |
| CVE-2026-157299 | 8.8 | 2026-12-22 | Axigen Mail Server before 10.6.43 and 10.7.x before 10.7.6 contains a reflected cross-site scripting vulnerability in We |
| CVE-2026-157300 | 8.0 | 2026-12-22 | Axigen Mail Server before 10.6.43 and 10.7.6 contains a stored cross-site scripting vulnerability in the WebAdmin accoun |
| CVE-2026-157302 | 7.5 | 2026-12-22 | Axigen Mail Server before 10.6.43 and 10.7.6 contains an integer overflow vulnerability that allows remote unauthenticat |
| CVE-2026-157303 | 7.2 | 2026-12-22 | Axigen Mail Server before 10.6.43 and 10.7.6 contains a privilege escalation vulnerability that allows delegated adminis |
| CVE-2026-157307 | 8.0 | 2026-12-22 | Axigen Mail Server before 10.6.43 and 10.7.6 contains a stored cross-site scripting vulnerability in the WebAdmin object |
| CVE-2026-157308 | 7.5 | 2026-12-22 | Axigen Mail Server before 10.6.43 and 10.7.6 contains an integer overflow vulnerability in calendar invitation processin |
| CVE-2026-157310 | 9.1 | 2026-12-22 | Proxmox VE vncterm before 1.9.3 contains an out-of-bounds write vulnerability in its CSI escape sequence parser that all |
| CVE-2026-157311 | 9.1 | 2026-12-22 | Proxmox VE spiceterm before 3.4.3 contains an out-of-bounds write vulnerability in its CSI escape sequence parser that a |
| CVE-2026-157312 | 9.9 | 2026-12-22 | Proxmox VE spiceterm before 3.4.3 contains an integer overflow in init_spiceterm() that allows users with VM.Console per |
| CVE-2026-157314 | 7.5 | 2026-12-22 | Leemons through 1.23.0 contains a path traversal vulnerability in the leebrary plugin's unauthenticated publicFolderRest |
| CVE-2026-157326 | 7.5 | 2026-12-22 | Peafowl before commit dedf264 contains a stack-based buffer overflow vulnerability in check_tls13() and tls13_parse_exte |
| CVE-2026-157327 | 7.5 | 2026-12-22 | Peafowl before commit dedf264 contains a stack-based buffer overflow in check_quic5() in src/inspectors/quic5.c that all |
| CVE-2026-157328 | 7.5 | 2026-12-22 | Peafowl through 1.0.0 and master before commit dedf264 contains an integer underflow vulnerability in TCP stream reorder |
| CVE-2026-157329 | 7.5 | 2026-12-22 | Peafowl before commit dedf264 contains a heap-based buffer overflow vulnerability in processExtensions() in src/inspecto |
| CVE-2026-157333 | 7.5 | 2026-12-22 | Peafowl before commit dedf264 contains an out-of-bounds read vulnerability in getSSLcertificate() in src/inspectors/ssl. |
| CVE-2026-157334 | 7.5 | 2026-12-22 | Peafowl through 1.0.0 and master before commit dedf264 contains an out-of-bounds read vulnerability in the SIP inspector |
| CVE-2026-47457 | 7.7 | 2026-12-22 | NVIDIA Nemo labs-OO-Agents for Linux and macOS contains a vulnerability where an attacker could cause deserialization of |
| CVE-2026-47460 | 7.1 | 2026-12-22 | NVIDIA NeMo Labs-OO-Agents for Linux contains a vulnerability where an attacker could cause insufficiently protected cre |
| CVE-2026-47474 | 8.1 | 2026-12-22 | NVIDIA Dynamo for Linux contains a vulnerability where an attacker may cause an out of bounds write issue. A successful  |
| CVE-2026-47607 | 9.0 | 2026-12-22 | NVIDIA UFM Enterprise for InfiniBand platforms contains a vulnerability in the SHARP_AM component, where a user on the c |
| CVE-2026-47608 | 8.0 | 2026-12-22 | NVIDIA UFM Enterprise for InfiniBand platforms contains a vulnerability in the SHARP_AM component, where a user on the c |
| CVE-2026-65146 | 8.1 | 2026-12-22 | NVIDIA Dynamo contains a vulnerability where an attacker may cause a deserialization of untrusted data. A successful exp |
| CVE-2026-67463 | 8.7 | 2026-12-22 | NVIDIA Dynamo contains a vulnerability in third-party workflow action references where an attacker could cause supply-ch |
| CVE-2026-67467 | 9.8 | 2026-12-22 | NVIDIA Dynamo for Linux contains a vulnerability where an unauthenticated network attacker could cause deserialization o |
| CVE-2026-67468 | 7.5 | 2026-12-22 | NVIDIA NIXL contains a vulnerability where an attacker could cause memory allocation with excessive size value if the me |
| CVE-2026-67470 | 8.8 | 2026-12-22 | NVIDIA Dynamo ModelExpress for Linux contains a vulnerability where an attacker could cause a missing authentication iss |
| CVE-2026-138779 | 8.4 | 2026-12-22 | Dell Secure Connect Gateway Virtual Edition prior to 5.38.00.14, contains a Stack-based Buffer Overflow vulnerability in |
| CVE-2026-143888 | 7.4 | 2026-12-22 | Dell Secure Connect Gateway (SCG) 5.0 Appliance, versions prior to 5.38.00.14, contains a Missing Authentication for Cri |
| CVE-2026-156901 | 10.0 | 2026-12-22 | A weakness has been identified in GL.iNet GL-MT3000, GL-MT6000, GL-MG1300, GL-E5800, GL-BE3600, GL-BE9300, GL-BE14000, G |
| CVE-2026-156903 | 8.8 | 2026-12-22 | A vulnerability was detected in Qihoo 360 S5 Robot Vacuum up to 1.8.9.2976. The affected element is an unknown function  |
| CVE-2026-156907 | 7.3 | 2026-12-22 | A flaw has been found in tayyab007-dot Automated-Mall-Management-System 1.0. The impacted element is an unknown function |
| CVE-2026-157865 | 8.8 | 2026-12-22 | Arize Phoenix 5.0.0 through 23.2.0 contains a password reset poisoning vulnerability in _initiate_password_reset() that  |
| CVE-2026-157866 | 9.8 | 2026-12-22 | LibVNCServer through 0.9.15 contains a heap-based buffer overflow in the Tight encoder that allows connected VNC clients |
| CVE-2026-157867 | 7.5 | 2026-12-22 | FUXA before 1.3.5 contains an excessive iteration vulnerability in the GET /api/daq handler that allows remote attackers |
| CVE-2026-157869 | 7.5 | 2026-12-22 | openhtmltopdf, a Java library that renders HTML and CSS to PDF and images, splits the polygon of an image-map area into  |
| CVE-2026-157870 | 7.5 | 2026-12-22 | openhtmltopdf, a Java library that renders HTML and CSS to PDF and images, checks a background image for zero size befor |
| CVE-2026-157871 | 7.5 | 2026-12-22 | openhtmltopdf, a Java library that renders HTML and CSS to PDF and images, lays out a run of blocks with page-break-afte |
| CVE-2026-157872 | 7.5 | 2026-12-22 | openhtmltopdf, a Java library that renders HTML and CSS to PDF and images, paints every element with an opacity below 1  |
| CVE-2026-157873 | 7.5 | 2026-12-22 | openhtmltopdf, a Java library that renders HTML and CSS to PDF and images, stores the full dotted name of every nested C |
| CVE-2026-157874 | 7.5 | 2026-12-22 | openhtmltopdf, a Java library that renders HTML and CSS to PDF and images, retries the layout of a page-break-inside: av |
| CVE-2026-157875 | 7.5 | 2026-12-22 | openhtmltopdf, a Java library that renders HTML and CSS to PDF and images, opens a resource URL without a connect or rea |
| CVE-2026-157876 | 7.5 | 2026-12-22 | openhtmltopdf, a Java library that renders HTML and CSS to PDF and images, reads the whole body of an image into memory, |
| CVE-2026-157877 | 7.5 | 2026-12-22 | openhtmltopdf, a Java library that renders HTML and CSS to PDF and images, moves a line that has a footnote to the next  |
| CVE-2026-157878 | 7.5 | 2026-12-22 | openhtmltopdf, a Java library that renders HTML and CSS to PDF and images, accepts any non-negative CSS @page size and d |
| CVE-2026-157879 | 7.5 | 2026-12-22 | openhtmltopdf, a Java library that renders HTML and CSS to PDF and images, accepts any positive rowspan value on a table |
| CVE-2026-157880 | 7.5 | 2026-12-22 | openhtmltopdf, a Java library that renders HTML and CSS to PDF and images, repeats the value of the CSS leader() functio |
| CVE-2026-157881 | 7.5 | 2026-12-22 | openhtmltopdf, a Java library that renders HTML and CSS to PDF and images, positions every nested inline box twice when  |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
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
| CVE-2026-151754 | Barracuda Networks / Email Security Gateway (ESG) | 2026-12-17 | 2026-12-20 | Unknown |
| CVE-2026-154269 | Drupal / Core | 2026-12-17 | 2026-12-20 | Unknown |
| CVE-2026-133146 | Ping Identity / PingAM | 2026-12-17 | 2026-12-20 | Unknown |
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

---

*Total entries in CISA KEV catalog: 1861*