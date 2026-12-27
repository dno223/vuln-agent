# Vulnerability Intelligence Report

**Date:** 2026-12-27  
**Generated:** 2026-12-27T15:04:42Z  

---

## Executive Summary

Our environment faces 77 high-severity CVEs, with 6 newly added CISA Known Exploited Vulnerabilities (KEVs) confirmed as actively exploited in the wild. Key risks include cross-site request forgery in Dozzle, server-side request forgery in APITable, path traversal vulnerabilities in multiple products, and default cryptographic key weaknesses in Sdcb Chats. The CISA KEV additions affecting Quantum CatDV, Six Apart Movable Type, and ServiceNow AI Platform demand immediate attention. While no monitored CVEs currently overlap with the KEV catalog, the volume and severity of open vulnerabilities represent significant organizational risk requiring prompt remediation action.

---

## Risk Narrative

The current threat landscape reflects a convergence of web application weaknesses, infrastructure misconfigurations, and actively exploited vulnerabilities. Six KEV catalog additions within seven days signal heightened attacker activity targeting enterprise tools including ServiceNow and media asset management platforms. Internally, vulnerabilities spanning CSRF, SSRF, path traversal, and cryptographic failures create multiple lateral movement and privilege escalation pathways. The absence of monitored CVE overlap with the KEV catalog is a temporary condition, not a signal of safety. As exploit code matures for newly disclosed CVEs, business disruption, data exfiltration, and regulatory exposure risks increase materially without swift remediation action.

---

## Prioritized Action Items

