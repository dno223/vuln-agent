# Vulnerability Intelligence Report

**Date:** 2026-12-23  
**Generated:** 2026-12-23T15:30:45Z  

---

## Executive Summary

Our environment faces significant exposure across 305 high-severity vulnerabilities, including two rated CVSS 10.0 affecting Edimax network devices and multiple 9.9-rated flaws in OpenStack and Edimax camera systems. These critical flaws allow remote code execution and full system compromise. Additionally, 37 new CISA Known Exploited Vulnerabilities were added this week, targeting platforms including ServiceNow, Apple iOS, and Acronis Backup — indicating active real-world exploitation. While none of our currently monitored CVEs appear in the KEV catalog today, the volume and severity of new entries demand immediate attention to patch management and asset inventory processes.

---

## Risk Narrative

The current threat landscape reflects a surge in critical network device and infrastructure vulnerabilities actively targeted by threat actors. CVSS 10.0 flaws in Edimax routers enable unauthenticated remote code execution, posing complete network compromise risk. The OpenStack flaw threatens multi-tenant cloud integrity. CISA's addition of 37 KEV entries in seven days signals accelerating exploitation of enterprise platforms including backup solutions and mobile operating systems — high-value targets for ransomware and data exfiltration campaigns. Hardcoded credentials in Dell SCG further expand the attack surface. The business risk includes operational disruption, data breaches, regulatory penalties, and reputational damage if these vulnerabilities are exploited before remediation is completed.

---

## Prioritized Action Items

1. Immediately isolate or patch all Edimax BR-6428nS and BR-6428NS devices to remediate the two CVSS 10.0 remote code execution vulnerabilities (CVE-2026-156911, CVE-2026-156912).
2. Upgrade OpenStack meta-operator to a patched version to address the CVSS 9.9 namespace privilege escalation flaw (CVE-2026-156546) within 24 hours.
3. Audit and update all ServiceNow, Apple iOS/iPadOS, and Acronis Backup deployments to address actively exploited CISA KEV entries added this week.
4. Upgrade Dell Secure Connect Gateway to version 5.38.00.00 or later to remediate hardcoded credential and access restriction vulnerabilities (CVE-2026-143889, CVE-2026-143892).
5. Establish a continuous monitoring process to cross-reference all 305 high-severity CVEs against the CISA KEV catalog weekly and prioritize remediation accordingly.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2020-37294 | 7.5 | 2026-12-22 | libparistraceroute 0.93 before 0.94 contains a stack-based buffer overflow in whois_query() in whois.c that lets attacke |
| CVE-2026-143889 | 7.4 | 2026-12-22 | Dell Secure Connect Gateway (SCG) 5.0 Application versions prior to 5.38.00.00 and Appliance versions prior to 5.38.00.1 |
| CVE-2026-143892 | 7.1 | 2026-12-22 | Dell Secure Connect Gateway (SCG) 5.0 Application versions prior to 5.38.00.00 and Appliance versions prior to 5.38.00.1 |
| CVE-2026-156546 | 9.9 | 2026-12-22 | A flaw was found in the OpenStack meta-operator. The operator reconciles its namespaced OpenStack custom resource from a |
| CVE-2026-156910 | 9.9 | 2026-12-22 | A vulnerability has been found in Edimax IC-5150W, IC-5160GC, IC-7113W and IC-3140W up to 3.10. This affects an unknown  |
| CVE-2026-156911 | 10.0 | 2026-12-22 | A vulnerability was found in Edimax BR-6428nS 1.16. This impacts the function formUpload of the file /bin/webs of the co |
| CVE-2026-156912 | 10.0 | 2026-12-22 | A vulnerability was determined in Edimax BR-6428NS 1.16. Affected is the function formUploadConfig of the file /bin/webs |
| CVE-2026-157213 | 8.1 | 2026-12-22 | Impact:

