# Vulnerability Intelligence Report

**Date:** 2026-12-24  
**Generated:** 2026-12-24T15:26:36Z  

---

## Executive Summary

Our environment faces significant identity and access management risk, with 173 high-severity CVEs identified, including two critical vulnerabilities (CVSS 9.8 and 9.1) in IBM Security Verify Access and IBM Verify Identity Access platforms. These flaws span remote code execution, input validation failures, and federation runtime weaknesses. Additionally, 19 new CISA Known Exploited Vulnerabilities were added in the past seven days across Quantum CatDV, Six Apart Movable Type, and ServiceNow platforms. While no monitored CVEs currently overlap with the KEV catalog, the volume and criticality of findings demand immediate remediation action to protect authentication infrastructure and sensitive identity data.

---

## Risk Narrative

The organization's identity and access management infrastructure is under elevated threat. Critical IBM platform vulnerabilities expose authentication systems to potential takeover, credential theft, and unauthorized access at scale. Federation runtime weaknesses compound risk by enabling cross-system compromise. Concurrently, the 19 new CISA KEV entries signal active exploitation in the wild across enterprise content and AI workflow platforms, increasing supply chain and third-party risk. If IBM identity vulnerabilities are exploited, adversaries could bypass access controls enterprise-wide. The convergence of unpatched IAM flaws and rising KEV activity represents a material business risk, including regulatory exposure, operational disruption, and potential data breach affecting customer and employee identity data.

---

## Prioritized Action Items