1. Immediately patch or isolate systems running Quantum CatDV, Six Apart Movable Type, and ServiceNow AI Platform to address actively exploited CISA KEV vulnerabilities by established deadlines.
2. Upgrade Dozzle to version 11.6.0 or later to remediate the CSRF and DNS rebinding vulnerabilities that allow unauthorized container access and webhook manipulation.
3. Update APITable to version 1.14.0-beta.1 or later to eliminate the server-side request forgery vulnerability that could expose internal network resources.
4. Rotate all cryptographic keys in Sdcb Chats and upgrade to version 1.17.1.811 or later to prevent unauthenticated attackers from forging signed file links.
5. Conduct a full audit of all 77 high-severity CVEs against your software inventory and establish a 30-day remediation sprint prioritized by CVSS score and exploitability.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-160078 | 7.3 | 2026-12-26 | A vulnerability was found in Lautaro Angelico WebEngine CMS up to 1.2.7. This vulnerability affects the function changeE |
| CVE-2026-160330 | 7.1 | 2026-12-26 | Halo before 2.27.2 contains a path traversal vulnerability in spec.template handling that allows post authors to render  |
| CVE-2026-160332 | 7.5 | 2026-12-26 | Dozzle before 11.6.0 fails to validate the Host header, allowing remote attackers to reach the container exec websocket  |
| CVE-2026-160333 | 8.3 | 2026-12-26 | Dozzle before 11.6.0 contains a cross-site request forgery vulnerability that allows remote attackers to create webhook  |
| CVE-2026-160390 | 7.7 | 2026-12-26 | APITable before 1.14.0-beta.1 contains a server-side request forgery vulnerability in the automation 'Send web request'  |
| CVE-2026-160391 | 7.1 | 2026-12-26 | asdf before 0.20.3 contains a path traversal vulnerability in toolversions.FormatForFS() that allows attackers to escape |
| CVE-2026-160392 | 7.5 | 2026-12-26 | Sdcb Chats before 1.17.1.811 contains a default cryptographic key vulnerability that allows unauthenticated attackers to |
| CVE-2026-160393 | 7.3 | 2026-12-26 | Sdcb Chats before 1.17.1.811 contains a stored cross-site scripting vulnerability in FileController.cs that allows authe |
| CVE-2026-160395 | 7.2 | 2026-12-26 | Cronicle through 0.9.150 contains an improper link resolution vulnerability in job log handling in lib/engine.js and lib |
| CVE-2026-160396 | 7.0 | 2026-12-26 | Charmbracelet Crush before 1.2.0 contains an argument injection vulnerability in the bash tool auto-approval logic in in |
| CVE-2026-160397 | 7.5 | 2026-12-26 | Expr before 1.18.2 contains an allocation of resources without limits vulnerability in the toJSON, string and flatten bu |
| CVE-2026-160412 | 8.3 | 2026-12-26 | Kan before 0.9.0 contains an authorization bypass vulnerability that allows workspace members to hijack other membership |
| CVE-2026-160413 | 8.1 | 2026-12-26 | Spug 4.0.0 through 4.1.2 contains a path traversal vulnerability in handle_data_upload() that allows authenticated users |
| CVE-2026-160414 | 9.1 | 2026-12-26 | OpenSign through 3.3.3 contains an authentication bypass vulnerability that allows unauthenticated attackers to log in a |
| CVE-2026-160415 | 9.8 | 2026-12-26 | Volumio before 4.264 contains an OS command injection vulnerability that allows unauthenticated attackers to invoke plug |
| CVE-2026-160417 | 7.4 | 2026-12-26 | xmlseclibs before 3.2.1 and 4.0.0 before 5.0.3 contains an improper signature verification vulnerability in XMLSecurityK |
| CVE-2026-160420 | 7.5 | 2026-12-26 | SoapyRemote before 0.5.5 contains an integer underflow vulnerability in the SoapyStreamEndpoint constructor that allows  |
| CVE-2026-160421 | 7.5 | 2026-12-26 | SoapyRemote before 0.5.5 contains a divide by zero vulnerability in the SoapyStreamEndpoint constructor that allows unau |
| CVE-2026-160136 | 7.3 | 2026-12-27 | A vulnerability was found in heshengtao super-agent-party up to 0.4.3. Affected by this issue is some unknown functional |
| CVE-2026-160145 | 7.3 | 2026-12-27 | A vulnerability has been found in doramart DoraCMS up to 1.1.1. This impacts the function updateOneByID of the file rout |
| CVE-2026-160445 | 8.2 | 2026-12-27 | Mouthful 1.1.1 through 1.2.0 contains an authentication bypass vulnerability in Router.Login() that ignores the disableP |
| CVE-2026-160446 | 7.5 | 2026-12-27 | L-Shop 1.0.0-beta2 contains an insufficient verification of data authenticity vulnerability that allows unauthenticated  |
| CVE-2026-160449 | 7.7 | 2026-12-27 | Portabase 1.38.0 before 1.39.3 contains an incorrect authorization vulnerability in restoreKeyFor() that allows organiza |
| CVE-2026-160147 | 7.3 | 2026-12-27 | A flaw has been found in ngzxing IntellectKindergarten_Managamenet_System up to e01c2d383d08e78a4b96a923d6e7952f16829210 |
| CVE-2026-160149 | 7.3 | 2026-12-27 | A vulnerability was found in Baiyuetribe kamiFaka up to 1.8. This affects an unknown function of the file service/api/db |
| CVE-2026-160150 | 7.3 | 2026-12-27 | A vulnerability was determined in benavlabs FastAPI-boilerplate up to 0.17.0. This impacts an unknown function of the fi |
| CVE-2026-160151 | 7.3 | 2026-12-27 | A vulnerability was identified in jimmy201602 WebTerminal up to 0.9.6.1. Affected is an unknown function of the file web |
| CVE-2026-159407 | 7.1 | 2026-12-27 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Kings Plugins B2BK |
| CVE-2026-159412 | 7.1 | 2026-12-27 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in CodePeople2 Sell D |
| CVE-2026-160152 | 7.3 | 2026-12-27 | A security flaw has been discovered in lsgwr spring-boot-online-exam up to 0.9. Affected by this vulnerability is an unk |
| CVE-2026-160153 | 7.3 | 2026-12-27 | A weakness has been identified in gothinkster spring-boot-realworld-example-app up to ee17e31aafe733d98c4853c8b9a74d7f2f |
| CVE-2026-160154 | 7.3 | 2026-12-27 | A security vulnerability has been detected in stick-i scblogs 0.3.0-beta/0.4.0-beta-last-jdk8. This affects an unknown p |
| CVE-2026-152549 | 8.8 | 2026-12-27 | Cross-Site Request Forgery (CSRF) vulnerability in tychesoftwares Order Delivery Date for WooCommerce order-delivery-dat |
| CVE-2026-159667 | 7.1 | 2026-12-27 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Themify Themify Ev |
| CVE-2026-160155 | 7.3 | 2026-12-27 | A vulnerability was detected in GACWR OpenUBA 0.0.2-r1. This vulnerability affects unknown code of the file core/auth.py |
| CVE-2026-160156 | 7.3 | 2026-12-27 | A flaw has been found in daydreamdev MeetingFilm up to 0bd94431756726c5b01cd252cdb33165b24ab276. This issue affects some |
| CVE-2026-160157 | 7.3 | 2026-12-27 | A vulnerability has been found in C-176 LeoBlog up to ba880b63b3b58c841a5da804be7c716cab1e2960. Impacted is an unknown f |
| CVE-2026-160158 | 7.3 | 2026-12-27 | A vulnerability was found in Caoyongqi912 case_auto_hub up to 561ea0f9fbed47108ba7191e799085cd81ed495f. The affected ele |
| CVE-2026-159405 | 7.1 | 2026-12-27 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Supsystic Contact  |
| CVE-2026-160159 | 7.3 | 2026-12-27 | A vulnerability was determined in BrodyGaudel bank up to 7998b9b18c4be74fb1058eb545cbbec4893158a1. The impacted element  |
| CVE-2026-160160 | 7.3 | 2026-12-27 | A vulnerability was identified in geekape geek-navigation up to f5b0bcbe1d8f3ff12e454f7e5858554999a203c7. This affects a |
| CVE-2026-160161 | 7.3 | 2026-12-27 | A security flaw has been discovered in DJWOMS blog_FastAPI up to f584634a2cd410904df6a7d9478044d269737a91. This impacts  |
| CVE-2026-160162 | 7.3 | 2026-12-27 | A weakness has been identified in DJWOMS useful up to 051e1c0b676e241d143d1b17ab119b916ca00384. Affected is an unknown f |
| CVE-2026-159316 | 7.1 | 2026-12-27 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Patrick Posner Sim |
| CVE-2026-160163 | 7.3 | 2026-12-27 | A security vulnerability has been detected in DEENUU1 property-aggregator up to 87f67c9ed9572bad3a58fb6153fa890b25856416 |
| CVE-2026-160164 | 7.3 | 2026-12-27 | A vulnerability was detected in go-eagle eagle up to b1301b093ebe53e2e12040e1c83f3a65e5b1ab4a. Affected by this issue is |
| CVE-2026-160165 | 7.3 | 2026-12-27 | A flaw has been found in fantasticit think up to d620a02623d6d3ae39ee9ee7295f8c10dad9a3e2. This affects an unknown part  |
| CVE-2026-160166 | 7.3 | 2026-12-27 | A vulnerability has been found in blackholll loonflow up to 3.2.3. This vulnerability affects unknown code of the file b |
| CVE-2026-160167 | 7.3 | 2026-12-27 | A vulnerability was found in TastSong CrazyCar up to 9.6.0. This issue affects some unknown processing of the file Crazy |
| CVE-2026-160168 | 7.3 | 2026-12-27 | A vulnerability was determined in lfb nodejs-koa-blog up to da843d1e6a8fbb741f559884dc19d6b293d3fc64. Impacted is an unk |
| CVE-2026-160176 | 10.0 | 2026-12-27 | A vulnerability was found in D-Link DCS-6501LH 3.03.02. This affects the function mydlink_set_hostname of the component  |
| CVE-2026-160177 | 7.3 | 2026-12-27 | A vulnerability was determined in NASA Trick 25.1.1/25.2.0. This vulnerability affects the function execute_as_slave of  |
| CVE-2023-54431 | 8.8 | 2026-12-27 | Spug through 4.1.2 contains an OS command injection vulnerability in do_upload() that allows authenticated users to exec |
| CVE-2026-160179 | 7.3 | 2026-12-27 | A weakness has been identified in NASA Trick 25.0.0/25.1.0/25.2.0. The affected element is the function stageValue of th |
| CVE-2026-160180 | 10.0 | 2026-12-27 | A security vulnerability has been detected in Linksys E5600 1.1.0.26. The impacted element is an unknown function of the |
| CVE-2026-160550 | 7.5 | 2026-12-27 | Conquest DICOM Server before 1.5.0h contains a path traversal vulnerability in the Ladle webserver that allows unauthent |
| CVE-2026-160551 | 9.8 | 2026-12-27 | SadFile through 2.0 contains an execution after redirect vulnerability in islogin() in function/function.php that allows |
| CVE-2026-160552 | 7.5 | 2026-12-27 | canSnippet through 2.0.0 contains an sql injection vulnerability in tags.php that allows unauthenticated attackers to ma |
| CVE-2026-160553 | 8.2 | 2026-12-27 | Gossa through 1.1.2 contains an improper path equivalence resolution vulnerability in enforcePath() that allows unauthen |
| CVE-2026-160554 | 7.5 | 2026-12-27 | ZanborPanel through 2.5 contains an sql injection vulnerability in api/callback_zarinpal.php that allows unauthenticated |
| CVE-2026-160555 | 9.8 | 2026-12-27 | brook-web through 1.1 contains an OS command injection vulnerability in the AddPort resource that allows unauthenticated |
| CVE-2026-160556 | 9.1 | 2026-12-27 | omxremote through 0.2.0 contains a path traversal vulnerability in httpRemoveFile() that allows unauthenticated attacker |
| CVE-2026-160558 | 7.5 | 2026-12-27 | OSHMI through 6.32 contains a validate-before-canonicalize flaw in htdocs/proxy.php that allows unauthenticated attacker |
| CVE-2026-160560 | 8.8 | 2026-12-27 | iot-master 0.7.0 contains a missing authorization vulnerability in the userPassword handler that allows authenticated lo |
| CVE-2026-160562 | 7.1 | 2026-12-27 | SiYuan through 3.9.1 contains a stored cross-site scripting vulnerability that allows attackers to inject script by plac |
| CVE-2026-160567 | 9.1 | 2026-12-27 | OpenCOOP opencode-plugin before 1.15.0 contains a missing authentication vulnerability in host mode that allows remote a |
| CVE-2026-160569 | 8.8 | 2026-12-27 | ESPnet before 202609.post2 contains an unsafe deserialization vulnerability in ParallelWaveGANPretrainedVocoder, which p |
| CVE-2026-160570 | 7.5 | 2026-12-27 | GoDoxy 0.30.1 before 0.36.1 contains an authentication bypass vulnerability in parseOnAtom() that allows unauthenticated |
| CVE-2026-160573 | 7.5 | 2026-12-27 | Solon before 3.10.4 contains a deserialization of untrusted data vulnerability in the javabin serializer used by solon-c |
| CVE-2026-160574 | 7.5 | 2026-12-27 | Seroval before 1.5.6 contains an uncontrolled recursion vulnerability in parseAsync() that lacks the depthLimit check ap |
| CVE-2026-160575 | 8.2 | 2026-12-27 | istanbul-middleware-ts before 1.1.5 contains a path traversal vulnerability that allows unauthenticated remote attackers |
| CVE-2026-160577 | 8.8 | 2026-12-27 | Lektor through 3.3.14 and 3.4.0b15 contains a path traversal vulnerability that allows unauthenticated attackers to writ |
| CVE-2026-160578 | 8.2 | 2026-12-27 | NASA CryptoLib through 1.5.2 contains an out-of-bounds read vulnerability in Crypto_TC_ProcessSecurity_Cam() that copies |
| CVE-2026-160579 | 7.4 | 2026-12-27 | NASA CryptoLib through 1.5.2 contains a key/nonce reuse vulnerability in Crypto_increment() that silently resets an over |
| CVE-2026-160581 | 8.8 | 2026-12-27 | LimeSurvey 4.4.0 before 7.16.0 contains an incorrect authorization vulnerability that allows authenticated users with su |
| CVE-2026-160583 | 7.6 | 2026-12-27 | CyberPanel through 3.0.22 contains an authorization bypass vulnerability in IncBackups/views.py handlers that allows aut |
| CVE-2026-160584 | 7.5 | 2026-12-27 | ECC (ecc-universal) 1.10.0 before 2.2.2 contains an OS command injection vulnerability in scripts/hooks/mcp-health-check |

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

---

*Total entries in CISA KEV catalog: 1867*