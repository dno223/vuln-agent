# Vulnerability Intelligence Report

**Date:** 2026-12-15  
**Generated:** 2026-12-15T04:30:59Z  

---

## Executive Summary

Our environment faces significant exposure from 184 high-severity CVEs, including two critical vulnerabilities scoring 10.0 and 9.9 (TOTOLINK and open-gsd gsd-core). Additionally, 11 new entries were added to the CISA Known Exploited Vulnerabilities catalog this week, covering widely deployed platforms including Palo Alto PAN-OS, Fortinet, JetBrains TeamCity, Microsoft Windows, and Vite. While no monitored CVEs currently match the KEV catalog, the volume and severity of new disclosures demand immediate attention. Prioritizing patching of critical-scored vulnerabilities and KEV-listed products is essential to reducing breach risk.

---

## Risk Narrative

The current threat landscape is characterized by rapid weaponization of newly disclosed vulnerabilities. The CISA KEV additions this week signal active exploitation of flaws in enterprise staples including Palo Alto and Fortinet security appliances, Microsoft Windows, and developer tooling like JetBrains TeamCity. Attackers targeting these platforms can achieve lateral movement, credential theft, and ransomware deployment. The two near-perfect CVSS scores among our 184 high-severity CVEs indicate remotely exploitable, low-complexity attack paths. Failure to act swiftly elevates risk of data breach, operational disruption, and regulatory non-compliance, with potential financial and reputational consequences disproportionate to the cost of timely remediation.

---

## Prioritized Action Items