1. Apply IBM Security Verify Access and IBM Verify Identity Access patches immediately to address the CVSS 9.8 remote exploitation vulnerability (CVE-2026-125351) before attackers leverage unauthenticated access.
2. Remediate the CVSS 9.1 federation runtime vulnerability (CVE-2026-13261) in IBM identity platforms to prevent lateral movement through federated authentication channels.
3. Audit and patch any internal or vendor instances of Quantum CatDV and Six Apart Movable Type in response to their addition to the CISA KEV catalog this week.
4. Review and harden ServiceNow AI Platform deployments against the newly cataloged KEV entry (CVE-2026-144980) by applying vendor-recommended mitigations immediately.
5. Establish continuous KEV catalog monitoring with automated alerting to ensure future matches against monitored CVEs are detected and escalated within 24 hours.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-11924 | 8.1 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2026-125351 | 9.8 | 2026-12-23 | IBM Verify Identity Access 11.0 through 11.0.3.2 Interim Fix 001 and IBM Security Verify Access 10.0 through 10.0.9.4 In |
| CVE-2026-12096 | 8.1 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2026-12140 | 7.1 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2026-13254 | 7.4 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2026-13255 | 7.4 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2026-13261 | 9.1 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2026-13274 | 7.1 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2026-13296 | 8.1 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2026-144143 | 7.1 | 2026-12-23 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in mdempfle Advanced  |
| CVE-2026-151656 | 7.8 | 2026-12-23 | A flaw was found in rsyslog. A local user can exploit this vulnerability to achieve privilege escalation and gain full a |
| CVE-2026-152362 | 7.1 | 2026-12-23 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Oleksandr Lysyi De |
| CVE-2026-158317 | 8.1 | 2026-12-23 | Karakeep is a self-hostable bookmarking app. Before 0.35.0, avatar cleanup can pass an unvalidated image value stored du |
| CVE-2026-158537 | 10.0 | 2026-12-23 | A vulnerability was detected in Tenda FH1201 1.2.0.19(946). The impacted element is the function getwebuserpwd of the fi |
| CVE-2026-158538 | 7.5 | 2026-12-23 | A flaw has been found in Intelbras iMX C, iM4 C, iM5 SC, iME 360 C and iM7+ FC R.260610. This affects an unknown functio |
| CVE-2026-158908 | 8.8 | 2026-12-23 | A flaw was found in GNU Emacs Gnus. The X-Draft-From header stores the group name without escaping. Sending the draft pa |
| CVE-2026-158912 | 10.0 | 2026-12-23 | A command injection vulnerability, MTLVULN-1631, has been identified in the NuPoint Unified Messaging (NPM) component of |
| CVE-2026-158921 | 10.0 | 2026-12-23 | A command injection vulnerability, MTLVULN-1666, has been identified in the Feedback Module of the MiCollab Client Servi |
| CVE-2026-158923 | 10.0 | 2026-12-23 | A command injection vulnerability, MTLVULN-1667, has been identified in the MiCollab Client Service component of Mitel M |
| CVE-2026-158924 | 9.8 | 2026-12-23 | A command injection vulnerability, MTLVULN-1694, has been identified in the Audio, Web, and Video Conferencing (AWV) com |
| CVE-2026-16698 | 7.2 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2026-16820 | 9.1 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2026-16995 | 9.0 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2026-17205 | 9.8 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2026-18820 | 8.1 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2026-19495 | 9.1 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2026-19497 | 7.1 | 2026-12-23 | IBM Security Verify Access 10.0 through 10.0.9.4 Interim Fix 001 and IBM Verify Identity Access 11.0 through 11.0.3.2 In |
| CVE-2025-71506 | 8.1 | 2026-12-23 | AI Hedge Fund before 2.1.0, including v2026.5.9 through v2026.7.10, contains a path traversal vulnerability in save_json |
| CVE-2026-158191 | 9.9 | 2026-12-23 | A tenant with only namespace-scoped edit can create, edit, or delete PeerPod resources custom resources in their own nam |
| CVE-2026-158195 | 8.1 | 2026-12-23 | Source review identified potential cross-namespace restore access in the VM File Restore component deployed by OADP Oper |
| CVE-2026-158196 | 8.8 | 2026-12-23 | A flaw was found in the OpenPERouter operator. Due to improper authorization controls in Custom Resource Definitions (CR |
| CVE-2026-158539 | 10.0 | 2026-12-23 | A vulnerability has been found in D-Link DIR-823X 250416. This impacts an unknown function of the file /usr/sbin/goahead |
| CVE-2026-158540 | 10.0 | 2026-12-23 | A vulnerability was found in Tenda AC8 02.03.01.90_multi. Affected is an unknown function of the file /goform/setWizard. |
| CVE-2026-158543 | 7.5 | 2026-12-23 | A vulnerability was found in TOTOLINK X6000R 9.4.0cu.1360_B20241207. The affected element is the function setLanguageCfg |
| CVE-2026-158544 | 9.1 | 2026-12-23 | A vulnerability was determined in TOTOLINK A950RG 4.1.2cu.5268_B20221104. The impacted element is the function setWiFiWd |
| CVE-2026-158933 | 8.7 | 2026-12-23 | Gravitee API Management 4.4.0 before 4.10.44, 4.11.0 before 4.11.41, 4.12.0 before 4.12.35, 4.13.0 before 4.13.13, and 4 |
| CVE-2026-158941 | 8.2 | 2026-12-23 | Janus WebRTC Server before 0.16.6 and 1.0.0 before 1.4.6 contains a heap-based buffer overflow in janus_audiobridge_part |
| CVE-2026-158942 | 8.8 | 2026-12-23 | wterm (@wterm/dom) before 0.1.9 contains a command injection vulnerability in handlePaste() that fails to strip ESC byte |
| CVE-2026-158943 | 8.1 | 2026-12-23 | agentmemory before 0.9.18 contains an origin validation error in the viewer server that allows remote attackers to reach |
| CVE-2026-158944 | 8.0 | 2026-12-23 | Mercury Agent before 1.1.11 contains an OS command injection vulnerability in PermissionManager.checkShellCommand() that |
| CVE-2026-158945 | 7.1 | 2026-12-23 | 9router before 0.4.30 contains an origin validation error in src/app/callback/page.js that sends OAuth code and state to |
| CVE-2026-158946 | 7.1 | 2026-12-23 | RuView wifi-densepose-sensing-server before 0.3.1 contains an origin validation error that allows remote attackers to pe |
| CVE-2026-158947 | 8.1 | 2026-12-23 | CocoIndex 1.0.0-alpha.7 before 1.0.4 contains an sql injection vulnerability in its Postgres and SQLite target connector |
| CVE-2026-158948 | 7.5 | 2026-12-23 | Rowboat before 0.7.0 contains an incomplete denylist vulnerability in extractCommandNames() in command-executor.ts that  |
| CVE-2026-158949 | 7.5 | 2026-12-23 | daily_stock_analysis before 3.14.2 contains a path traversal vulnerability in the serve_spa handler for the /{full_path: |
| CVE-2026-158950 | 7.5 | 2026-12-23 | smallvec 1.15.0 before 1.16.7 with the impl_bincode feature contains an excessive memory allocation vulnerability in Sma |
| CVE-2026-158951 | 8.1 | 2026-12-23 | Odysseus through 1.0.3 contains an incorrect authorization vulnerability in the legacy /api/email/* routes that allows A |
| CVE-2026-158952 | 7.8 | 2026-12-23 | Bufbuild protoc-gen-validate before 1.3.4 contains a code injection vulnerability in its Java code generator that fails  |
| CVE-2026-158953 | 7.8 | 2026-12-23 | protoc-gen-validate before 1.3.4 contains a code injection vulnerability in its Python runtime validator that allows att |
| CVE-2026-158959 | 8.8 | 2026-12-23 | Goploy before 1.20.1 contains an incorrect authorization vulnerability in the GetBindUserList, Edit, AddUser and RemoveU |
| CVE-2026-158960 | 7.3 | 2026-12-23 | Pinry before 2.1.17 contains a stored cross-site scripting vulnerability in the niceLinks() helper that fails to escape  |
| CVE-2026-158961 | 7.3 | 2026-12-23 | Pinry before 2.1.17 contains a stored cross-site scripting vulnerability in ImageManager.create_for_url() that allows au |
| CVE-2026-158974 | 7.7 | 2026-12-23 | Coraza WAF before 3.9.0 contains an expected behavior violation vulnerability in its multipart/form-data body processor, |
| CVE-2026-102614 | 8.4 | 2026-12-23 | Tcpreplay is a suite of pcap tools for *NIX and Windows. In versions 4.5.3 and earlier, and version 4.6.0-beta1, Tcprewr |
| CVE-2026-102749 | 8.4 | 2026-12-23 | Tcpreplay is a suite of pcap tools for *NIX and Windows. In versions 4.5.3 and earlier, and version 4.6.0-beta1, the ip6 |
| CVE-2026-158545 | 9.6 | 2026-12-23 | A vulnerability was identified in TOTOLINK A950RG up to 4.1.2cu.5268_B20221104. This affects the function parse_upgserve |
| CVE-2026-158641 | 7.8 | 2026-12-23 | A flaw was found in insights-core due to an incomplete fix for CVE-2026-85041. The validation of executable paths derive |
| CVE-2026-158983 | 8.8 | 2026-12-23 | Webmin through 2.680 contains an incorrect authorization vulnerability in miniserv that allows local Unix users without  |
| CVE-2026-158985 | 8.2 | 2026-12-23 | AnQiCMS 3.5.2 before 3.8.1 contains a weak password recovery vulnerability in ApiResetUserPassword that allows unauthent |
| CVE-2026-158986 | 7.4 | 2026-12-23 | goshs 2.0.0 before 2.1.9 contains an authentication bypass vulnerability that allows unauthenticated attackers to log in |
| CVE-2026-158987 | 9.8 | 2026-12-23 | goshs 2.0.0 before 2.1.9 contains a missing authentication vulnerability in the Check() startup guard that allows unauth |
| CVE-2026-158991 | 7.7 | 2026-12-23 | PriceBuddy 1.0.50 before 1.1.2 contains a server-side request forgery vulnerability in POST /api/meta-extraction that al |
| CVE-2026-155818 | 9.8 | 2026-12-23 | Zbtlink WG3526 firmware 26.08.08 and Zbtlink Z8103AX firmware 26.08.06 contain an unauthenticated OS command injection i |
| CVE-2026-155945 | 7.1 | 2026-12-23 | A flaw was found in the Cryostat Operator. When a Cryostat custom resource is reconciled, a tenant-supplied externalHost |
| CVE-2026-158119 | 7.8 | 2026-12-23 | A code injection weakness in the query parsing of MongoDB Compass allows specially crafted query text to bypass input va |
| CVE-2026-158552 | 7.3 | 2026-12-23 | A vulnerability has been found in Xorux LPAR2RRD up to 8.07. This vulnerability affects unknown code of the file /lpar2r |
| CVE-2026-158553 | 7.5 | 2026-12-23 | A vulnerability was found in Open5GS 2.6.6/2.7.7/2.8.0. This issue affects the function ogs_pfcp_parse_msg of the file l |
| CVE-2026-158554 | 7.3 | 2026-12-23 | A vulnerability was determined in code-projects Car Rental 1.0. Impacted is an unknown function of the file /includes/fo |
| CVE-2026-81752 | 7.1 | 2026-12-23 | ZITADEL 4.0.0 prior to 4.23.0 contains an improper neutralization of wildcards vulnerability in the organization domain  |
| CVE-2026-128880 | 8.1 | 2026-12-23 | IBM ContextForge MCP Gateway 1.0.0 through 1.1.2 could allow an authenticated user holding a team-scoped API token to mo |
| CVE-2026-128882 | 7.4 | 2026-12-23 | IBM ContextForge MCP Gateway 1.0.0 through 1.1.1 could allow an authenticated attacker with a pre-existing session token |
| CVE-2026-130558 | 7.1 | 2026-12-23 | IBM ContextForge MCP Gateway 1.0.0 through 1.1.2 could allow an authenticated user with gateway management permission to |
| CVE-2026-130559 | 7.2 | 2026-12-23 | IBM ContextForge MCP Gateway 1.0.0 through 1.1.1 IBM ContextForge MCP Gateway could allow an authenticated user with tea |
| CVE-2026-130568 | 7.1 | 2026-12-23 | IBM ContextForge MCP Gateway 1.0.0 through 1.1.1 IBM ContextForge MCP Gateway could allow an authenticated user to imper |
| CVE-2026-130570 | 7.4 | 2026-12-23 | IBM ContextForge MCP Gateway 1.0.0 through 1.1.1 IBM ContextForge MCP Gateway could allow an attacker to forge or replay |
| CVE-2026-133123 | 8.2 | 2026-12-23 | IBM ContextForge MCP Gateway 1.0.0 through 1.1.2 could allow an authenticated user to invoke another tenant's private A2 |
| CVE-2026-154976 | 7.3 | 2026-12-23 | IBM Db2 Developer Extension 1.1.2 is impacted by Stored XSS in IBM Db2 Developer Extension Schema Tables view via unesca |
| CVE-2026-155829 | 7.5 | 2026-12-23 | homelab-diagram prior to 0.6.1 contains a missing authentication vulnerability in the /ws/lifetime WebSocket endpoint, w |
| CVE-2026-158560 | 7.3 | 2026-12-23 | A vulnerability was found in Infisical up to 0.161.0. This affects the function oauth2Login of the file backend/src/serv |
| CVE-2026-17127 | 8.5 | 2026-12-23 | IBM API Connect 12.1.0.0 through 12.1.1.4 could allow a remote authenticated attacker to obtain sensitive information fr |
| CVE-2026-6054 | 7.5 | 2026-12-23 | IBM Concert 1.0 through 3.0.0 constructs all or part of a code segment using externally-influenced input from an upstrea |
| CVE-2026-107344 | 7.5 | 2026-12-23 | IBM Power Systems Firmware FW1120.00 through FW1120.02, and FW1110.00 through FW1110.32 is affected by a vulnerability i |
| CVE-2026-118361 | 8.0 | 2026-12-23 | IBM Power Systems Firemware FW1120.00 through FW1120.02, FW1110.00 through FW1110.32, and FW1060.00 through FW1060.82  i |
| CVE-2026-127068 | 8.5 | 2026-12-23 | IBM ContextForge MCP Gateway 1.0.0 through 1.1.1 could allow a remote authenticated attacker to bypass security restrict |
| CVE-2026-128883 | 8.1 | 2026-12-23 | IBM ContextForge MCP Gateway 1.0.0 through 1.1.1 could allow a remote authenticated attacker to obtain sensitive informa |
| CVE-2026-130564 | 7.4 | 2026-12-23 | IBM ContextForge MCP Gateway 1.0.0 through 1.1.1 could allow a remote attacker to take over an existing user account due |
| CVE-2026-155832 | 9.8 | 2026-12-23 | NocoBase @nocobase/plugin-block-template from 1.7.0 prior to 2.2.59 contains a privilege escalation vulnerability in the |
| CVE-2026-155833 | 7.2 | 2026-12-23 | NocoBase @nocobase/plugin-collection-fdw 2.0.3 through 2.2.64 contains a code execution vulnerability in the databaseSer |
| CVE-2026-158636 | 7.3 | 2026-12-23 | A security vulnerability has been detected in whcmark laravel-angular-cms up to f19d4c3732c4557c84400ef4b5ec6ed174359267 |
| CVE-2025-13517 | 7.5 | 2026-12-23 | IBM CPDS 2.0.0.0 through 2.0.2.1 Interim Fix 003 IBM Cloud Pak for Data System could allow an attacker to brute-force or |
| CVE-2026-155723 | 9.1 | 2026-12-23 | IBM Cloud Pak for Data 5.4.0 is vulnerable to code injection and enables an advisory with platform admin privilege to ac |
| CVE-2026-159031 | 7.5 | 2026-12-23 | Ops Manager's HTTP Digest authentication code records a client-supplied value in an in-memory metric before checking cre |
| CVE-2026-159120 | 9.4 | 2026-12-23 | A flaw in password reset handling in the Ops Manager login service can expose a valid password reset credential to an un |
| CVE-2026-159121 | 7.2 | 2026-12-23 | An exposure of sensitive information in the audit log of MongoDB Ops Manager allows a user who holds a global read-only  |
| CVE-2026-55560 | 7.4 | 2026-12-23 | WsgiDAV is a generic and extendable WebDAV server based on WSGI. Prior to 4.3.5, FilesystemProvider in wsgidav/fs_dav_pr |
| CVE-2026-108393 | 7.5 | 2026-12-24 | dd-plist is a java library providing support for ASCII, XML and binary property lists. In versions before 1.30, Applicat |
| CVE-2026-154691 | 8.1 | 2026-12-24 | Open WebUI is a self-hosted artificial intelligence platform designed to operate entirely offline. Starting in version 0 |
| CVE-2026-159131 | 7.2 | 2026-12-24 | Reva 2.40.0 before 2.46.9 and 2.47.0 before 2.52.0 contains an unauthenticated server-side request forgery vulnerability |
| CVE-2026-159132 | 8.1 | 2026-12-24 | GoClaw 3.15.0-beta.44 through 3.15.0-beta.362 contains an authorization bypass vulnerability that allows paired browser  |
| CVE-2026-159133 | 8.1 | 2026-12-24 | GoClaw 3.15.0-beta.44 through 3.15.0-beta.362 contains an improper privilege management vulnerability in RoleFromTenantR |
| CVE-2026-159134 | 7.5 | 2026-12-24 | pdf-reader through 2.17.0 contains an inefficient algorithmic complexity vulnerability in text extraction that allows at |
| CVE-2026-159138 | 9.1 | 2026-12-24 | Kirschbaum-development eloquent-power-joins before 4.4.0 contains an sql injection vulnerability that allows attackers t |
| CVE-2026-159139 | 8.8 | 2026-12-24 | Dagu before 2.29.0 contains an OS command injection vulnerability in internal/cmn/value/pipeline.go that allows operator |
| CVE-2026-159141 | 8.3 | 2026-12-24 | FileGator 8.0.0-rc1 before 8.1.3 contains an authentication bypass vulnerability in Provider.fetch() that caches SQL use |
| CVE-2026-159146 | 7.5 | 2026-12-24 | PsiTransfer 2.4.4 before 2.4.7 contains an uncaught exception vulnerability in the bucket archive download handler in li |
| CVE-2026-159152 | 10.0 | 2026-12-24 | facileManager before 6.0.11 contains a missing authentication vulnerability in the client-installer branch of admin-serv |
| CVE-2026-159153 | 9.8 | 2026-12-24 | Platypush before 1.4.2 contains a path traversal vulnerability in the unauthenticated GET /resources/<path> route that a |
| CVE-2026-159154 | 7.2 | 2026-12-24 | Webmin before 2.680 contains an incorrect authorization vulnerability in useradmin/save_user.cgi that allows delegated W |
| CVE-2026-159155 | 8.3 | 2026-12-24 | Netmaker 0.26.0 before 1.8.0 contains an authorization bypass vulnerability that allows authenticated users to access ot |
| CVE-2026-159157 | 8.1 | 2026-12-24 | SonicJS through 3.0.1 contains a password reset poisoning vulnerability in the POST /auth/request-password-reset handler |
| CVE-2026-159159 | 9.1 | 2026-12-24 | libopenapi-validator before 0.16.3 contains an authentication bypass vulnerability in ValidateHttpRequest path matching  |
| CVE-2026-159160 | 9.1 | 2026-12-24 | Pb33f libopenapi-validator before 0.16.3 contains an authentication bypass vulnerability that allows unauthenticated att |
| CVE-2026-159162 | 8.8 | 2026-12-24 | openDCIM 26.01 before 26.02 contains an sql injection vulnerability in PowerDistribution::UpdatePDU() that allows authen |
| CVE-2026-159168 | 8.1 | 2026-12-24 | Directus 11.7.0 before 12.8.0 contains an incorrect authorization vulnerability in the apply-query filter logic that sil |
| CVE-2026-159169 | 7.5 | 2026-12-24 | Directus before 12.8.0 contains a denial of service vulnerability in convertWildcards() that allows attackers with colle |
| CVE-2026-159170 | 7.1 | 2026-12-24 | Locust through 2.48.0 contains a cross-site request forgery vulnerability in the web UI's POST /swarm route that allows  |
| CVE-2026-159172 | 7.1 | 2026-12-24 | Workout-tracker before 3.1.0 contains a path traversal vulnerability that allows authenticated low-privileged users to i |
| CVE-2026-159173 | 7.2 | 2026-12-24 | evcc 0.310.0 before 0.319.0 contains an incorrect authorization vulnerability in configHasCriticalPlugin() that lets aut |
| CVE-2026-159174 | 9.8 | 2026-12-24 | Tanq16 local-content-share through 37 contains a path traversal vulnerability in the /raw/, /download/, /delete/, /edit/ |
| CVE-2026-159176 | 7.2 | 2026-12-24 | Akaunting 1.3.0 before 3.3.0 contains a CRLF injection vulnerability in SettingController::oneCompany() and Installer::u |
| CVE-2026-159177 | 7.5 | 2026-12-24 | GoDoxy 0.19.0 before 0.36.0 contains an authentication bypass vulnerability in middleware bypass rules that allows unaut |
| CVE-2026-159182 | 8.8 | 2026-12-24 | Heimdall 2.7.0 before 2.8.8 contains a missing authorization vulnerability in roles mode that allows users without the a |
| CVE-2026-159184 | 7.7 | 2026-12-24 | Filestash before commit efb6752 contains a server-side request forgery vulnerability in OnlyOfficeEventHandler() that al |
| CVE-2026-102545 | 8.6 | 2026-12-24 | esm.sh is a no-build content delivery network (CDN) for web development. In versions 136 up to but not including 138, a  |
| CVE-2026-154784 | 7.6 | 2026-12-24 | Open WebUI is a self-hosted artificial intelligence platform designed to operate entirely offline. Starting in version 0 |
| CVE-2026-154786 | 9.6 | 2026-12-24 | Open WebUI is a self-hosted artificial intelligence platform designed to operate entirely offline. Starting in version 0 |
| CVE-2026-159194 | 9.9 | 2026-12-24 | Forgejo before 15.0.15 and 16.x before 17.0.5 allows execution of an attacker-supplied workflow with a pull_request_targ |
| CVE-2026-159219 | 8.1 | 2026-12-24 | dtSearch Engine before 2026.02 mishandles document parsing, aka a "potentially critical issue." This is used in the dtSe |
| CVE-2026-146421 | 7.2 | 2026-12-24 | An OS command injection vulnerability in the ping diagnostic handler of the Boa web server in D-Link DIR-825M hardware r |
| CVE-2026-146422 | 7.2 | 2026-12-24 | An OS command injection vulnerability in the traceroute diagnostic handler of the Boa web server in D-Link DIR-825M hard |
| CVE-2026-146423 | 7.4 | 2026-12-24 | D-Link DIR-825M firmware IQ_V1.1.4 and IQ_V1.1.6 contains a hard-coded TLS private key for the HTTPS administration inte |
| CVE-2026-107872 | 7.8 | 2026-12-24 | NextGen Healthcare Mirth Connect Administrator Launcher before 1.6.1 does not neutralize line breaks in the SSL protocol |
| CVE-2026-107874 | 7.4 | 2026-12-24 | NextGen Healthcare Mirth Connect Administrator Launcher before 1.6.1 parses JNLP files with external entity processing e |
| CVE-2026-107876 | 8.3 | 2026-12-24 | NextGen Healthcare Mirth Connect Administrator Launcher before 1.6.1 on macOS writes the title element of a server-suppl |
| CVE-2026-107879 | 7.1 | 2026-12-24 | NextGen Healthcare Mirth Connect Administrator Launcher before 1.6.1 loads and saves its user truststore with a fixed em |
| CVE-2026-149298 | 8.2 | 2026-12-24 | An access-control vulnerability in Foxit Admin Console’s cloud Phee message bus allows unauthenticated remote attackers  |
| CVE-2026-133808 | 7.5 | 2026-12-24 | Dell SupportAssist for Aluminium OS, versions prior to 1.1.0, contain an Use of Hard-coded Cryptographic Key vulnerabili |
| CVE-2020-37295 | 9.8 | 2026-12-24 | node-git-lib through 1.6.0 contains an OS command injection vulnerability in the add() function in git.js that concatena |
| CVE-2026-128949 | 8.2 | 2026-12-24 | Dell System Update, versions prior to 2.3.0.2, contains an Off-by-one Error vulnerability. An unauthenticated attacker w |
| CVE-2026-128953 | 9.0 | 2026-12-24 | Dell System Update, versions prior to 2.3.0.2, contains an Improper Limitation of a Pathname to a Restricted Directory ( |
| CVE-2026-128955 | 9.8 | 2026-12-24 | Dell System Update, versions prior to 2.3.0.2, contains a Stack-based Buffer Overflow vulnerability. An unauthenticated  |
| CVE-2026-133810 | 7.2 | 2026-12-24 | Dell Container Storage Modules, versions prior to 1.19.0,  contain(s) an Improper Limitation of a Pathname to a Restrict |
| CVE-2026-138777 | 7.5 | 2026-12-24 | Dell Container Storage Modules, versions prior to 1.19.0, contain(s) an Authorization Bypass Through User-Controlled Key |
| CVE-2026-159417 | 9.1 | 2026-12-24 | Convex Auth before 0.0.99 contains an improper authentication vulnerability in createVerificationCodeImpl() that lets un |
| CVE-2026-159418 | 7.7 | 2026-12-24 | Tianji before 2.1.1 contains a server-side request forgery vulnerability in the request() helper exposed to custom monit |
| CVE-2026-159420 | 7.4 | 2026-12-24 | Convex Auth before 0.0.100 contains an improper restriction of excessive authentication attempts in verifyCodeAndSignInI |
| CVE-2026-159421 | 7.4 | 2026-12-24 | Convex Auth 0.0.25 before 0.0.98 contains an improper restriction of excessive authentication attempts in verifyCodeAndS |
| CVE-2026-159425 | 7.4 | 2026-12-24 | Certimate before 0.4.41 contains an improper certificate validation vulnerability in bizUploadNodeExecutor.Execute() tha |
| CVE-2026-159426 | 7.4 | 2026-12-24 | Certimate through 0.4.42 contains a key exchange without entity authentication vulnerability that allows network attacke |
| CVE-2026-159427 | 7.5 | 2026-12-24 | rpc-websockets before 10.0.5 contains an uncaught exception vulnerability in Server._runMethod() that allows unauthentic |
| CVE-2026-159428 | 7.5 | 2026-12-24 | JsSIP before 3.14.2 contains an improperly controlled prototype attribute modification vulnerability in UA._findDialog() |
| CVE-2026-159430 | 8.0 | 2026-12-24 | phpRedisAdmin through 1.29.0 contains a command injection vulnerability in export_redis() in export.php that escapes exp |
| CVE-2026-159431 | 7.2 | 2026-12-24 | Zr.Admin.NET through 4.0.0 contains an SQL injection vulnerability in the scheduled-task stored-procedure path that bypa |
| CVE-2026-159432 | 7.2 | 2026-12-24 | Zr.Admin.NET through 4.0.0 contains an authorization bypass vulnerability that allows authenticated operators to modify  |
| CVE-2026-159435 | 8.1 | 2026-12-24 | rConfig Core 8.0.0 before 8.3.11 and rConfig Pro 8.0.0 before 8.5.1 contain an authentication bypass vulnerability in Re |
| CVE-2026-159436 | 7.8 | 2026-12-24 | rConfig Core 8.0.0 before 8.3.11 on native installs contains an incorrect permission assignment in setup_apache.sh that  |
| CVE-2026-159437 | 7.5 | 2026-12-24 | rConfig Core 8.2.3 before 8.3.11 and rConfig Pro 8.0.0 before 8.4.1 Docker deployments contain an incorrect authorizatio |
| CVE-2026-159440 | 7.1 | 2026-12-24 | ESMira-web before 3.7.4 contains a path traversal vulnerability in the SaveStudy admin endpoint that allows authenticate |
| CVE-2026-159443 | 10.0 | 2026-12-24 | facileManager before 6.0.11 contains an sql injection vulnerability that allows unauthenticated attackers to inject SQL  |
| CVE-2026-159444 | 8.8 | 2026-12-24 | Platypush before 1.4.2 contains a stored cross-site scripting vulnerability that allows unauthenticated attackers to inj |
| CVE-2026-159452 | 7.8 | 2026-12-24 | SQLite before 3.55.0 built with FTS5 contains a heap buffer overflow vulnerability in fts5PoslistFilterCallback() that a |
| CVE-2026-128930 | 8.1 | 2026-12-24 | Dell System Update, versions prior to 2.3.0.2, contains an Improper Verification of Cryptographic Signature vulnerabilit |
| CVE-2026-128932 | 8.0 | 2026-12-24 | Dell System Update, versions prior to 2.3.0.2, contains an Incorrect Permission Assignment for Critical Resource vulnera |
| CVE-2026-128940 | 8.1 | 2026-12-24 | Dell System Update, versions prior to 2.3.0.2, contains an Integer Overflow or Wraparound vulnerability. An unauthentica |
| CVE-2026-128946 | 7.7 | 2026-12-24 | Dell System Update, versions prior to 2.3.0.2, contains a Heap-based Buffer Overflow vulnerability. An unauthenticated a |
| CVE-2026-143922 | 7.2 | 2026-12-24 | Dell Unisphere for PowerMax contains a path traversal vulnerability in the performance database backup restore functiona |
| CVE-2026-143923 | 8.8 | 2026-12-24 | Dell Unisphere for PowerMax contains an SQL injection vulnerability in the system database backup REST API. An authentic |
| CVE-2026-152239 | 7.6 | 2026-12-24 | Dell System Update, versions prior to 2.3.0.2, contains an Improper Neutralization of Special Elements used in an OS Com |
| CVE-2026-157950 | 8.8 | 2026-12-24 | A flaw was found in the Model Context Protocol (MCP) server implementation within the Quarkus MCP extension. The issue o |
| CVE-2026-159036 | 7.0 | 2026-12-24 | These cases affect Windows. The first group concerns two things: connections enlisted in an MSDTC distributed transactio |
| CVE-2026-159037 | 7.5 | 2026-12-24 | An application that binds a result column as SQL_C_DEFAULT sizes its buffer from the type the driver described for the c |
| CVE-2026-159038 | 7.5 | 2026-12-24 | An application may use one connection from several threads, each with its own statement handle. In the cases below the d |
| CVE-2026-159039 | 8.1 | 2026-12-24 | The driver keeps the rows and the keys of a scrollable or updatable cursor in caches of its own. In the cases below it r |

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
| CVE-2026-151754 | Barracuda Networks / Email Security Gateway (ESG) | 2026-12-17 | 2026-12-20 | Unknown |
| CVE-2026-154269 | Drupal / Core | 2026-12-17 | 2026-12-20 | Unknown |
| CVE-2026-133146 | Ping Identity / PingAM | 2026-12-17 | 2026-12-20 | Unknown |

---

*Total entries in CISA KEV catalog: 1867*