@fastify/jwt lets the verification key be a function that accepts a Node style callback or returns a promise, w |
| CVE-2026-157894 | 7.4 | 2026-12-22 | Cypht before 2.15.0 contains an improper certificate validation vulnerability because Hm_SMTP, Hm_IMAP and Hm_Discover_S |
| CVE-2026-157897 | 7.6 | 2026-12-22 | SeaDoc sdoc-server through 3.0.11 contains a prototype pollution vulnerability in applyOperations() that allows authenti |
| CVE-2026-157907 | 8.1 | 2026-12-22 | PiGallery2 3.5.2 before 4.0.0 contains an improper authentication vulnerability in OIDCAuthService that maps OIDC logins |
| CVE-2026-157911 | 7.5 | 2026-12-22 | WorkAdventure before 1.36.0 contains a path traversal vulnerability in the map-storage proxyFiles() handler that allows  |
| CVE-2026-157914 | 9.8 | 2026-12-22 | Lucee before 5.4.4.22 and 6.0 before 6.0.1.1 contains a missing authentication vulnerability in the Admin.cfc invoke() m |
| CVE-2026-157915 | 8.2 | 2026-12-22 | Ikaros 1.2.1 before 1.2.7 contains a missing authentication vulnerability in the Subsonic-compatible /rest/** API becaus |
| CVE-2026-157917 | 8.2 | 2026-12-22 | OpenJPEG through 2.5.4 contains an integer underflow in the OpenJPIP server's aux_streaming() function that allows remot |
| CVE-2026-157918 | 7.5 | 2026-12-22 | OpenJPEG through 2.5.4 contains a NULL pointer dereference vulnerability in the OpenJPIP server's recv_ack() function th |
| CVE-2026-157932 | 7.5 | 2026-12-22 | libparistraceroute 0.93 before 0.94 contains a stack-based buffer overflow in whois_callback_find_server() that copies W |
| CVE-2026-157933 | 9.1 | 2026-12-22 | Hanko before 3.1.0 contains an improper authentication vulnerability in LinkAccount() that skips the email verification  |
| CVE-2026-116655 | 8.8 | 2026-12-22 | Tanium addressed a use-after-free vulnerability in Enforce Client Extension. |
| CVE-2026-131799 | 7.7 | 2026-12-22 | Tanium addressed an improper input validation vulnerability in Threat Response. |
| CVE-2026-140259 | 8.8 | 2026-12-22 | Tanium addressed an improper input validation vulnerability in Automate. |
| CVE-2026-140307 | 8.1 | 2026-12-22 | Tanium addressed an improper access controls vulnerability in Patch. |
| CVE-2026-143896 | 7.4 | 2026-12-22 | Dell Secure Connect Gateway (SCG) 5.0 Application versions prior to 5.38.00.00 and Appliance versions prior to 5.38.00.1 |
| CVE-2026-143897 | 7.4 | 2026-12-22 | Dell Secure Connect Gateway (SCG) 5.0 Appliance, versions prior to 5.38.00.14, contains an Improper Restriction of Exces |
| CVE-2026-144297 | 8.8 | 2026-12-22 | CWE-470: Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection') in Progress Sitefinity versi |
| CVE-2026-155241 | 8.1 | 2026-12-22 | Tanium addressed an arbitrary file deletion vulnerability in Comply. |
| CVE-2026-155264 | 8.8 | 2026-12-22 | Tanium addressed an unauthorized code execution vulnerability in Reveal. |
| CVE-2026-155270 | 7.1 | 2026-12-22 | Tanium addressed an improper access controls vulnerability in Enforce. |
| CVE-2026-155402 | 7.6 | 2026-12-22 | Tanium addressed an improper access controls vulnerability in Tanium Server. |
| CVE-2026-155820 | 8.8 | 2026-12-22 | StudERP 17.1.1 contains an unrestricted file upload vulnerability in the photo field of the guru/profile/update teacher  |
| CVE-2026-155877 | 7.8 | 2026-12-22 | Tanium addressed an improper input validation vulnerability and a time-of-check time-of-use race condition vulnerability |
| CVE-2026-156913 | 7.5 | 2026-12-22 | A vulnerability was identified in Edimax BR-6428nS 1.16. Affected by this vulnerability is the function setWAN of the fi |
| CVE-2026-156914 | 7.5 | 2026-12-22 | A weakness has been identified in Edimax BR-6428nS 1.16. This affects the function formUploadConfig of the file /goform/ |
| CVE-2026-157061 | 7.3 | 2026-12-22 | A vulnerability was identified in Domoticz up to 2026.3. This affects the function GetJSonPage of the file main/WebServe |
| CVE-2026-157062 | 7.3 | 2026-12-22 | A weakness has been identified in claude-did-this MCPControl 0.2.0. Affected is the function createHttpServer of the fil |
| CVE-2026-157961 | 8.4 | 2026-12-22 | MSI Center 2.0.74.0 contains a local privilege escalation vulnerability through the MSI.CentralServer.exe system service |
| CVE-2026-7369 | 8.8 | 2026-12-22 | PHP HR 13.7.9 contains an unrestricted file upload vulnerability in the profile_picture field of the team/edit_submit/{i |
| CVE-2026-102651 | 8.2 | 2026-12-22 | DelphiMVCFramework is an open-source framework for building RESTful services, JSON-RPC APIs, web applications and MCP se |
| CVE-2026-102659 | 10.0 | 2026-12-22 | Pheditor is a single-file editor and file manager written in PHP. In versions 2.0.1 and earlier, Pheditor's forced passw |
| CVE-2026-111523 | 7.4 | 2026-12-22 | Dell iDRAC Service Module (iSM), versions prior to 6.2.0.0, contains a Heap-based Buffer Overflow vulnerability. An unau |
| CVE-2026-116450 | 7.7 | 2026-12-22 | Dell iDRAC Service Module (iSM), versions prior to 6.2.0.0, contains an Improper Limitation of a Pathname to a Restricte |
| CVE-2026-121278 | 9.9 | 2026-12-22 | Adobe Experience Manager is affected by an Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal' |
| CVE-2026-127107 | 9.8 | 2026-12-22 | Improper isolation or compartmentalization, Improper neutralization of special elements used in an expression language s |
| CVE-2026-135104 | 9.8 | 2026-12-22 | Improper neutralization of special elements used in a Cypher query vulnerability in Apache Syncope with Neo4j persistenc |
| CVE-2026-135903 | 8.8 | 2026-12-22 | Improper Privilege Management vulnerability in Apache Syncope.



Self-update endpoint allows any authenticated user to  |
| CVE-2026-136896 | 8.8 | 2026-12-22 | Improper preservation of permissions vulnerability in Apache Syncope.



The Apache Syncope JWT authentication system ma |
| CVE-2026-140227 | 7.8 | 2026-12-22 | Photoshop Desktop is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in t |
| CVE-2026-140228 | 7.8 | 2026-12-22 | Photoshop Desktop is affected by a Stack-based Buffer Overflow vulnerability that could result in arbitrary code executi |
| CVE-2026-141352 | 7.5 | 2026-12-22 | Use of hard-coded cryptographic key vulnerability in Apache Syncope.



An administrator with adequate entitlements coul |
| CVE-2026-143863 | 9.1 | 2026-12-22 | Incorrect Authorization vulnerability in Apache Syncope.



It was found that, when updating a client application, Synco |
| CVE-2026-143950 | 7.2 | 2026-12-22 | Incorrect Authorization vulnerability in Apache Syncope.



A delegated administrator whose authority is limited to one  |
| CVE-2026-152139 | 9.1 | 2026-12-22 | Improper verification of cryptographic signature vulnerability in Apache Syncope.



Apache Syncope's MSEntraJWTSSOProvi |
| CVE-2026-152296 | 7.2 | 2026-12-22 | Incorrect Authorization vulnerability in Apache Syncope.



A delegated administrator with adequate entitlements for a g |
| CVE-2026-154895 | 9.1 | 2026-12-22 | Authorization bypass through User-Controlled key vulnerability in Apache Syncope.



A delegated administrator with adeq |
| CVE-2026-155101 | 9.8 | 2026-12-22 | A Unicode case-handling mismatch in the password reset feature of MongoDB Ops Manager lets an unauthenticated party, on  |
| CVE-2026-155942 | 8.1 | 2026-12-22 | A flaw was found in kuadrant-operator. Improper role aggregation rules within the Operator Lifecycle Manager (OLM) grant |
| CVE-2026-156446 | 7.6 | 2026-12-22 | The USB HID interface of Yealink PA20 lacks complete input parameter validation. An actor with USB host-side access may  |
| CVE-2026-156447 | 9.6 | 2026-12-22 | The file transfer service of Yealink Devices does not enforce path scope restrictions. An actor with valid credentials m |
| CVE-2026-156448 | 8.8 | 2026-12-22 | The devctlserver service of Yealink MeetingBar A40 performs insufficient validation and escaping on request content. If  |
| CVE-2026-156449 | 7.6 | 2026-12-22 | The USB HID firmware update mechanism of Yealink VCM36-W lacks firmware digital signature verification. An actor with ph |
| CVE-2026-157075 | 7.5 | 2026-12-22 | A vulnerability has been found in Mercury MAX1500G 1.0_1.0.3_Build_20240624_Rel.41062. This vulnerability affects unknow |
| CVE-2026-119015 | 9.9 | 2026-12-22 | Adobe Experience Manager Forms is affected by an Improper Control of Generation of Code ('Code Injection') vulnerability |
| CVE-2026-119016 | 9.9 | 2026-12-22 | Adobe Experience Manager Forms is affected by a Deserialization of Untrusted Data vulnerability that could result in arb |
| CVE-2026-132867 | 7.7 | 2026-12-22 | Adobe Experience Manager Forms is affected by an Improper Limitation of a Pathname to a Restricted Directory ('Path Trav |
| CVE-2026-156255 | 9.9 | 2026-12-22 | A security vulnerability has been detected in Linksys Velop LN1100 1.0.9.216616. This impacts an unknown function of the |
| CVE-2026-156272 | 7.3 | 2026-12-22 | A flaw has been found in SparkShop up to 1.1.13. Impacted is the function getJWT of the file sparkshop/app/common.php of |
| CVE-2026-156337 | 9.1 | 2026-12-22 | A flaw has been found in TOTOLINK A950RG 4.1.2cu.5268_B20221104. The impacted element is the function setWiFiRepeaterCon |
| CVE-2026-156340 | 9.1 | 2026-12-22 | A vulnerability was determined in TOTOLINK A950RG up to 4.1.2cu.5268_B20221104. Affected is the function setWiFiWdsAddCo |
| CVE-2026-157079 | 7.3 | 2026-12-22 | A security flaw has been discovered in Weaver Network e-cology 9.0.0/9.00.2112.03.220528. The impacted element is the fu |
| CVE-2026-71358 | 8.6 | 2026-12-22 | Adobe Experience Manager Forms is affected by a Server-Side Request Forgery (SSRF) vulnerability that could result in pr |
| CVE-2026-157088 | 8.8 | 2026-12-22 | A vulnerability was determined in Four-Faith F2A16 V4. This vulnerability affects unknown code of the component Serial A |
| CVE-2026-157089 | 10.0 | 2026-12-22 | A vulnerability was identified in Four-Faith F-NR100 2.0. This issue affects some unknown processing. Such manipulation  |
| CVE-2026-158040 | 9.8 | 2026-12-22 | Inclusion of functionality from an untrusted control sphere in the model loading component in Amazon Deep Java Library b |
| CVE-2026-158189 | 9.9 | 2026-12-22 | Source review identified potential privilege escalation during Multicluster Global Hub initialization. A tenant-created  |
| CVE-2026-71496 | 8.1 | 2026-12-22 | Poweradmin is a web-based DNS administration tool for PowerDNS server. In affected versions across release lines (from 3 |
| CVE-2026-77208 | 8.8 | 2026-12-22 | Flowable through 8.0.0 contains an insecure deserialization vulnerability in the process, case, and task variable REST e |
| CVE-2026-77209 | 8.8 | 2026-12-22 | Flowable through 8.0.0 contains a SQL injection vulnerability in the management table data REST endpoint that concatenat |
| CVE-2026-77229 | 8.1 | 2026-12-22 | Camunda 8.9.0 before 8.9.18 and 8.10.0-alpha4 through 8.10.0-alpha5 contain an insecure deserialization vulnerability in |
| CVE-2026-77231 | 7.1 | 2026-12-22 | Camunda 8.10.0 before 8.10.11, 8.11.0-alpha1, and 8.11.0-alpha2 contain an authorization bypass vulnerability in job str |
| CVE-2026-77319 | 8.1 | 2026-12-22 | Poweradmin is a web-based DNS administration tool for PowerDNS server. In versions 4.1.0 to before 4.2.5 and from 4.3.0  |
| CVE-2026-102691 | 7.5 | 2026-12-22 | nfdump is a suite of tools for collecting, processing, and analyzing NetFlow, IPFIX, and sFlow data from network devices |
| CVE-2026-102694 | 7.5 | 2026-12-22 | nfdump is a suite of tools for collecting, processing, and analyzing NetFlow, IPFIX, and sFlow data from network devices |
| CVE-2026-102733 | 7.5 | 2026-12-22 | nfdump is a suite of tools for collecting, processing, and analyzing NetFlow, IPFIX, and sFlow data from network devices |
| CVE-2026-102738 | 10.0 | 2026-12-22 | NPMplus is a fork of Nginx Proxy Manager with expanded features. In versions 2025-12-29-b1 up to but not including 2026- |
| CVE-2026-102744 | 8.0 | 2026-12-22 | Tcpreplay is a suite of pcap tools for *NIX and Windows. In versions 4.5.4 and earlier, and version 4.6.0-beta1, when tc |
| CVE-2026-130388 | 7.1 | 2026-12-22 | A user with the Editor role who can edit a dashboard can move it into a folder they administer, gain Admin on it and gra |
| CVE-2026-130389 | 7.6 | 2026-12-22 | An attacker without a Grafana account can craft an Explore link that runs JavaScript in the browser session of any signe |
| CVE-2026-157092 | 7.3 | 2026-12-22 | A vulnerability was detected in ahknight httpsig up to 1.3.0. This affects the function HeaderVerifier.__init__ of the f |
| CVE-2026-157109 | 7.3 | 2026-12-22 | A vulnerability was determined in Ausland Consultoria & Informática GoldWay ERP 1.0.0. Affected by this issue is some un |
| CVE-2026-158192 | 9.9 | 2026-12-22 | Source review identified potential unauthenticated cross-namespace access through Agent Sandbox's router. In the reviewe |
| CVE-2026-102743 | 7.8 | 2026-12-22 | Tcpreplay is a suite of pcap tools for *NIX and Windows. In versions 4.5.4 and earlier, and version 4.6.0-beta1, the Fra |
| CVE-2026-102746 | 8.4 | 2026-12-22 | Tcpreplay is a suite of pcap tools for *NIX and Windows. In versions 4.5.4 and earlier, and version 4.6.0-beta1, the Fra |
| CVE-2026-146670 | 9.8 | 2026-12-22 | Missing authentication in the WebAuthn/FIDO2 REST API of Evidian Web Access Manager (WAM) in both on-premise and SaaS de |
| CVE-2026-155827 | 7.2 | 2026-12-22 | Dolibarr ERP/CRM 23.0.2 prior to 24.0.5 contains an authenticated remote code execution vulnerability in the dol_eval_st |
| CVE-2026-157110 | 7.3 | 2026-12-22 | A vulnerability was identified in Ausland Consultoria & Informática GoldWay ERP 1.0.0. This affects an unknown part of t |
| CVE-2026-156609 | 8.8 | 2026-12-22 | A missing authorization issue was discovered in Elastic Cloud Enterprise that could lead to privilege escalation. An att |
| CVE-2026-156665 | 7.4 | 2026-12-22 | An improper neutralization of input vulnerability was discovered in Kibana Agent Builder. An attacker who can place spec |
| CVE-2026-156814 | 7.1 | 2026-12-22 | An issue was discovered in Kibana where a product API endpoint does not consistently apply validation rules when updatin |
| CVE-2026-157164 | 9.1 | 2026-12-22 | A vulnerability was found in usmannasir cyberpanel up to 1.9.1. Affected by this issue is the function leaveSwarm of the |
| CVE-2026-157165 | 7.3 | 2026-12-22 | A vulnerability was determined in CodehubX Gas Connection Booking up to 4a8339bd5dae8427cbb159424ce593f7ec3ba2b7. This a |
| CVE-2026-158232 | 8.8 | 2026-12-22 | Dawarich before 1.26.0 contains an insecure deserialization vulnerability that allows authenticated users to instantiate |
| CVE-2026-158234 | 7.5 | 2026-12-22 | Flowise 3.1.0 through 3.1.4 contains an information disclosure vulnerability in sanitizeFlowDataForPublicEndpoint() that |
| CVE-2026-158236 | 7.1 | 2026-12-22 | Dolibarr before 24.0.5 contains a missing authorization vulnerability in htdocs/core/actions_massactions.inc.php that al |
| CVE-2026-158237 | 7.1 | 2026-12-22 | RMQTT through 0.24.0 contains an authorization bypass vulnerability that allows authenticated attackers to hijack other  |
| CVE-2026-158238 | 8.8 | 2026-12-22 | mirror-leech-telegram-bot before commit bdbf0d0 contains an eval injection vulnerability in YtDlp.new_event() in bot/mod |
| CVE-2026-158241 | 8.1 | 2026-12-22 | Alerta 6.0.0 before 9.1.2 contains a weak password recovery vulnerability that allows unauthenticated attackers to poiso |
| CVE-2026-158243 | 9.8 | 2026-12-22 | Kodbox before 1.71.04 contains an authentication bypass vulnerability in KodSSO::checkToken() that allows unauthenticate |
| CVE-2026-158247 | 8.2 | 2026-12-22 | OpenDeepWiki before 2.0.7 contains a missing authorization vulnerability in RepositoryDocsService and RepositoryService  |
| CVE-2026-158251 | 9.1 | 2026-12-22 | Proxmox VE libpve-network-api-perl before 1.6.16 contains an OS command injection vulnerability that allows SDN administ |
| CVE-2026-158252 | 7.5 | 2026-12-22 | Inscriptis before 2.9.0 contains an uncontrolled resource consumption vulnerability in Canvas.open_block() and Canvas.cl |
| CVE-2026-158253 | 7.5 | 2026-12-22 | Inscriptis before 2.8.0 contains an uncontrolled resource consumption vulnerability in Prefix.register_prefix() that sum |
| CVE-2026-158255 | 7.1 | 2026-12-22 | PDM 2.10.0 before 2.30.0 contains an improper link resolution vulnerability in Backend._ensure_clean() that deletes cont |
| CVE-2026-158256 | 8.8 | 2026-12-22 | Tidewave for Rails 0.2.0 before 0.9.2 contains an insecure default configuration that sets allow_remote_access to true,  |
| CVE-2026-158257 | 7.5 | 2026-12-22 | Community Store for Concrete CMS before 2.8.2 contains an improper input validation vulnerability in Cart::add() that al |
| CVE-2026-158264 | 7.8 | 2026-12-22 | cdrkit through 1.1.11 contains a global buffer overflow vulnerability in the parse_rr() function of isoinfo that allows  |
| CVE-2026-158267 | 7.8 | 2026-12-22 | Cdrkit through 1.1.11 contains a global buffer overflow vulnerability in the parse_rr() function of isoinfo that allows  |
| CVE-2026-158269 | 7.5 | 2026-12-22 | cdrkit through 1.1.11 contains a heap buffer overflow vulnerability in the process_cddb_titles() function of icedax that |
| CVE-2026-158270 | 7.4 | 2026-12-22 | rConfig Core 8.0.0 before 8.3.9 contains an improper certificate validation vulnerability in SocialiteController::redire |
| CVE-2026-158271 | 9.3 | 2026-12-22 | rConfig Core 8.0.0 before 8.3.10 and rConfig Pro 8.0.0 before 8.5.1 contain a cross-site scripting vulnerability via cli |
| CVE-2026-158273 | 7.5 | 2026-12-22 | serverless-aws-static-file-handler before 5.0.4 contains a path traversal vulnerability in StaticFileHandler.get() that  |
| CVE-2026-158276 | 7.5 | 2026-12-22 | Tunarr before 2026.12.1 contains a path traversal vulnerability in extractLocalUploadFilename() and deleteIfLocalAndClea |
| CVE-2026-158278 | 9.3 | 2026-12-22 | Outstatic 1.5.0-canary.0 before 2.2.6 contains a cross-site scripting vulnerability in the /api/outstatic/media/* route  |
| CVE-2026-158282 | 7.5 | 2026-12-22 | OverblogGraphQLBundle before 1.11.0 contains an incorrect authorization vulnerability in AccessResolver::processFilter() |
| CVE-2026-158288 | 7.5 | 2026-12-22 | graphql-docs 6.0.0 before 6.0.1 contains a path traversal vulnerability in GraphQLDocs::App#serve_asset that allows unau |
| CVE-2026-158289 | 7.8 | 2026-12-22 | LUNAR before commit a9ef88c contains a code injection vulnerability in nuttered_eval() in src/cif2lmp.py that passes CIF |
| CVE-2026-158290 | 7.3 | 2026-12-22 | SeldomQA lounger before 1.8.1 contains an insecure deserialization vulnerability that allows local users to execute code |
| CVE-2026-158291 | 7.8 | 2026-12-22 | pydantic-avro before 0.13.1 contains a code injection vulnerability in the avro_to_pydantic code generator that allows a |
| CVE-2026-158292 | 7.8 | 2026-12-22 | jaxkineticmodel before 0.0.5 contains a code injection vulnerability in get_events_dictionary() that allows attackers to |
| CVE-2026-158293 | 7.8 | 2026-12-22 | deflacue before 2.1.1 contains an OS command injection vulnerability in Deflacue.sox_extract_audio() and Deflacue._proce |
| CVE-2026-158294 | 7.8 | 2026-12-22 | py_mesa_reader before 0.4.1 contains an eval injection vulnerability in MesaData.read_log_data() and read_model_data() t |
| CVE-2026-158295 | 7.8 | 2026-12-22 | biobb_common before 5.4.1 contains an OS command injection vulnerability in unzip_list() and unzip_top() that allows att |
| CVE-2026-158296 | 7.8 | 2026-12-22 | cardiac-geometries before 1.1.9 contains an eval injection vulnerability in populate_data(), Geometry.from_folder(), and |
| CVE-2026-158297 | 7.5 | 2026-12-22 | ampworks before 0.1.1 contains a code injection vulnerability in the dQdV GUI upload_data callback that passes the trigg |
| CVE-2026-158298 | 9.8 | 2026-12-22 | ovos-tts-plugin-cotovia before 0.5.1a1 contains an OS command injection vulnerability in CotoviaTTSPlugin.get_tts() that |
| CVE-2026-158299 | 7.5 | 2026-12-22 | DStarGateway 0.5 through 1.0 contains an uncaught exception vulnerability in CStringUtils::stringToPort() that allows re |
| CVE-2026-158327 | 7.5 | 2026-12-22 | SGLang before 1.0.1 contains a denial of service vulnerability in get_lm_head_pruned_lens() that ignores the prefill-onl |
| CVE-2026-158328 | 7.5 | 2026-12-22 | SGLang through 1.0.1 contains a denial of service vulnerability in ModelRunner._extend_forward_kwargs() that passes inpu |
| CVE-2026-158329 | 7.3 | 2026-12-22 | Mage AI through 0.9.81 contains a missing authentication vulnerability in event handlers in mage_ai/server/api/events.py |
| CVE-2026-157167 | 7.3 | 2026-12-23 | A security flaw has been discovered in WeEngine up to 2.9.13. This issue affects some unknown processing of the file web |
| CVE-2026-157169 | 7.3 | 2026-12-23 | A security vulnerability has been detected in WeEngine up to 1.7.7. The affected element is an unknown function of the f |
| CVE-2026-158314 | 7.5 | 2026-12-23 | Cube is a semantic layer for building data applications. Prior to versions 1.4.4, 1.6.70, and 1.7.11, when its PostgreSQ |
| CVE-2026-158315 | 8.1 | 2026-12-23 | Cube is a semantic layer for building data applications. The legacy SQL planner in versions prior to 1.4.5, 1.6.73, and  |
| CVE-2026-158335 | 8.8 | 2026-12-23 | Gravitee API Management before 4.10.35, 4.11.x before 4.11.32, 4.12.x before 4.12.26, and 4.13.x before 4.13.2 contains  |
| CVE-2026-158336 | 7.4 | 2026-12-23 | Twenty before 2.74.0 contains an improper authentication vulnerability in workspace invitation handling that allows unau |
| CVE-2026-158337 | 7.3 | 2026-12-23 | custom-merge through 1.0.0 contains a prototype pollution vulnerability in the merge() function of createMerger() that a |
| CVE-2026-158338 | 7.5 | 2026-12-23 | zip-a-folder 2.0.0 before 7.0.1 contains a path traversal vulnerability in collectGlobEntries() that allows attackers co |
| CVE-2026-158339 | 9.1 | 2026-12-23 | NASA F Prime 4.3.0 through 4.4.2 contains a path traversal vulnerability in the Svc::Ccsds::CfdpManager receive path tha |
| CVE-2026-157171 | 7.3 | 2026-12-23 | A flaw has been found in NASA CryptoLib up to 1.5.1. This affects the function Crypto_AOS_ProcessSecurity of the file sr |
| CVE-2026-157172 | 7.3 | 2026-12-23 | A vulnerability has been found in NASA CryptoLib up to 1.5.1. This impacts the function Crypto_TM_Do_Decrypt of the file |
| CVE-2026-118520 | 8.8 | 2026-12-23 | The Bookster – Appointment Booking Management System plugin for WordPress is vulnerable to Remote Code Execution in all  |
| CVE-2026-126702 | 7.2 | 2026-12-23 | The Advanced Spoiler plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment (shortcode `show |
| CVE-2026-144256 | 7.2 | 2026-12-23 | The AMP for WP – Accelerated Mobile Pages plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'com |
| CVE-2026-144396 | 7.2 | 2026-12-23 | The Breeze Cache plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment' parameter in all ve |
| CVE-2026-151954 | 7.2 | 2026-12-23 | The Subscriptions for WooCommerce – Membership & Recurring Billing plugin for WordPress is vulnerable to Stored Cross-Si |
| CVE-2026-158483 | 8.6 | 2026-12-23 | llama.cpp through b13656 contains a heap out-of-bounds read and write vulnerability in rpc_server::deserialize_tensor()  |
| CVE-2026-115511 | 7.5 | 2026-12-23 | The Pods – Custom Content Types and Fields plugin for WordPress is vulnerable to generic SQL Injection via the '_pods_id |
| CVE-2026-118069 | 7.2 | 2026-12-23 | The Schema & Structured Data for WP & AMP plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'sas |
| CVE-2026-128103 | 7.2 | 2026-12-23 | The Newsletters plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'firstname' parameter in all v |
| CVE-2026-129324 | 7.2 | 2026-12-23 | The OceanWP theme for WordPress is vulnerable to Stored DOM-Based Cross-Site Scripting via the 'post_content (a.mfp-inli |
| CVE-2026-131839 | 7.2 | 2026-12-23 | The WP EasyCart: Shopping Cart and eCommerce Store plugin for WordPress is vulnerable to Stored Cross-Site Scripting via |
| CVE-2026-133328 | 7.2 | 2026-12-23 | The WP QuickLaTeX plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment' parameter in all v |
| CVE-2026-136602 | 7.2 | 2026-12-23 | The GEO Plugin by Squirrly SEO plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment' param |
| CVE-2026-136940 | 7.5 | 2026-12-23 | The Newsletters plugin for WordPress is vulnerable to time-based SQL Injection via the 'fieldsconditions' parameter in a |
| CVE-2026-136948 | 7.2 | 2026-12-23 | The Texty – SMS Notification for WordPress, WooCommerce, Dokan and more plugin for WordPress is vulnerable to Stored Cro |
| CVE-2026-141366 | 7.2 | 2026-12-23 | The Dokan: AI Powered WooCommerce Multivendor Marketplace Solution – Build Your Own Amazon, eBay, Etsy plugin for WordPr |
| CVE-2026-141369 | 7.5 | 2026-12-23 | The Dr. Flex plugin for WordPress is vulnerable to generic SQL Injection via the 'URL path (WP_REST_Request::get_route() |
| CVE-2026-141427 | 7.2 | 2026-12-23 | The Gift Wrapper for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'note' parame |
| CVE-2026-147790 | 7.2 | 2026-12-23 | The Essential Addons for Elementor – Popular Elementor Templates & Widgets plugin for WordPress is vulnerable to Stored  |
| CVE-2026-149704 | 8.1 | 2026-12-23 | The Easy PayPal Events & Tickets plugin for WordPress is vulnerable to Cross-Site Request Forgery in all versions up to, |
| CVE-2026-149925 | 7.2 | 2026-12-23 | The GeoDirectory – WP Business Directory Plugin and Classified Listings Directory plugin for WordPress is vulnerable to  |
| CVE-2026-151676 | 7.2 | 2026-12-23 | The Events Manager – Calendar, Bookings, Tickets, Appointments and more! plugin for WordPress is vulnerable to Stored Cr |
| CVE-2026-151963 | 7.2 | 2026-12-23 | The Event Booking Manager for WooCommerce – Sell Tickets, Event Registration, RSVP & Event Calendar plugin for WordPress |
| CVE-2026-151991 | 7.5 | 2026-12-23 | The eCommerce Product Catalog plugin for WordPress is vulnerable to generic SQL Injection via the 'query_vars' parameter |
| CVE-2026-96569 | 7.2 | 2026-12-23 | The Pods – Custom Content Types and Fields plugin for WordPress is vulnerable to Stored Cross-Site Scripting via Comment |
| CVE-2026-97021 | 7.5 | 2026-12-23 | The Pods – Custom Content Types and Fields plugin for WordPress is vulnerable to time-based SQL Injection via the 'autho |
| CVE-2026-109451 | 8.8 | 2026-12-23 | The WP EasyCart: Shopping Cart and eCommerce Store plugin for WordPress is vulnerable to Privilege Escalation in all ver |
| CVE-2026-126718 | 8.1 | 2026-12-23 | The Tablesome Table – Contact Form DB – WPForms, CF7, Gravity, Forminator, Fluent plugin for WordPress is vulnerable to  |
| CVE-2026-141541 | 7.2 | 2026-12-23 | The ProfilePress – Paid Membership, Online Courses (LMS), Ecommerce, User Registration & Login Form, User Profile & Rest |
| CVE-2026-142460 | 7.2 | 2026-12-23 | The VikRentItems Flexible Rental Management System plugin for WordPress is vulnerable to Stored Cross-Site Scripting via |
| CVE-2026-144347 | 7.2 | 2026-12-23 | The Translate and boost SEO – Automatic AI translation – wpLingua plugin for WordPress is vulnerable to Stored DOM-Based |
| CVE-2026-146734 | 7.2 | 2026-12-23 | The VikRentCar Car Rental Management System plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'd |
| CVE-2026-147384 | 7.2 | 2026-12-23 | The ElementsKit Elementor Addons – Advanced Widgets & Templates Addons for Elementor plugin for WordPress is vulnerable  |
| CVE-2026-147727 | 8.1 | 2026-12-23 | The Modula Image Gallery – Photo Grid & Video Gallery plugin for WordPress is vulnerable to unauthorized file deletion i |
| CVE-2026-147759 | 8.1 | 2026-12-23 | The Post to Google My Business (Google Business Profile) plugin for WordPress is vulnerable to Missing Authorization in  |
| CVE-2026-147763 | 8.8 | 2026-12-23 | The GiveWP – Donation Plugin and Fundraising Platform plugin for WordPress is vulnerable to Privilege Escalation via Adm |
| CVE-2026-149718 | 8.1 | 2026-12-23 | The Activity Logs, User Activity Tracking, Multisite Activity Log from PublishPress plugin for WordPress is vulnerable t |
| CVE-2026-149806 | 7.5 | 2026-12-23 | The Activity Logs, User Activity Tracking, Multisite Activity Log from PublishPress plugin for WordPress is vulnerable t |
| CVE-2026-151988 | 7.5 | 2026-12-23 | The Essential Addons for Elementor – Popular Elementor Templates & Widgets plugin for WordPress is vulnerable to time-ba |
| CVE-2026-158145 | 9.9 | 2026-12-23 | A vulnerability was identified in Panabit Smart Application Gateway TANGr7p10. Affected by this vulnerability is an unkn |
| CVE-2026-139968 | 9.8 | 2026-12-23 | Movable Type contains a code injection vulnerability, which may allow a remote unauthenticated attacker to execute arbit |
| CVE-2026-144980 | 7.5 | 2026-12-23 | Movable Type contains an observable discrepancy vulnerability, which may allow a remote unauthenticated attacker to obta |
| CVE-2026-147719 | 7.2 | 2026-12-23 | The Product Option Kit – Product Options & Addons for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Sit |
| CVE-2026-154040 | 7.3 | 2026-12-23 | Movable Type contains a SQL injection vulnerability, which may allow a remote unauthenticated attacker to execute arbitr |
| CVE-2026-158149 | 7.5 | 2026-12-23 | A vulnerability has been found in Netcore POWER 8L 3.0.8.904. The affected element is the function plugin_update_status_ |
| CVE-2026-158150 | 7.5 | 2026-12-23 | A vulnerability was found in Netcore POWER 8L 3.0.8.904. The impacted element is the function plugin_local_debug_set_cgi |
| CVE-2026-158151 | 7.5 | 2026-12-23 | A vulnerability was determined in Netcore POWER 8L 3.0.8.904. This affects the function detect_connect_type/nc_uiname2if |
| CVE-2026-85039 | 7.2 | 2026-12-23 | The Massive Cryptocurrency Widgets \| Crypto Plugin plugin for WordPress is vulnerable to Stored Cross-Site Scripting via |
| CVE-2026-138762 | 7.5 | 2026-12-23 | Dell iDRAC Service Module (iSM), versions prior to 6.2.0.0, contains an Integer Overflow to Buffer Overflow vulnerabilit |
| CVE-2026-138763 | 7.5 | 2026-12-23 | Dell iDRAC Service Module (iSM), versions prior to 6.2.0.0, contains an Integer Overflow to Buffer Overflow vulnerabilit |
| CVE-2026-144413 | 9.1 | 2026-12-23 | The WooCommerce Multiple Email Recipients plugin for WordPress is vulnerable to Privilege Escalation via Account Takeove |
| CVE-2026-158501 | 7.4 | 2026-12-23 | A flaw was found in xerial snappy-java. The BitShuffle.unshuffle(ByteBuffer shuffled, BitShuffleType type, ByteBuffer ou |
| CVE-2026-15504 | 8.8 | 2026-12-23 | The Challan Pro plugin for WordPress is vulnerable to Arbitrary File Upload in all versions up to, and including, 5.0.1  |
| CVE-2026-82167 | 7.4 | 2026-12-23 | Dell iDRAC Service Module (iSM), versions prior to 6.2.0.0, contains an Out-of-bounds Write vulnerability. An unauthenti |
| CVE-2026-138757 | 7.5 | 2026-12-23 | Dell iDRAC Service Module (iSM), versions prior to 6.2.0.0, contains an Integer Overflow to Buffer Overflow vulnerabilit |
| CVE-2026-138759 | 7.5 | 2026-12-23 | Dell iDRAC Service Module (iSM), versions prior to 6.2.0.0, contains an Integer Overflow to Buffer Overflow vulnerabilit |
| CVE-2026-138761 | 7.5 | 2026-12-23 | Dell iDRAC Service Module (iSM), versions prior to 6.2.0.0, contains an Integer Overflow to Buffer Overflow vulnerabilit |
| CVE-2026-157120 | 7.5 | 2026-12-23 | EFence developed by Thinking Software Technology has a Missing Authentication vulnerability, allowing unauthenticated re |
| CVE-2026-157121 | 9.8 | 2026-12-23 | EFence developed by Thinking Software Technology has a SQL Injection vulnerability, allowing unauthenticated remote atta |
| CVE-2026-157122 | 9.8 | 2026-12-23 | EFence developed by Thinking Software Technology has a SQL Injection vulnerability, allowing unauthenticated remote atta |
| CVE-2026-132852 | 7.5 | 2026-12-23 | Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability in Yordam Bilişim Teknoloji |
| CVE-2026-133008 | 9.8 | 2026-12-23 | Unrestricted upload of file with dangerous type vulnerability in Yordam Bilişim Teknoloji Dan. Eğit. Ve Elekt. Sist. San |
| CVE-2026-133614 | 8.2 | 2026-12-23 | Missing authentication for critical function vulnerability in Yordam Bilişim Teknoloji Dan. Eğit. Ve Elekt. Sist. San. T |
| CVE-2026-158644 | 7.5 | 2026-12-23 | Crypto++ through 8.9.0 does not check that the x coordinate of a compressed point decoded by EC2N::DecodePoint (ec2n.cpp |
| CVE-2026-158531 | 7.3 | 2026-12-23 | A vulnerability has been found in eosphoros-ai DB-GPT up to 0.8.3. Affected by this vulnerability is the function db_con |
| CVE-2026-158532 | 7.3 | 2026-12-23 | A vulnerability was determined in eosphoros-ai DB-GPT up to 0.8.3. This affects an unknown part of the file packages/dbg |
| CVE-2026-158714 | 8.8 | 2026-12-23 | Magic before 24.5.15 contains an incorrect authorization vulnerability in the Hyperlambda sandbox whitelist that allows  |
| CVE-2026-158720 | 7.5 | 2026-12-23 | valkey-search 1.1.0 through 1.3.0 contains an uncontrolled recursion vulnerability in src/expr/expr.cc that allows clien |
| CVE-2026-148811 | 8.8 | 2026-12-23 | Cross-Site Request Forgery (CSRF) vulnerability in Apselo Authorsy authorsy allows Cross Site Request Forgery.This issue |
| CVE-2026-152343 | 7.1 | 2026-12-23 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Serhii Pasyuk Gmed |
| CVE-2026-152476 | 7.1 | 2026-12-23 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Datasolution Colis |
| CVE-2026-152492 | 8.8 | 2026-12-23 | Cross-Site Request Forgery (CSRF) vulnerability in Aethonic Poptics poptics allows Cross Site Request Forgery.This issue |
| CVE-2026-152493 | 8.8 | 2026-12-23 | Cross-Site Request Forgery (CSRF) vulnerability in axew3.com WP w3all phpBB wp-w3all-phpbb-integration allows Cross Site |
| CVE-2026-152505 | 7.1 | 2026-12-23 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in grooni Groovy Menu |
| CVE-2026-152508 | 7.1 | 2026-12-23 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Ashan Perera Event |
| CVE-2026-152518 | 8.8 | 2026-12-23 | Cross-Site Request Forgery (CSRF) vulnerability in wpWax FormGent formgent allows Cross Site Request Forgery.This issue  |
| CVE-2026-152537 | 7.1 | 2026-12-23 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in ConversLabs WPSubs |
| CVE-2026-155801 | 7.8 | 2026-12-23 | A flaw was found in Emacs. When opening a spreadsheet in Simple Emacs Spreadsheet (SES) mode, non-standard cell names ar |
| CVE-2026-158193 | 7.1 | 2026-12-23 | Source review identified potential management-credential disclosure in Hawtio Operator. The controller can generate a Jo |
| CVE-2026-158533 | 9.9 | 2026-12-23 | A vulnerability was identified in TOTOLINK N350RT 9.3.5u.6466_B20250825. This vulnerability affects the function setPass |
| CVE-2026-158716 | 8.8 | 2026-12-23 | D-Link DIR-819 firmware 1.06B05 through 1.06B06 contains an OS command injection vulnerability in /cgi-bin/webupg where  |
| CVE-2026-158774 | 8.8 | 2026-12-23 | D-Link DIR-819 firmware 1.06B05 through 1.06B06 contains a missing authentication vulnerability in the /start_telnet end |
| CVE-2026-158779 | 9.8 | 2026-12-23 | Smart Gateways Smart Meter Gateway firmware through 2026120201 contains a default credentials vulnerability that allows  |
| CVE-2026-10614 | 7.8 | 2026-12-23 | huggingface/transformers v5.9.0 contains a vulnerability in the `compressed-tensors` quantization configuration. Specifi |
| CVE-2026-12498 | 7.1 | 2026-12-23 | A vulnerability in huggingface/transformers versions prior to 5.10.1 allows for path traversal in the BarkProcessor comp |
| CVE-2026-12499 | 7.8 | 2026-12-23 | In huggingface/transformers versions prior to 5.12.0, a vulnerability in the `generate()` function allows arbitrary code |
| CVE-2026-12637 | 7.5 | 2026-12-23 | A Regular Expression Denial of Service (ReDoS) vulnerability exists in the TextTilingTokenizer component of nltk version |
| CVE-2026-12641 | 7.0 | 2026-12-23 | A vulnerability in NLTK version 3.10.0 allows for remote code execution due to the way the MaltParser component handles  |
| CVE-2026-12674 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 contains a vulnerability in its downloader module where a lexical containment check fails to res |
| CVE-2026-12675 | 7.0 | 2026-12-23 | NLTK version 3.10.0-rc1 contains a vulnerability in the ReppTokenizer module where an untrusted search path is used to e |
| CVE-2026-12676 | 7.0 | 2026-12-23 | A vulnerability in NLTK version 3.10.0-rc1 allows for arbitrary code execution due to an untrusted search path in the We |
| CVE-2026-12677 | 7.0 | 2026-12-23 | A vulnerability in the NLTK library, version 3.10.0-rc1, allows for arbitrary native code execution due to an untrusted  |
| CVE-2026-12678 | 7.0 | 2026-12-23 | A vulnerability in NLTK version 3.10.0-rc1 allows arbitrary native code execution when the Boxer module is configured wi |
| CVE-2026-12829 | 7.5 | 2026-12-23 | A vulnerability in the VADER sentiment analyzer of nltk/nltk version 3.10.0-rc1 allows for a remote denial of service (D |
| CVE-2026-12830 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 is vulnerable to a Denial of Service (DoS) attack due to an inefficient algorithmic complexity i |
| CVE-2026-12833 | 7.5 | 2026-12-23 | NLTK versions up to 3.10.0-rc1 are vulnerable to a Regular Expression Denial of Service (ReDoS) in the CCG lexicon parse |
| CVE-2026-12836 | 7.5 | 2026-12-23 | NLTK versions up to 3.10.0-rc1 are vulnerable to an exponential Regular Expression Denial of Service (ReDoS) in the XMLC |
| CVE-2026-12837 | 7.5 | 2026-12-23 | A vulnerability in the alignment type parsing of word-alignment strings in the GIZA interchange format in nltk/nltk vers |
| CVE-2026-12838 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 is vulnerable to a quadratic-memory denial-of-service (DoS) in the `edit_distance` function. The |
| CVE-2026-12839 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 contains a vulnerability in the ConfusionMatrix type where a short input sequence with all-disti |
| CVE-2026-12840 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 is vulnerable to a denial-of-service (DoS) attack due to inefficient algorithmic complexity in i |
| CVE-2026-12861 | 7.5 | 2026-12-23 | In NLTK version 3.10.0-rc1, the `everygrams` utility in the `nltk.util` module is vulnerable to a denial of service due  |
| CVE-2026-12870 | 7.5 | 2026-12-23 | A vulnerability in the `phrase_extraction` function of NLTK versions up to 3.10.0-rc1 allows for a denial of service (Do |
| CVE-2026-12871 | 7.0 | 2026-12-23 | A vulnerability in the `data.retrieve` function of nltk/nltk version 3.10.0-rc1 allows an attacker to bypass the file-ac |
| CVE-2026-12873 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 is vulnerable to a quadratic time and memory Denial of Service (DoS) in the `resolve_anaphora` f |
| CVE-2026-12886 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 is vulnerable to uncontrolled resource consumption in its ChartParser and its subclasses. When p |
| CVE-2026-12928 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 contains a vulnerability in the NgramCounter component where memory allocation is unbounded duri |
| CVE-2026-12929 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 contains a vulnerability in the METEOR scoring implementation. The word aligner compares every h |
| CVE-2026-13123 | 8.8 | 2026-12-23 | In keras 3.15.0, the functions keras.utils.get_file with extract=True and keras.utils.extract_archive are vulnerable to  |
| CVE-2026-13263 | 7.0 | 2026-12-23 | In keras-team/keras version 3.15.0, the dataset loaders `keras.datasets.imdb.load_data` and `keras.datasets.reuters.load |
| CVE-2026-14284 | 9.8 | 2026-12-23 | A vulnerability in keras-team/keras versions prior to 3.12.3 and 3.15.0 allows for arbitrary code execution when deseria |
| CVE-2026-14576 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 contains a vulnerability in its first-order theorem provers, specifically in the `prove` method  |
| CVE-2026-14577 | 7.5 | 2026-12-23 | A vulnerability in the phonetic alignment function of nltk/nltk version 3.10.0-rc1 allows for a denial of service (DoS)  |
| CVE-2026-14578 | 7.5 | 2026-12-23 | A vulnerability in NLTK version 3.10.0-rc1 allows a denial of service (DoS) condition in the CHILDESCorpusReader.convert |
| CVE-2026-14579 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 is vulnerable to a Denial of Service (DoS) issue in its CoNLL and CMUdict corpus readers. These  |
| CVE-2026-14588 | 7.5 | 2026-12-23 | In NLTK version 3.10.0-rc1, the LEPOR word aligner contains two vulnerabilities. First, an uncaught error occurs when a  |
| CVE-2026-14589 | 7.5 | 2026-12-23 | In nltk/nltk version 3.10.0-rc1, the PropBank instance parser fails to validate the sentence-number and word-number fiel |
| CVE-2026-14590 | 7.5 | 2026-12-23 | In nltk/nltk version 3.10.0-rc1, the NomBank instance parser fails to validate the sentence-number, word-number, and pre |
| CVE-2026-14591 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 contains a divide-by-zero vulnerability in the pk segmentation metric. When the window size is n |
| CVE-2026-14593 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 contains a vulnerability in its segmentation metrics, specifically in the window-difference and  |
| CVE-2026-14594 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 contains a vulnerability in the `Tree.un_chomsky_normal_form` method. The un-binarization proces |
| CVE-2026-14595 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 contains a vulnerability in the skip-gram generator where the number of skip-grams per window gr |
| CVE-2026-14597 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 contains a vulnerability in the Hungarian Snowball stemmer where an uncaught index error occurs  |
| CVE-2026-14598 | 7.5 | 2026-12-23 | A vulnerability in NLTK version 3.10.0-rc1 allows for a Regular Expression Denial of Service (ReDoS) attack in the `Text |
| CVE-2026-14599 | 7.5 | 2026-12-23 | A vulnerability in the `Expression.simplify` function of the semantic module in nltk/nltk version 3.10.0-rc1 allows for  |
| CVE-2026-158534 | 9.9 | 2026-12-23 | A security flaw has been discovered in TOTOLINK N350RT 9.3.5u.6466_B20250825. This issue affects the function getNtpCfg  |
| CVE-2026-158535 | 10.0 | 2026-12-23 | A weakness has been identified in TOTOLINK N350RT 9.3.5u.6466_B20250825/9.3.5u.6468_84ad6c0_B20250827. Impacted is an un |
| CVE-2026-158760 | 8.8 | 2026-12-23 | Improper Control of Filename for Include/Require Statement in PHP Program ('PHP Remote File Inclusion') vulnerability in |
| CVE-2026-15363 | 7.5 | 2026-12-23 | NLTK version 3.10.0-rc1 contains a vulnerability in its categorized Markdown corpus reader, specifically in the blockquo |
| CVE-2026-15364 | 7.5 | 2026-12-23 | NLTK versions up to 3.10.0-rc1 are affected by a vulnerability in the GDFA symmetrization routine for word alignments. T |
| CVE-2026-18339 | 7.5 | 2026-12-23 | A vulnerability in keras-team/keras version 3.14.1 allows an attacker to cause memory exhaustion in the KerasFileEditor  |
| CVE-2026-19235 | 9.8 | 2026-12-23 | Improper neutralization of special elements used in an SQL command ('SQL injection') vulnerability in Mysoft Dijital Dön |
| CVE-2026-158536 | 9.9 | 2026-12-23 | A security vulnerability has been detected in TOTOLINK N300RT V3.4.0-B20201026.2033/V3.4.0-B20250430.1049. The affected  |
| CVE-2026-158803 | 8.1 | 2026-12-23 | Gitolite 3.0 before 3.6.16 contains an improper path equivalence vulnerability in access() and sanity() in src/lib/Gitol |
| CVE-2026-158806 | 7.1 | 2026-12-23 | Windmill 1.733.1 before 1.899.0 contains a missing authorization vulnerability in the get_approval_info and resume_suspe |
| CVE-2026-158807 | 7.5 | 2026-12-23 | Outline before 1.14.0 contains an inefficient algorithmic complexity vulnerability in the Postgres search provider that  |
| CVE-2026-158812 | 7.8 | 2026-12-23 | mcp-workspace before 0.1.13 contains a path traversal vulnerability in normalize_path() that allows attackers to escape  |
| CVE-2026-158813 | 9.8 | 2026-12-23 | Milvus 2.6.16 before 2.6.25 and 3.0.0 before 3.0.3 contains a missing authentication vulnerability in HandleAlterConfig( |
| CVE-2026-158814 | 7.8 | 2026-12-23 | Colibri before 1.3.0 contains a heap out-of-bounds write vulnerability in the safetensors loader that allows attackers t |
| CVE-2026-158819 | 8.1 | 2026-12-23 | W (wcms) before 3.21.0 contains a missing authorization vulnerability in Controllerpage::upload() that allows unauthenti |
| CVE-2026-158821 | 7.5 | 2026-12-23 | web2Project before 5.0.0 contains an sql injection vulnerability in the do_user_aed.php sign-up handler that allows unau |
| CVE-2026-158825 | 8.8 | 2026-12-23 | TanStack devtools-vite through 0.8.8 contains a cross-site request forgery vulnerability in the ServerEventBus that acce |
| CVE-2026-158827 | 7.4 | 2026-12-23 | Komodo 2.0.0 before 2.4.0 contains an authentication bypass vulnerability that allows unauthenticated attackers to act a |
| CVE-2026-158876 | 7.5 | 2026-12-23 | Goccy go-json 0.10.0 before 0.12.0 contains a NULL pointer dereference vulnerability in the JSON Path Get methods in int |
| CVE-2026-158879 | 9.1 | 2026-12-23 | InsForge through 2.3.5 contains an authentication bypass vulnerability in findOrCreateThirdPartyUser() that links OAuth  |
| CVE-2026-158881 | 7.8 | 2026-12-23 | ngboost 0.5.10 before 0.7.0 contains a deserialization of untrusted data vulnerability in load_ngboost_model() in ngboos |
| CVE-2026-158883 | 8.7 | 2026-12-23 | Gravitee API Management through 4.9.42, 4.10.x before 4.10.48, 4.11.x before 4.11.45, 4.12.x before 4.12.39, 4.13.x befo |
| CVE-2026-158885 | 7.5 | 2026-12-23 | Osmocom libosmo-sigtran through 2.3.0 contains a denial of service vulnerability in xua_to_msg() that allocates a fixed  |
| CVE-2026-158886 | 7.5 | 2026-12-23 | Osmocom libosmocore 1.13.0 through 1.14.2 contains a NULL pointer dereference vulnerability in iofd_handle_segmented_rea |
| CVE-2026-158887 | 7.5 | 2026-12-23 | Osmocom libosmo-netif 1.4.0 through 1.8.0 contains a denial of service vulnerability in osmo_ipa_segmentation_cb() in sr |
| CVE-2026-158888 | 8.8 | 2026-12-23 | Mirage before 0.0.2 contains an origin validation error in its local daemon that allows remote attackers to access the d |
| CVE-2026-158889 | 7.5 | 2026-12-23 | Ruflo before 3.7.0-alpha.70 contains an improper signature verification vulnerability in PluginDiscoveryService where ve |
| CVE-2026-158891 | 8.8 | 2026-12-23 | Atlas before alpha-0.3.1 contains a cross-site scripting vulnerability in the reader view because sanitize_html in knowl |
| CVE-2026-158897 | 9.8 | 2026-12-23 | tick-stock-panel before 0.1.86 contains a code injection vulnerability that allows unauthenticated attackers to bypass s |
| CVE-2026-158901 | 8.8 | 2026-12-23 | DeepTutor through 1.7.7 contains a permissive CORS policy vulnerability that allows any origin with credentials when aut |
| CVE-2026-158902 | 7.1 | 2026-12-23 | Earendil-works Absurd through 0.5.1 contains a missing authentication vulnerability in the Habitat dashboard that allows |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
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

---

*Total entries in CISA KEV catalog: 1863*