1. Immediately patch or isolate systems running TOTOLINK A950RG firmware affected by CVE-2026-150795 (CVSS 10.0) to prevent full system compromise.
2. Remediate CVE-2026-150804 in open-gsd gsd-core (CVSS 9.9) by updating to a patched version or applying vendor mitigations without delay.
3. Apply emergency patches for all five CISA KEV additions affecting Palo Alto PAN-OS, Fortinet FortiAnalyzer/FortiManager, JetBrains TeamCity, Microsoft Windows, and Vite within 24-48 hours per CISA binding guidance.
4. Conduct an asset inventory to confirm exposure to the remaining 182 high-severity CVEs and prioritize remediation based on internet-facing and critical-system status.
5. Establish continuous KEV catalog monitoring and integrate alerts into the vulnerability management workflow to ensure future KEV additions trigger immediate response.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-145195 | 7.5 | 2026-12-14 | A flaw was found in GStreamer's RTSP authentication credential parsing. When an RTSP Digest challenge or Authorization h |
| CVE-2026-150792 | 7.3 | 2026-12-14 | A vulnerability was detected in zhangbw409 library_manager_system f6c9d9c96bf5d2a32ef741daeaa29d80e6db166b/56514767a5207 |
| CVE-2026-150795 | 10.0 | 2026-12-14 | A vulnerability was found in TOTOLINK A950RG 4.1.2cu.5204_B20210112/4.1.2cu.5268_B20221104. This affects an unknown func |
| CVE-2026-150796 | 7.5 | 2026-12-14 | A vulnerability was determined in nfdump up to 1.7.10. This impacts the function Process_ipfix_template_add/Process_ipfi |
| CVE-2026-150802 | 7.3 | 2026-12-14 | A vulnerability was found in DoltHub dolt up to 2.4.2. The affected element is the function ServeHTTP of the file go/lib |
| CVE-2026-150804 | 9.9 | 2026-12-14 | A security flaw has been discovered in open-gsd gsd-core up to 1.24.0. This impacts the function createStateIO of the fi |
| CVE-2026-150805 | 7.3 | 2026-12-14 | A weakness has been identified in linnovate mean up to 5c12e1303c911345f17229ce0b5efbfd3e0a32df. Affected is an unknown  |
| CVE-2026-150806 | 7.3 | 2026-12-14 | A security vulnerability has been detected in eddycjy go-gin-example up to 4f5174ca325b37f23edadad7c88d49586816a69c. Aff |
| CVE-2026-150807 | 7.3 | 2026-12-14 | A flaw has been found in lxf746 any-auto-register up to a6e481eb554b56a9aae6519d10d367c2ae7f9c9a. This affects an unknow |
| CVE-2026-150808 | 7.3 | 2026-12-14 | A vulnerability has been found in hooparam ownphotos 0.1/0.2.0-rc. This vulnerability affects unknown code of the file o |
| CVE-2026-151197 | 7.5 | 2026-12-14 | Electronic Document and Records Management System developed by 2100 Technology has an Improper Authentication vulnerabil |
| CVE-2026-150809 | 7.3 | 2026-12-14 | A vulnerability was determined in Buuntu fastapi-react 1.0.0/1.1.0/1.2.0. Impacted is an unknown function of the file co |
| CVE-2026-150810 | 7.3 | 2026-12-14 | A vulnerability was identified in Naccl NBlog up to b8e537cb27bb6635a0e0ecea0b51fcc327e2e32c. The affected element is an |
| CVE-2026-150811 | 7.3 | 2026-12-14 | A security flaw has been discovered in piupuer gin-web 1.2.0/1.2.1/1.2.2/1.2.2-simple/1.2.3. The impacted element is an  |
| CVE-2026-150812 | 7.3 | 2026-12-14 | A weakness has been identified in wassim249 fastapi-langgraph-agent-production-ready-template up to 8acf495ad9c64a7cc8af |
| CVE-2026-150813 | 7.3 | 2026-12-14 | A security vulnerability has been detected in GrowChief up to 0.3.0. This impacts the function signJWT/verifyJWT of the  |
| CVE-2026-121015 | 9.3 | 2026-12-14 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Shiptimize Shiptim |
| CVE-2026-135195 | 7.8 | 2026-12-14 | An Out-Of-Bounds Write vulnerability affecting the EPRT file reading procedure in SOLIDWORKS eDrawings from Release SOLI |
| CVE-2026-135196 | 7.8 | 2026-12-14 | An Improper Validation of Array Index vulnerability affecting the EPRT file reading procedure in SOLIDWORKS eDrawings fr |
| CVE-2026-135197 | 7.8 | 2026-12-14 | An Out-Of-Bounds Write vulnerability affecting the EASM file reading procedure in SOLIDWORKS eDrawings from Release SOLI |
| CVE-2026-135198 | 7.8 | 2026-12-14 | An Out-Of-Bounds Write vulnerability affecting the EPRT file reading procedure in SOLIDWORKS eDrawings from Release SOLI |
| CVE-2026-148642 | 7.1 | 2026-12-14 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Techsupport ECPay  |
| CVE-2026-150558 | 7.1 | 2026-12-14 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Blazethemes News K |
| CVE-2026-151104 | 10.0 | 2026-12-14 | A security vulnerability has been detected in Fanvil i16S up to 2.12.19. This affects an unknown part of the file /custo |
| CVE-2026-151105 | 10.0 | 2026-12-14 | A vulnerability was detected in Fanvil V64 up to 2.12.17.7/2.12.26.1. This vulnerability affects unknown code of the com |
| CVE-2026-101124 | 7.8 | 2026-12-14 | A flaw was found in StackRox (Red Hat Advanced Cluster Security). The Central Clusters and Collection gRPC services auth |
| CVE-2026-135912 | 9.8 | 2026-12-14 | Apache CXF’s JMS transport refuses inbound ObjectMessages unless allowObjectMessages is enabled, but it always read inbo |
| CVE-2026-140019 | 7.1 | 2026-12-14 | A path traversal vulnerability was found in oc-mirror's v1 engine. When importing a mirror archive with oc-mirror --v1 - |
| CVE-2026-151106 | 10.0 | 2026-12-14 | A flaw has been found in BlackVue K970X Plus 1.003. This issue affects the function main of the file /res/System/www/bla |
| CVE-2026-151108 | 8.8 | 2026-12-14 | A vulnerability was found in MSI Gaming App 6.2.0.98. The affected element is an unknown function in the library WinRing |
| CVE-2026-151109 | 7.8 | 2026-12-14 | A vulnerability was determined in CXWorld CapFrameX up to 1.9.2. The impacted element is an unknown function in the libr |
| CVE-2026-151237 | 7.8 | 2026-12-14 | A flaw was found in Evince. The incomplete fix for CVE-2026-46529 quoted attacker-influenced values passed to ev_spawn() |
| CVE-2026-10049 | 7.5 | 2026-12-14 | Improper input validation vulnerability in ABB 800xA, Control Software for AC 800M (AC 800M Controller Firmware; AC 800M |
| CVE-2026-151114 | 7.3 | 2026-12-14 | A security vulnerability has been detected in BeikeShop up to 2.0.0.32. This impacts the function verifyAndChangePasswor |
| CVE-2026-151115 | 9.9 | 2026-12-14 | A vulnerability was detected in TRENDnet TEW-635BRM 1.00.1C. Affected is the function vi_save of the file setup.cgi. Per |
| CVE-2026-151116 | 10.0 | 2026-12-14 | A flaw has been found in TRENDnet TEW-635BRM up to 20261115. Affected by this vulnerability is an unknown functionality  |
| CVE-2026-151423 | 8.1 | 2026-12-14 | Wiredoor before 1.8.3 contains an nginx configuration injection vulnerability that allows non-admin node token holders t |
| CVE-2026-151424 | 7.6 | 2026-12-14 | ProcessWire before 3.0.260 contains a stored cross-site scripting vulnerability in ProcessPageAdd::executeNavJSON() that |
| CVE-2026-5763 | 7.8 | 2026-12-14 | A heap buffer overflow vulnerability was found in QEMU. A time-of-check-time-of-use (TOCTOU) race condition on the virti |
| CVE-2026-150218 | 8.6 | 2026-12-14 | Nagios XI before 2026R2.1 contains an unauthenticated server-side request forgery vulnerability in the legacy dashlet wr |
| CVE-2026-151117 | 9.9 | 2026-12-14 | A vulnerability has been found in TRENDnet TEW-635BRM up to 20261115. Affected by this issue is the function ping_test/v |
| CVE-2026-151118 | 10.0 | 2026-12-14 | A vulnerability was found in TRENDnet TEW-635BRM up to 20261115. This affects the function addPortForward/delPortForward |
| CVE-2026-151156 | 10.0 | 2026-12-14 | A security vulnerability has been detected in Ruijie ReyeeOS 2.248. Impacted is an unknown function of the component Eas |
| CVE-2021-48029 | 7.5 | 2026-12-14 | libcddb through 1.3.2 contains a stack-based buffer overflow in cddb_write_data() where the CDDB_WRITE_APPEND macro adva |
| CVE-2026-125939 | 8.8 | 2026-12-14 | In Valkey before 7.2.17, 8.0.x before 8.0.14, 8.1.x before 8.1.13, 9.0.x before 9.0.9, 9.1.x before 9.1.5 and 9.2.x befo |
| CVE-2026-125940 | 8.8 | 2026-12-14 | In Valkey 9.0.x before 9.0.9, 9.1.x before 9.1.5 and 9.2.x before 9.2.2, RESTORE can load a hash that repeats an already |
| CVE-2026-125941 | 8.8 | 2026-12-14 | In Valkey 8.1.x before 8.1.13, 9.0.x before 9.0.9, 9.1.x before 9.1.5 and 9.2.x before 9.2.2, sdsnsplitargs_internal() c |
| CVE-2026-125943 | 8.8 | 2026-12-14 | In Valkey 9.1.x before 9.1.5 and 9.2.x before 9.2.2, the Lua script debugger's eval command leaves an error message on t |
| CVE-2026-125944 | 8.8 | 2026-12-14 | In Valkey before 7.2.17, 8.0.x before 8.0.14, 8.1.x before 8.1.13, 9.0.x before 9.0.9, 9.1.x before 9.1.5 and 9.2.x befo |
| CVE-2026-125945 | 7.5 | 2026-12-14 | In Valkey before 7.2.17, 8.0.x before 8.0.14, 8.1.x before 8.1.13, 9.0.x before 9.0.9, 9.1.x before 9.1.5 and 9.2.x befo |
| CVE-2026-125946 | 7.6 | 2026-12-14 | In Valkey 9.0.x from 9.0.2 before 9.0.9, 9.1.x before 9.1.5 and 9.2.x before 9.2.2, hsetexCommand() does not reject a ne |
| CVE-2026-125947 | 7.2 | 2026-12-14 | In Valkey 9.0.x before 9.0.9, 9.1.x before 9.1.5 and 9.2.x before 9.2.2, CLUSTER REPLICATE lacks the NOSCRIPT flag, so a |
| CVE-2026-151161 | 7.3 | 2026-12-14 | A vulnerability was determined in lelong182 FileManager up to a7497307d444f795d4f4186b9704c1b73204cb23. Affected is the  |
| CVE-2026-151497 | 8.2 | 2026-12-14 | WWBN AVideo before 29.10.0 contains an improper authentication vulnerability in plugin/Live/verifyToken.json.php that ac |
| CVE-2026-151499 | 7.5 | 2026-12-14 | Parse Server before 9.12.0-alpha.7 contains a denial of service vulnerability that allows unauthenticated attackers to b |
| CVE-2026-151500 | 8.8 | 2026-12-14 | SiYuan before 3.9.0 contains a code execution vulnerability that allows attackers to run bundled executables by luring u |
| CVE-2026-151508 | 7.5 | 2026-12-14 | vLLM 0.17.1 before 0.34.0 contains a denial of service vulnerability in Model Runner V1 (MRV1) because the scheduler pad |
| CVE-2026-151509 | 7.5 | 2026-12-14 | NocoDB before 2026.10.2 contains an information disclosure vulnerability in the shared view link-record picker that lets |
| CVE-2026-151515 | 7.5 | 2026-12-14 | Axios 0.28.0 before 0.35.0 and 1.0.0 before 1.21.0 contains a denial of service vulnerability in formDataToJSON that let |
| CVE-2026-151516 | 7.5 | 2026-12-14 | Axios 0.27.0 before 0.35.0 and 1.0.0 before 1.21.0 contains an uncontrolled resource consumption vulnerability in the de |
| CVE-2026-151517 | 7.5 | 2026-12-14 | Axios from 1.0.0 before 1.21.0 contains an event-loop starvation vulnerability in the Node.js HTTP adapter that allows m |
| CVE-2026-151522 | 7.5 | 2026-12-14 | Axios 0.20.0 before 0.35.0 and 1.0.0 before 1.21.0 contains an uncontrolled recursion vulnerability in utils.merge(), wh |
| CVE-2026-151527 | 7.5 | 2026-12-14 | AzuraCast through 0.24.1 contains a command injection vulnerability that allows users with only Manage Station Media per |
| CVE-2026-151530 | 8.8 | 2026-12-14 | AzuraCast through 0.24.1 allows OS command execution because each line of a remote playlist is passed unvalidated to Liq |
| CVE-2026-151531 | 7.5 | 2026-12-14 | pnpm from 11.5.3 before 11.28.5 contains a verification bypass that lets attackers evade tarball URL binding by wrapping |
| CVE-2026-151534 | 7.5 | 2026-12-14 | web-token jwt-framework and jwt-library before 4.2.9, jwt-core, jwt-signature-algorithm-rsa and jwt-encryption-algorithm |
| CVE-2026-151641 | 9.9 | 2026-12-14 | ToolJet before 4.0.11-lts contains an sql injection vulnerability that allows builder accounts to execute SQL as the Too |
| CVE-2026-151642 | 7.5 | 2026-12-14 | ToolJet before 4.0.11-lts contains an information disclosure vulnerability in runQuery() that allows unauthenticated att |
| CVE-2026-151643 | 7.5 | 2026-12-14 | ToolJet before 4.0.11-lts contains an information disclosure vulnerability that allows unauthenticated attackers to retr |
| CVE-2026-151646 | 8.1 | 2026-12-14 | RMQTT through 0.24.0 contains an authorization bypass vulnerability in the rmqtt-acl plugin that allows authenticated MQ |
| CVE-2026-151647 | 7.8 | 2026-12-14 | Game Music Emu (libgme) before 0.6.6 contains a heap-based buffer overflow vulnerability because Vgm_Emu::load_mem_() ac |
| CVE-2026-151648 | 7.0 | 2026-12-14 | Game Music Emu (libgme) before 0.6.6 contains an out-of-bounds write vulnerability because Ay_Emu::apu_addr is never ini |
| CVE-2026-115487 | 9.1 | 2026-12-14 | Missing authentication for critical function in Google MCP Toolbox (genai-toolbox) versions 0.26.0 through 1.14.0 allows |
| CVE-2026-118849 | 8.4 | 2026-12-14 | Dell Inventory Collector Client, versions prior to 15.0.3, contains a Stack-based Buffer Overflow vulnerability. An unau |
| CVE-2026-130605 | 7.3 | 2026-12-14 | In Progress ShareFile Storage Zones Controller v5.12.7 and below, the internal queue service relies on the network origi |
| CVE-2026-130606 | 7.7 | 2026-12-14 | In Progress ShareFile Storage Zones Controller v5.12.7 and below, the file copy service does not sufficiently validate r |
| CVE-2026-130607 | 7.2 | 2026-12-14 | In Progress ShareFile Storage Zones Controller v5.12.7 and below, insufficient validation of storage location paths and  |
| CVE-2026-133833 | 9.1 | 2026-12-14 | In Progress ShareFile Storage Zones Controller v6.0.0 through v6.0.3, insufficient verification of the authenticity of W |
| CVE-2026-148625 | 7.5 | 2026-12-14 | In Eclipse Mojarra versions 2.3.3.102 through 4.0.31, 4.1.0 through 4.1.22 and 5.0.0-M1 through 5.0.0-M14, the secret ke |
| CVE-2026-150220 | 7.5 | 2026-12-14 | Pathway versions 0.17.0 through 0.34.0 contain an insecure deserialization vulnerability in its input connectors that un |
| CVE-2026-150223 | 8.1 | 2026-12-14 | Invoice Ninja 5.12.52 through 5.14.1 contains a password reset poisoning vulnerability that allows unauthenticated attac |
| CVE-2026-150272 | 7.0 | 2026-12-14 | Missing authentication for a critical function in the AWS-ApplyChefRecipes document in AWS Systems Manager with Chef Cli |
| CVE-2026-151162 | 7.3 | 2026-12-14 | A vulnerability was identified in lelong182 FileManager up to a7497307d444f795d4f4186b9704c1b73204cb23. Affected by this |
| CVE-2026-151163 | 7.3 | 2026-12-14 | A security flaw has been discovered in 37954679 cak-filemanagement-system up to 5e6433246475e66462e1fea980688de96a049297 |
| CVE-2026-151164 | 7.3 | 2026-12-14 | A weakness has been identified in 37954679 cak-filemanagement-system up to 5e6433246475e66462e1fea980688de96a049297. Thi |
| CVE-2026-151165 | 7.3 | 2026-12-14 | A security vulnerability has been detected in 37954679 cak-filemanagement-system up to 5e6433246475e66462e1fea980688de96 |
| CVE-2026-151166 | 7.3 | 2026-12-14 | A vulnerability was detected in 37954679 cak-filemanagement-system up to 5e6433246475e66462e1fea980688de96a049297. This  |
| CVE-2026-151168 | 7.3 | 2026-12-14 | A vulnerability has been found in 37954679 cak-filemanagement-system up to 5e6433246475e66462e1fea980688de96a049297. The |
| CVE-2026-151172 | 7.3 | 2026-12-14 | A security flaw has been discovered in oretnom23 php-travel-agency-system up to 4e28b8f84d72420373dd15c3ae32900beb7e0635 |
| CVE-2026-151681 | 9.9 | 2026-12-14 | Source review identified potential unauthorized operator installation in Automation Portal Operator. A tenant-created po |
| CVE-2026-151682 | 9.1 | 2026-12-14 | Source review identified potential custom-host authorization bypass in Automation Orchestrator Operator. A tenant-contro |
| CVE-2026-151688 | 7.6 | 2026-12-14 | Type confusion between a scalar string and an array in S2OPC index range write service allows an authorized client to co |
| CVE-2026-151693 | 8.8 | 2026-12-14 | A potential privilege-escalation flaw was identified in the Kiali Operator when namespaced Kiali custom resources are wr |
| CVE-2026-150226 | 7.5 | 2026-12-14 | image-size prior to 2.1.0 contains a denial of service vulnerability in the PNM parser, where the header handlers decode |
| CVE-2026-151767 | 7.5 | 2026-12-14 | ImageMagick before 6.9.13-63 and 7.1.2-38 contains an uncontrolled resource consumption vulnerability in the MVG decoder |
| CVE-2026-151770 | 8.8 | 2026-12-14 | Dolibarr ERP CRM before 24.0.3 contains an incorrect authorization vulnerability in the updatecss action of htdocs/websi |
| CVE-2026-151771 | 8.8 | 2026-12-14 | D-Link DIR-816L firmware through 2.06b09_beta contains an OS command injection vulnerability in the UPnP GENA subscripti |
| CVE-2026-151772 | 8.0 | 2026-12-14 | RomM before 5.5.0-beta.2 contains an improper authentication vulnerability in get_current_active_user_from_openid_token( |
| CVE-2026-151781 | 7.0 | 2026-12-14 | In JetBrains Bazel plugin before 2026.3.2 arbitrary file creation outside the project was possible via a symlink before  |
| CVE-2026-151783 | 7.8 | 2026-12-14 | In JetBrains Bazel plugin before 2026.3.2 code execution was possible in untrusted projects via a repository-configured  |
| CVE-2026-151785 | 8.8 | 2026-12-14 | In JetBrains Hub before 2026.3.2121 account takeover was possible via automatic account linking because the Jira, Entra  |
| CVE-2026-151788 | 8.1 | 2026-12-14 | In JetBrains Hub before 2026.3.2121 cross-organization account takeover was possible in multi-tenant Microsoft Entra ID  |
| CVE-2026-151789 | 8.1 | 2026-12-14 | In JetBrains Hub before 2026.3.2121 an unauthenticated attacker could smuggle an additional OAuth redirect URI into a pe |
| CVE-2026-151790 | 7.2 | 2026-12-14 | In JetBrains Hub before 2026.3.2121 permanent tokens for trusted services allowed users with the Manage Service permissi |
| CVE-2026-150227 | 8.8 | 2026-12-14 | OpenClaw before 2026.10.1 contains an arbitrary code execution vulnerability in skill install flows, where the workspace |
| CVE-2026-112579 | 7.3 | 2026-12-14 | An injection issue was addressed with improved input validation. This issue is fixed in macOS Golden Gate 27.3, macOS Se |
| CVE-2026-112580 | 7.5 | 2026-12-14 | A denial-of-service issue was addressed with improved input validation. This issue is fixed in macOS Golden Gate 27.3, m |
| CVE-2026-113959 | 8.8 | 2026-12-14 | An out-of-bounds write issue was addressed with improved bounds checking. This issue is fixed in iOS 27.3 and iPadOS 27. |
| CVE-2026-113962 | 8.8 | 2026-12-14 | An out-of-bounds write issue was addressed with improved bounds checking. This issue is fixed in iOS 27.3 and iPadOS 27. |
| CVE-2026-113973 | 8.8 | 2026-12-14 | An out-of-bounds write issue was addressed with improved bounds checking. This issue is fixed in HomeView Software Versi |
| CVE-2026-113990 | 8.8 | 2026-12-14 | This issue was addressed with improved access restrictions. This issue is fixed in macOS Golden Gate 27.3, macOS Sequoia |
| CVE-2026-113992 | 8.8 | 2026-12-14 | An injection issue was addressed with improved validation. This issue is fixed in macOS Golden Gate 27.3, macOS Sequoia  |
| CVE-2026-129920 | 8.1 | 2026-12-14 | There is a heap-based buffer overflow vulnerability in NI grpc-sideband due to a missing length validation when moniker  |
| CVE-2026-132323 | 8.8 | 2026-12-14 | An out-of-bounds write issue was addressed with improved bounds checking. This issue is fixed in iOS 26.7.4 and iPadOS 2 |
| CVE-2026-132324 | 8.8 | 2026-12-14 | An out-of-bounds write issue was addressed with improved bounds checking. This issue is fixed in macOS Golden Gate 27.3, |
| CVE-2026-132409 | 7.8 | 2026-12-14 | A use-after-free issue was addressed with improved memory management. This issue is fixed in HomeView Software Version 2 |
| CVE-2026-132436 | 8.8 | 2026-12-14 | An out-of-bounds write issue was addressed with improved bounds checking. This issue is fixed in iOS 26.7.4 and iPadOS 2 |
| CVE-2026-132471 | 7.5 | 2026-12-14 | A denial-of-service issue was addressed with improved input validation. This issue is fixed in iOS 27.3 and iPadOS 27.3, |
| CVE-2026-132473 | 9.8 | 2026-12-14 | A path handling issue was addressed with improved validation. This issue is fixed in macOS Golden Gate 27.3. A remote at |
| CVE-2026-132512 | 8.8 | 2026-12-14 | An out-of-bounds write issue was addressed with improved bounds checking. This issue is fixed in HomeView Software Versi |
| CVE-2026-132519 | 8.8 | 2026-12-14 | An out-of-bounds write issue was addressed with improved bounds checking. This issue is fixed in Safari 27.3, iOS 26.7.4 |
| CVE-2026-132543 | 7.3 | 2026-12-14 | An access issue was addressed with additional sandbox restrictions. This issue is fixed in macOS Golden Gate 27.3. Unpac |
| CVE-2026-132544 | 7.3 | 2026-12-14 | An access issue was addressed with additional sandbox restrictions. This issue is fixed in macOS Golden Gate 27.3. Unpac |
| CVE-2026-132551 | 7.5 | 2026-12-14 | A memory corruption issue was addressed with improved memory handling. This issue is fixed in iOS 26.7.4 and iPadOS 26.7 |
| CVE-2026-132552 | 7.5 | 2026-12-14 | An out-of-bounds write issue was addressed with improved bounds checking. This issue is fixed in HomeView Software Versi |
| CVE-2026-145393 | 9.8 | 2026-12-14 | A validation issue was addressed with improved input sanitization. This issue is fixed in macOS Golden Gate 27.3, macOS  |
| CVE-2026-145396 | 7.4 | 2026-12-14 | An integer overflow was addressed with improved input validation. This issue is fixed in HomeView Software Version 27.3, |
| CVE-2026-145397 | 8.8 | 2026-12-14 | An out-of-bounds write issue was addressed with improved memory handling. This issue is fixed in Safari 27.3, iOS 27.3 a |
| CVE-2026-145402 | 7.4 | 2026-12-14 | A memory corruption issue was addressed with improved memory handling. This issue is fixed in HomeView Software Version  |
| CVE-2026-145427 | 8.8 | 2026-12-14 | An out-of-bounds write issue was addressed with improved bounds checking. This issue is fixed in HomeView Software Versi |
| CVE-2026-145441 | 8.8 | 2026-12-14 | An out-of-bounds write issue was addressed with improved bounds checking. This issue is fixed in HomeView Software Versi |
| CVE-2026-150126 | 9.6 | 2026-12-14 | Authorization bypass through a user-controlled bucket name in the Edge CV Portal in AWS Defect Detection Application bef |
| CVE-2026-150291 | 9.9 | 2026-12-14 | Reliance on a user-modifiable identity attribute in a security decision in the Edge CV Portal in AWS Defect Detection Ap |
| CVE-2026-151302 | 10.0 | 2026-12-14 | A vulnerability was identified in Tenda W18E 16.01.0.23(5258). This issue affects some unknown processing of the compone |
| CVE-2026-151308 | 9.0 | 2026-12-14 | A security vulnerability has been detected in D-Link DCS-6501LH 3.03.02. The impacted element is the function aoni_produ |
| CVE-2026-151883 | 9.8 | 2026-12-14 | BaaRai ARTEX before 0.7.2 contains a time-of-check time-of-use race condition in the workspace file API that allows untr |
| CVE-2026-151884 | 7.5 | 2026-12-14 | BaaRai ARTEX before 0.7.2 contains a path traversal vulnerability that allows attackers to write files into traffic/_del |
| CVE-2026-151885 | 8.2 | 2026-12-14 | BaaRai ARTEX before 0.7.2 creates the traffic/_index directory with mode 0755 and the index.sqlite database and its -wal |
| CVE-2026-151890 | 7.5 | 2026-12-14 | BaaRai ARTEX before 0.7.2 contains a time-of-check/time-of-use symlink vulnerability in writeTaskArchivePackage that all |
| CVE-2026-151894 | 7.5 | 2026-12-14 | BaaRai ARTEX before 0.7.2 contains an information disclosure vulnerability in chatbridge.SafeText that fails to drop nes |
| CVE-2026-151898 | 7.5 | 2026-12-14 | BaaRai ARTEX before 0.7.2 contains a sandbox escape vulnerability that allows remote attackers to run shell commands in  |
| CVE-2026-151906 | 9.8 | 2026-12-14 | BaaRai ARTEX before 0.7.2 fails to bind stored HTTP custom-tool secret headers and request bodies to a fixed canonical o |
| CVE-2026-151907 | 7.5 | 2026-12-14 | BaaRai ARTEX before 0.7.2 renders untrusted Markdown in finding reports, task reports, and agent transcripts without URL |
| CVE-2026-151909 | 7.9 | 2026-12-14 | BaaRai ARTEX before 0.7.1 contains an unchecked error handling vulnerability in the Docker sandbox runner where Kill and |
| CVE-2026-151910 | 7.6 | 2026-12-14 | BaaRai ARTEX before 0.7.1 contains an incorrect authorization vulnerability that allows agents to widen sandbox egress b |
| CVE-2026-151911 | 9.6 | 2026-12-14 | BaaRai ARTEX before 0.7.1 contains an indirect prompt injection vulnerability that allows malicious scanned websites to  |
| CVE-2026-151915 | 9.8 | 2026-12-14 | BaaRai ARTEX before 0.7.1 contains a TOCTOU symlink-following vulnerability in wsWrite, wsMkdir, and wsUpload in server/ |
| CVE-2026-151918 | 8.8 | 2026-12-14 | BaaRai ARTEX before 0.7.1 contains a guard bypass vulnerability that allows authenticated attackers to execute shell com |
| CVE-2026-151919 | 8.8 | 2026-12-14 | BaaRai ARTEX before 0.7.1 contains a shell injection vulnerability in the renderTemplate function of server/customtool.g |
| CVE-2026-151920 | 8.8 | 2026-12-14 | BaaRai ARTEX before 0.7.1 contains a path traversal vulnerability that allows workspace API callers to write files as ro |
| CVE-2026-151921 | 9.8 | 2026-12-14 | BaaRai ARTEX before 0.7.1 contains a validation bypass vulnerability in matchOne that causes asset interception block ru |
| CVE-2026-151925 | 9.8 | 2026-12-14 | BaaRai ARTEX before 0.7.1 contains an authorization bypass vulnerability that allows the planner agent to widen its own  |
| CVE-2026-151927 | 7.5 | 2026-12-14 | BaaRai ARTEX before 0.7.1 runs the agent command executor as root in the server's container and PID namespace, allowing  |
| CVE-2026-112927 | 7.7 | 2026-12-14 | The NET_CMSG_NXTHDR() macro in include/zephyr/net/net_ip.h advances to the next ancillary-data header by the cmsg_len va |
| CVE-2026-112928 | 7.5 | 2026-12-14 | ptp_msg_alloc() in subsys/net/lib/ptp/msg.c allocates every PTP message from a fixed k_mem_slab (CONFIG_PTP_MSG_POLL_SIZ |
| CVE-2026-112929 | 7.5 | 2026-12-14 | The PTP stack in subsys/net/lib/ptp allocates one TLV container from the fixed-size tlv_slab (default 2 * CONFIG_PTP_MSG |
| CVE-2026-112930 | 7.5 | 2026-12-14 | websocket_recv_msg() in subsys/net/lib/websocket/websocket.c called websocket_internal_disconnect() whenever the parsed  |
| CVE-2026-112931 | 7.4 | 2026-12-14 | In the Zephyr IPv6 stack, net_ipv6_input() passes every unicast packet not addressed to the receiving interface to ipv6_ |
| CVE-2026-151342 | 9.6 | 2026-12-14 | A vulnerability was detected in D-Link DIR-600L 2.17b02. This affects an unknown function of the file /etc/services/INET |
| CVE-2026-151897 | 7.8 | 2026-12-14 | AllenInstitute bmtk through 1.2.0 contains an eval injection vulnerability in filter_table() in ecephys_module.py that a |
| CVE-2026-151902 | 7.5 | 2026-12-14 | CountBot through 1.1.0 contains an authentication bypass vulnerability in RemoteAuthMiddleware.dispatch() that allows re |
| CVE-2026-151905 | 7.5 | 2026-12-14 | frago before 1.5.151 contains an authentication bypass vulnerability in AccessZoneMiddleware that admits loopback reques |
| CVE-2026-151930 | 7.8 | 2026-12-14 | Phonopy through 4.14.0 contains an insecure deserialization vulnerability in load_yaml() and related YAML readers that u |
| CVE-2026-151931 | 7.8 | 2026-12-14 | osxphotos through 0.78.3 contains an argument injection vulnerability in ExifTool.run_commands() that allows attackers t |
| CVE-2026-151932 | 7.8 | 2026-12-14 | LF Tools (QGIS plugin) before 2.18.7 contains an eval injection vulnerability in the Import photos with geotag algorithm |
| CVE-2026-151933 | 7.8 | 2026-12-14 | pycel through 1.0b30 contains a code injection vulnerability in OperandNode.emit() in excelformula.py that allows attack |
| CVE-2026-151964 | 7.8 | 2026-12-14 | NegMAS before 0.19.0 contains an unsafe deserialization vulnerability in negmas.serialization.deserialize() that allows  |
| CVE-2026-151965 | 7.8 | 2026-12-14 | pm4py before 2.7.23.17 contains a code injection vulnerability in evaluate_guard() that allows attackers to execute Pyth |
| CVE-2026-151968 | 7.5 | 2026-12-14 | ION-DTN through 4.2.1-a.2 contains a reachable assertion vulnerability in BPv7 bundle acquisition that allows unauthenti |
| CVE-2026-151969 | 7.5 | 2026-12-14 | ION-DTN through 4.2.1-a.2 contains an improper validation of specified quantity vulnerability in the BPv7 IMC destinatio |
| CVE-2026-151970 | 7.5 | 2026-12-14 | ION-DTN through 4.2.1-a.2 contains an integer overflow vulnerability in handleFileDataPdu() in cfdp/library/libcfdpP.c t |
| CVE-2026-151971 | 7.5 | 2026-12-14 | ION-DTN through 4.2.1-a.2 contains an integer overflow vulnerability in insertDataSegment() that allows unauthenticated  |
| CVE-2026-151972 | 7.5 | 2026-12-14 | ION-DTN through 4.2.1-a.2 contains a memory leak in ltpei_parse_extension() that allows unauthenticated remote attackers |
| CVE-2026-151973 | 9.8 | 2026-12-14 | Net-SNMP snmpd 5.10.pre2 before 5.10.rc2 contains a missing authorization vulnerability where Linux builds lacking netli |
| CVE-2026-151974 | 8.8 | 2026-12-14 | Net-SNMP snmpd 5.10.pre1 before 5.10.rc2 contains an improper privilege management vulnerability that allows SNMP write  |
| CVE-2026-138572 | 7.5 | 2026-12-15 | Cybozu Remote Service 4.1.0 through 4.1.5 contains a vulnerability where authentication is missing for critical function |
| CVE-2026-152067 | 8.2 | 2026-12-15 | Axoflow AxoSyslog 4.7.1 through 4.30.x before 4.31.0 has an out-of-bounds read in the opentelemetry() destination. In mo |
| CVE-2026-124634 | 8.8 | 2026-12-15 | A buffer overflow vulnerability in the ZDP attribute processing function of Zyxel GS1900-8 switch firmware versions thro |
| CVE-2026-127228 | 8.3 | 2026-12-15 | The control interface of the device requires no pairing, bonding, or encryption when receiving commands. Any BLE central |
| CVE-2026-127229 | 8.8 | 2026-12-15 | The firmware update mechanism uses the standard WCH ISP protocol, which has no field for a signature or digest; its veri |
| CVE-2026-127230 | 8.1 | 2026-12-15 | The device accepts control commands without any authentication or integrity protection. An attacker can craft arbitrary  |
| CVE-2026-151457 | 7.3 | 2026-12-15 | A security vulnerability has been detected in Venipa ytmdesktop2 up to 1.9.1. Affected is the function startApiServer of |
| CVE-2026-151463 | 7.3 | 2026-12-15 | A vulnerability was detected in rhysmorgan134 react-carplay up to 4.0.5. Affected by this vulnerability is the function  |
| CVE-2026-151470 | 7.3 | 2026-12-15 | A vulnerability has been found in oretnom23 php-travel-agency-system up to 4e28b8f84d72420373dd15c3ae32900beb7e0635. Thi |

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

---

*Total entries in CISA KEV catalog: 1826*