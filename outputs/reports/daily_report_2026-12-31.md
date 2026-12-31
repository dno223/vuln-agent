# Vulnerability Intelligence Report

**Date:** 2026-12-31  
**Generated:** 2026-12-31T15:59:14Z  

---

## Executive Summary

Our environment faces significant exposure from 190 high-severity vulnerabilities, including five critical CVSS 9.0+ flaws enabling remote code execution, authentication bypass, SQL injection, and cleartext data interception. CISA added 15 new actively exploited vulnerabilities to its Known Exploited Vulnerabilities catalog this week, targeting widely deployed platforms including VMware vCenter, PaperCut, and Trellix HX Console. While no monitored CVEs currently match the KEV catalog, the volume and severity of open vulnerabilities represent substantial risk. Immediate remediation focus should center on unauthenticated RCE and authentication bypass vulnerabilities, as these present the lowest exploitation barrier and highest potential for business disruption.

---

## Risk Narrative

The current threat landscape is characterized by a high volume of actively exploited vulnerabilities targeting network infrastructure, web applications, and enterprise platforms. Threat actors are increasingly targeting authentication bypass and RCE vulnerabilities for ransomware deployment and data exfiltration. CISA's addition of 15 exploited vulnerabilities in a single week signals elevated adversary activity. VMware vCenter and PaperCut have historically been primary targets for nation-state and financially motivated actors. SQL injection, XSS, and path traversal vulnerabilities across common libraries expand the attack surface further. Without rapid remediation, the organization risks unauthorized access, data breaches, and operational disruption that could result in regulatory penalties and reputational damage.

---

## Prioritized Action Items

1. Immediately patch or isolate systems affected by CVE-2026-162564 and CVE-2026-162566, as unauthenticated RCE and authentication bypass vulnerabilities pose the highest risk of full system compromise.
2. Apply emergency patches for all five newly added CISA KEV entries, prioritizing VMware vCenter (CVE-2026-149566) and PaperCut (CVE-2026-94182) due to their broad enterprise deployment and history of active exploitation.
3. Remediate CVE-2026-103161 by enforcing TLS encryption on HCL BigFix SA REST API communications to prevent credential and sensitive data interception.
4. Address CVE-2026-160789 (SQL injection in dibi) and CVE-2026-162178 (CVSS 9.9 TOTOLINK RCE) through vendor patching or compensating controls such as WAF rules and network segmentation.
5. Establish a 72-hour patch SLA for all CVSS 9.0+ vulnerabilities and conduct a full audit to ensure no monitored assets intersect with the 15 new KEV entries.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-103161 | 9.1 | 2026-12-30 | HCL BigFix Server Automation is affected by a Cleartext Transmission of Sensitive Information vulnerability in its SA RE |
| CVE-2026-105159 | 7.1 | 2026-12-30 | LangBot from 4.11.0-beta.5 before 4.12.2 contains a stored cross-site scripting vulnerability in the public /api/v1/file |
| CVE-2026-160789 | 8.1 | 2026-12-30 | dibi from 2.3.0 before 4.2.9 and 5.x before 5.1.3 contains an SQL injection vulnerability in Translator::cb() that allow |
| CVE-2026-162178 | 9.9 | 2026-12-30 | A flaw has been found in TOTOLINK A3700R 9.1.2u.6322_20220609. This issue affects the function getVpnAccountCfg of the f |
| CVE-2026-162179 | 7.5 | 2026-12-30 | A vulnerability has been found in TOTOLINK A3700R 9.1.2u.6322_20220609. Impacted is an unknown function of the file /usr |
| CVE-2026-162183 | 7.3 | 2026-12-30 | A vulnerability was determined in Tencent WeKnora 0.8.2/0.8.3/0.9.0/0.9.1. The impacted element is the function CreateKn |
| CVE-2026-162562 | 7.5 | 2026-12-30 | PHPOffice PhpSpreadsheet through 2.4.10, 3.0.0 before 3.10.10, and 4.0.0 before 5.12.0 contains a denial of service vuln |
| CVE-2026-162563 | 7.5 | 2026-12-30 | XWiki Platform before 16.10.20, 17.10.16, 18.4.10 and 18.10.1 contains a path traversal vulnerability in ActionFilter th |
| CVE-2026-162564 | 9.8 | 2026-12-30 | UPC Ravada contains an unauthenticated remote code execution 
vulnerability in the rvd_front web frontend. The /login_op |
| CVE-2026-162566 | 9.8 | 2026-12-30 | openDCIM 20.01 before 26.02 contains an authentication bypass vulnerability in login_ldap.php that accepts the default L |
| CVE-2026-162568 | 7.6 | 2026-12-30 | ContiNew Admin through 4.2.0 contains an authorization bypass vulnerability that allows authenticated users to access us |
| CVE-2026-162571 | 7.5 | 2026-12-30 | Seal Report before 10.3.3 contains a missing authorization vulnerability in Report.UpdateViewParameter() that allows rep |
| CVE-2026-162574 | 9.8 | 2026-12-30 | Craftplan before 0.6.2 contains an incorrect privilege assignment vulnerability that allows unauthenticated attackers to |
| CVE-2026-162575 | 8.0 | 2026-12-30 | BlueKitchen BTstack before 1.8.3 contains an out-of-bounds write vulnerability in Bluetooth Mesh segmented PDU reassembl |
| CVE-2026-162576 | 7.6 | 2026-12-30 | BlueKitchen BTstack before 1.8.3 contains an integer underflow in src/classic/sdp_server.c that allows unauthenticated a |
| CVE-2026-162577 | 9.8 | 2026-12-30 | Youtube-dl-REST through commit 77078080f2f8cfdcc046f172b6c5e40329b6d773 contains an OS command injection vulnerability i |
| CVE-2026-162578 | 7.1 | 2026-12-30 | Dograh before 1.56.0 contains an authorization bypass vulnerability that allows authenticated users to access other orga |
| CVE-2026-162579 | 9.4 | 2026-12-30 | Dograh before 1.56.0 contains an incorrect permission assignment vulnerability in its MinIO storage backend that grants  |
| CVE-2026-162584 | 7.5 | 2026-12-30 | Aralez before 0.96.2 contains an incorrect authorization vulnerability in forward authentication that allows unauthentic |
| CVE-2026-162585 | 9.8 | 2026-12-30 | Ycode before 1.45.11 contains a missing authorization vulnerability that allows unauthenticated attackers to gain design |
| CVE-2026-162586 | 8.8 | 2026-12-30 | Pika before 0.3.1 contains an OS command injection vulnerability in GetInstallScript() that allows unauthenticated attac |
| CVE-2026-162588 | 7.8 | 2026-12-30 | PDM 2.7.0 before 2.30.0 contains an external control of configuration vulnerability in Core._inject_cli_args() that inje |
| CVE-2026-162589 | 8.1 | 2026-12-30 | SOGo before 5.12.15 contains a cross-site scripting vulnerability that allows unauthenticated remote attackers to execut |
| CVE-2026-162590 | 8.3 | 2026-12-30 | Portr before 2.2.2 contains an authorization bypass vulnerability in the SSH server's forwardedTCPHandler that allows au |
| CVE-2026-162591 | 7.5 | 2026-12-30 | python-textile (textile) before version 4.0.7 contains a regular expression denial of service vulnerability in the noteR |
| CVE-2026-162187 | 7.3 | 2026-12-30 | A weakness has been identified in letta-ai letta-code up to 0.34.124. Affected is the function normalizeScopePath of the |
| CVE-2026-162295 | 7.5 | 2026-12-30 | Kamal Proxy is a lightweight proxy server for Kamal. Prior to 0.10.2, the public HTTP listener, HTTPS listener, and opti |
| CVE-2026-162346 | 7.5 | 2026-12-30 | A flaw was found in rsyslog’s rate-limiting path. If a message failed to parse before the rate-limit decision, rsyslog c |
| CVE-2026-71999 | 9.8 | 2026-12-30 | Robustel M1200 firmware before 5.3.7 contains an OS command injection vulnerability in the /weblogin endpoint that allow |
| CVE-2026-160799 | 8.1 | 2026-12-30 | Krayin CRM before 2.2.9 contains a password reset poisoning vulnerability in the admin forgot-password flow that allows  |
| CVE-2026-162191 | 7.3 | 2026-12-30 | A security flaw has been discovered in Angular2Guy AngularAndSpring up to 07a140bf350820164e117b3302763dd771eeb311. The  |
| CVE-2026-162192 | 9.1 | 2026-12-30 | A weakness has been identified in Tenda AC6 15.03.05.19/15.03.05.20. This affects the function GetUrlValue in the librar |
| CVE-2026-162194 | 7.3 | 2026-12-30 | A security vulnerability has been detected in furier websync up to 1.0.4. This impacts the function _sshCopyId in the li |
| CVE-2026-162621 | 7.1 | 2026-12-30 | CubeCart is an ecommerce software solution. Prior to 6.8.5, admin/sources/orders.index.inc.php allows an authenticated a |
| CVE-2026-162630 | 8.2 | 2026-12-30 | eProsima Fast DDS is a C++ implementation of the DDS (Data Distribution Service) standard of the OMG (Object Management  |
| CVE-2026-162631 | 9.8 | 2026-12-30 | eProsima Fast DDS is a C++ implementation of the DDS (Data Distribution Service) standard of the OMG (Object Management  |
| CVE-2026-162638 | 7.5 | 2026-12-30 | eProsima Fast DDS is a C++ implementation of the DDS (Data Distribution Service) standard of the OMG (Object Management  |
| CVE-2026-162647 | 7.5 | 2026-12-30 | eProsima Fast DDS is a C++ implementation of the DDS (Data Distribution Service) standard of the OMG (Object Management  |
| CVE-2026-162648 | 7.5 | 2026-12-30 | eProsima Fast DDS is a C++ implementation of the DDS (Data Distribution Service) standard of the OMG (Object Management  |
| CVE-2026-82030 | 7.4 | 2026-12-30 | Invoice Ninja through 5.14.3 contains a two-factor authentication bypass vulnerability in the OAuth login endpoint POST  |
| CVE-2026-162198 | 7.3 | 2026-12-30 | A vulnerability has been found in wangrongding SuperHive up to 0.9.7. Affected by this issue is the function isLocal of  |
| CVE-2026-162649 | 7.5 | 2026-12-30 | eProsima Fast DDS is a C++ implementation of the DDS (Data Distribution Service) standard of the OMG (Object Management  |
| CVE-2026-162659 | 7.6 | 2026-12-30 | FeatBit before 6.1.6 contains an authorization bypass vulnerability that allows users with ManageRelayProxies in any org |
| CVE-2026-162660 | 8.8 | 2026-12-30 | DoliMods FileManager through 6.0.1 contains a missing authorization vulnerability in htdocs/filemanager/ajaxfileuploader |
| CVE-2026-162662 | 7.5 | 2026-12-30 | Ever Gauzy before 111.132.0 contains a missing authorization vulnerability that allows unauthenticated attackers to read |
| CVE-2026-162663 | 9.1 | 2026-12-30 | Aralez before 0.96.2 contains an incorrect authorization vulnerability in ForwardAuth::validate() that sets X-Forwarded- |
| CVE-2026-162669 | 8.8 | 2026-12-30 | LibVNCServer through 0.9.15 contains a heap-based buffer overflow in server-side scaling because rfbNewFramebuffer() doe |
| CVE-2026-162673 | 7.1 | 2026-12-30 | ireader media-server through 1.0.0 contains a heap buffer underwrite vulnerability in libmkv that allows attackers to co |
| CVE-2026-162674 | 7.1 | 2026-12-30 | ireader media-server through 1.0.0 contains an integer overflow in libmov's mov_read_stsz(), mov_read_stz2() and mov_rea |
| CVE-2026-162728 | 7.5 | 2026-12-30 | eProsima Fast DDS is a C++ implementation of the DDS (Data Distribution Service) standard of the OMG (Object Management  |
| CVE-2026-151871 | 7.1 | 2026-12-30 | Missing authorization in the kernel-internal supervisor call handling in the Arm Cortex-R82 (Armv8-R AArch64) MPU port i |
| CVE-2026-156608 | 8.1 | 2026-12-30 | Improper verification of a communication endpoint in the web experience auto-discovery feature in the Amazon Q Business  |
| CVE-2026-137675 | 7.5 | 2026-12-30 | A vulnerability has been identified in RUGGEDCOM RMC8388 V5.X (All versions < V5.11.0), RUGGEDCOM RS416Pv2 V5.X (All ver |
| CVE-2026-68774 | 7.4 | 2026-12-30 | A vulnerability has been identified in RUGGEDCOM RMC8388 V5.X (All versions < V5.10.0), RUGGEDCOM RS416Pv2 V5.X (All ver |
| CVE-2026-162415 | 7.5 | 2026-12-30 | A security flaw has been discovered in Tenda AC18 15.03.05.19(6318). This impacts the function formGetDhcpServer of the  |
| CVE-2026-162416 | 7.5 | 2026-12-30 | A vulnerability was identified in TOTOLINK EX200 5.2.3c.7200_B20190524. This affects the function setWiFiRepeaterConfig  |
| CVE-2026-162793 | 7.1 | 2026-12-30 | Faveo Helpdesk is an open source ticketing system. Prior to version 2.0.4.B.1, the `close` handler in the agent `TicketC |
| CVE-2026-147689 | 7.5 | 2026-12-31 | BaaRai ARTEX before 0.7.0 contains a cross-site request forgery vulnerability that allows same-site attackers to perform |
| CVE-2026-162806 | 7.4 | 2026-12-31 | BaaRai ARTEX from 0.7.0 before 0.7.2 contains a symlink-based sandbox escape in ask_operator that allows compromised tas |
| CVE-2026-162808 | 8.1 | 2026-12-31 | BaaRai ARTEX from 0.5.1 before 0.7.3 contains a rate limit bypass vulnerability that allows remote attackers to brute fo |
| CVE-2026-162809 | 7.4 | 2026-12-31 | BaaRai ARTEX before 0.7.3 contains an improper certificate validation vulnerability that allows man-in-the-middle attack |
| CVE-2026-162819 | 9.3 | 2026-12-31 | BaaRai ARTEX 0.7.2 contains a sandbox escape vulnerability that allows remote attackers to execute server-side JavaScrip |
| CVE-2026-162821 | 7.5 | 2026-12-31 | BaaRai ARTEX from 0.7.1 before 0.7.3 contains an information disclosure vulnerability that allows credentials to bypass  |
| CVE-2026-162826 | 9.3 | 2026-12-31 | BaaRai ARTEX 0.7.2 contains a remote code execution vulnerability because sandboxCheckBrowserInput inspects only URL arg |
| CVE-2026-162838 | 7.4 | 2026-12-31 | BaaRai ARTEX from 0.7.1 before 0.7.3 contains an egress policy bypass in the shared-browser guard that allows prompt-inj |
| CVE-2026-162839 | 8.0 | 2026-12-31 | BaaRai ARTEX from 0.7.1 before 0.7.3 contains a time-of-check time-of-use race condition in the workspace write, upload, |
| CVE-2026-162866 | 7.5 | 2026-12-31 | HoosatNetwork HTND 2.0.0 before 2.18.3, and 1.8.2, allows a remote P2P peer to cause a denial of service (process exit)  |
| CVE-2026-162554 | 7.5 | 2026-12-31 | A vulnerability has been found in Tenda AC6 15.03.05.16. This vulnerability affects the function formGetDhcpServer of th |
| CVE-2026-162555 | 7.5 | 2026-12-31 | A vulnerability was found in Tenda AC6 15.03.05.16. This issue affects the function formGetSysToolDDNS of the component  |
| CVE-2026-162556 | 7.5 | 2026-12-31 | A vulnerability was determined in Tenda AC6 15.03.05.16. Impacted is the function formGetPortStatus of the component htt |
| CVE-2026-162870 | 7.5 | 2026-12-31 | Uncontrolled recursion in HoosatdMessage_GetCurrentNetworkResponse.toAppMessage in the protowire package of HoosatNetwor |
| CVE-2026-162871 | 8.2 | 2026-12-31 | HoosatNetwork HTND 1.0.0 before 2.18.2 binds its unauthenticated gRPC RPC server to all network interfaces when --rpclis |
| CVE-2026-162873 | 7.1 | 2026-12-31 | DRYTRIX TimeTracker 4.0.0 before 5.25.1 contains a missing authorization vulnerability in /api/v1/inventory endpoints th |
| CVE-2026-162875 | 7.5 | 2026-12-31 | OpenSign 2.3.2 through 3.3.3 contains a missing authentication vulnerability in the signPdf Parse cloud function that al |
| CVE-2026-162876 | 7.5 | 2026-12-31 | CleanWallet in HoosatNetwork htn-stratum-bridge 1.0.0 before 1.8.1 truncates an over-long miner address at a fixed byte  |
| CVE-2022-51038 | 9.8 | 2026-12-31 | Virto Commerce Platform 3.0.0 before 3.216.0 contains an authentication bypass vulnerability that allows unauthenticated |
| CVE-2026-162560 | 7.3 | 2026-12-31 | A security vulnerability has been detected in doramart DoraCMS up to 1.1.1. This impacts an unknown function of the file |
| CVE-2026-162879 | 9.8 | 2026-12-31 | Magic before 23.5.19 contains a path traversal vulnerability in the unauthenticated download-pdf and download-txt endpoi |
| CVE-2026-162880 | 8.2 | 2026-12-31 | pullfrog before 0.1.206 contains an improper privilege management vulnerability in the codex harness sandbox that leaves |
| CVE-2026-162881 | 7.5 | 2026-12-31 | Dify-Plus before 1.21.1-plus.2 contains an improper authentication vulnerability in DingTalkService.auto_create_user() t |
| CVE-2026-162883 | 7.5 | 2026-12-31 | ireader media-server through 1.0.0 contains a buffer underwrite vulnerability in rtp_av1_unpack_obu_append() that allows |
| CVE-2026-162884 | 7.5 | 2026-12-31 | ireader media-server through 1.0.0 contains an integer underflow in sdt_read() in libmpeg/source/mpeg-sdt.c that allows  |
| CVE-2026-162885 | 7.8 | 2026-12-31 | QuickView 6.24.0.0 before 6.59.2.1 contains a heap out-of-bounds write vulnerability in the MiniTiff decoder caused by t |
| CVE-2026-162887 | 8.2 | 2026-12-31 | Asterisk through 24.0.0 contains an out-of-bounds write vulnerability in iax_parse_ies() of the chan_iax2 driver that al |
| CVE-2026-162888 | 7.4 | 2026-12-31 | Semaphore UI before 2.20.23 contains an improper certificate validation vulnerability in tryFindLDAPUser() in api/login. |
| CVE-2026-162891 | 9.1 | 2026-12-31 | LibreChat before 0.9.0 contains an authentication bypass vulnerability that allows unauthenticated attackers to sign in  |
| CVE-2026-162892 | 7.4 | 2026-12-31 | Itsaplan through 2.2.0 contains an improper restriction of excessive authentication attempts vulnerability in packages/a |
| CVE-2026-162896 | 9.1 | 2026-12-31 | OAuth2 Proxy 7.5.1 before 7.15.5 contains an authentication bypass vulnerability that allows unauthenticated attackers t |
| CVE-2026-162897 | 8.1 | 2026-12-31 | haproxy-auth-request from commit d1c9239 before commit a6dada1 contains an authentication bypass vulnerability in the au |
| CVE-2026-162899 | 8.8 | 2026-12-31 | Streama 1.6.0 before 1.11.5 contains an authorization bypass vulnerability in ProfileController that allows authenticate |
| CVE-2026-162900 | 8.1 | 2026-12-31 | Gately 0.3.0 before 0.8.3 contains an authentication bypass vulnerability in GitHub sign-in that allows attackers to spo |
| CVE-2026-162901 | 8.1 | 2026-12-31 | Dolibarr ERP CRM 18.0.0 through 24.0.4 contains an authentication bypass vulnerability in google_oauthcallback.php that  |
| CVE-2026-162910 | 9.0 | 2026-12-31 | MikoPBX 2026.1.223 before 2026.12.32 contains a stored cross-site scripting vulnerability that allows attackers with SIP |
| CVE-2026-162911 | 9.8 | 2026-12-31 | MikoPBX 2021.1.54 before 2026.12.32 contains a dialplan injection vulnerability that allows unauthenticated attackers to |
| CVE-2026-162913 | 7.4 | 2026-12-31 | PoDoFo before 1.1.3 has an integer overflow in PdfImage::getBufferSize() in src/podofo/main/PdfImage.cpp. The function c |
| CVE-2026-52351 | 9.3 | 2026-12-31 | ILIAS before 9.20, 10 before 10.8 and 11 before 11.1 allows SQL injection in the MyStaff lists. ilTable2GUI::determineOf |
| CVE-2026-52352 | 8.7 | 2026-12-31 | Casdoor before 3.128.0 serves files uploaded through POST /api/upload-resource from the public /files static path withou |
| CVE-2027-21409 | 8.8 | 2026-12-31 | CyberPanel before 3.0.9 contains an OS command injection vulnerability in submitDomainCreation() that allows authenticat |
| CVE-2027-21410 | 8.8 | 2026-12-31 | CyberPanel before 3.0.9 contains an OS command injection vulnerability in submitWebsiteCreation() that allows authentica |
| CVE-2026-162920 | 9.8 | 2026-12-31 | Kroki Server before 0.37.1 has an unauthenticated remote command execution vulnerability in the default TikZ rendering e |
| CVE-2026-154266 | 7.5 | 2026-12-31 | A flaw was found in the rsyslog imdtls input module. When a DTLS peer closed its session, imdtls could keep the session  |
| CVE-2026-162635 | 10.0 | 2026-12-31 | A weakness has been identified in Libre Space Foundation upsat-ecss-services up to 616003e52e2ab282054b89c1dfac0b4bd0f96 |
| CVE-2026-152453 | 9.3 | 2026-12-31 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in impleCode Product  |
| CVE-2026-159843 | 8.8 | 2026-12-31 | Cross-Site Request Forgery (CSRF) vulnerability in codepeople Calculated Fields Form calculated-fields-form allows Cross |
| CVE-2026-159846 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Desk Flexible Q |
| CVE-2026-159876 | 7.5 | 2026-12-31 | Allocation of Resources Without Limits or Throttling vulnerability in WPdevelop Booking Calendar booking allows HTTP DoS |
| CVE-2026-159880 | 8.8 | 2026-12-31 | Cross-Site Request Forgery (CSRF) vulnerability in WS Form WS Form LITE ws-form allows Cross Site Request Forgery.This i |
| CVE-2026-162639 | 7.3 | 2026-12-31 | A security flaw has been discovered in kylephillips simple-locator 2.0.2/2.0.3/2.0.4. This affects the function taxonomy |
| CVE-2026-162641 | 7.3 | 2026-12-31 | A security vulnerability has been detected in lrnselfreliance WROLPi up to 0.40.0-beta. This issue affects the function  |
| CVE-2026-152486 | 8.5 | 2026-12-31 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in WPExperts APIExper |
| CVE-2026-159844 | 7.5 | 2026-12-31 | Allocation of Resources Without Limits or Throttling vulnerability in Codepeople Appointment Hour Booking appointment-ho |
| CVE-2026-159881 | 7.5 | 2026-12-31 | Allocation of Resources Without Limits or Throttling vulnerability in WS Form WS Form LITE ws-form allows HTTP DoS.This  |
| CVE-2026-159882 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WS Form WS Form LI |
| CVE-2026-159892 | 8.8 | 2026-12-31 | Cross-Site Request Forgery (CSRF) vulnerability in MantraBrain Yatra yatra allows Cross Site Request Forgery.This issue  |
| CVE-2026-162643 | 8.8 | 2026-12-31 | A flaw has been found in DVDFab Passkey 8.0.3.10. The affected element is an unknown function in the library DVDFAB.SYS. |
| CVE-2026-162739 | 10.0 | 2026-12-31 | A vulnerability was found in ICP DAS UA-2200 1.5.6.5/1.5.9.2. Affected by this vulnerability is the function Lan1_SetIpv |
| CVE-2026-162740 | 10.0 | 2026-12-31 | A vulnerability was determined in ICP DAS UA-5200 1.5.6.5/1.5.8.7. Affected by this issue is the function _GetWebAllLink |
| CVE-2026-162930 | 7.0 | 2026-12-31 | lib/lz4frame.c in LZ4 1.11.x before 1.12.0 can have an LZ4F_compressUpdate out-of-bounds heap write when LZ4F_compressBe |
| CVE-2026-159092 | 8.8 | 2026-12-31 | Deserialization of Untrusted Data vulnerability in Fullworks Plugins Quick Paypal Payments quick-paypal-payments allows  |
| CVE-2026-159773 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Travel Engine W |
| CVE-2026-159797 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in https://themerex.n |
| CVE-2026-159808 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in StylemixThemes Mot |
| CVE-2026-159811 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in StylemixThemes Cos |
| CVE-2026-159817 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in StylemixThemes Mas |
| CVE-2026-159819 | 8.8 | 2026-12-31 | Deserialization of Untrusted Data vulnerability in StylemixThemes Cost Calculator Builder cost-calculator-builder allows |
| CVE-2026-159821 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in StylemixThemes Cos |
| CVE-2026-159823 | 8.8 | 2026-12-31 | Deserialization of Untrusted Data vulnerability in StylemixThemes MasterStudy LMS masterstudy-lms-learning-management-sy |
| CVE-2026-159831 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in StylemixThemes Mot |
| CVE-2026-159852 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in 2day.sk SuperFaktu |
| CVE-2026-159796 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in https://themerex.n |
| CVE-2026-159845 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Codepeople Appoint |
| CVE-2026-159861 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Amauri.IO WPMobile |
| CVE-2026-159898 | 7.5 | 2026-12-31 | Allocation of Resources Without Limits or Throttling vulnerability in Dmytro Shteflyuk CodeColorer codecolorer allows HT |
| CVE-2026-159910 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in mikulas-k Minimali |
| CVE-2026-159916 | 7.1 | 2026-12-31 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Castos Seriously S |
| CVE-2026-159932 | 8.2 | 2026-12-31 | Improper Neutralization of Script-Related HTML Tags in a Web Page (Basic XSS) vulnerability in Cozmoslabs Profile Builde |
| CVE-2026-162750 | 9.9 | 2026-12-31 | A security flaw has been discovered in InHand Networks IR302 up to 3.5.119. Affected by this issue is some unknown funct |
| CVE-2026-162752 | 7.3 | 2026-12-31 | A security vulnerability has been detected in RT-Thread-packages netutils 1.2.0/1.3.0/1.3.1/1.3.2/1.3.3. This vulnerabil |
| CVE-2026-162755 | 7.3 | 2026-12-31 | A vulnerability has been found in HollySys Intelligent Integrated Management and Control Platform up to 3.2.4. The affec |
| CVE-2026-162757 | 7.3 | 2026-12-31 | A vulnerability was determined in madong-code madong-admin up to 5.1.6. This affects the function validatePassword of th |
| CVE-2026-163044 | 7.4 | 2026-12-31 | A flaw was found in glib-networking. The macOS OpenSSL TLS backend does not retain User or Admin domain kSecTrustSetting |
| CVE-2026-135913 | 8.1 | 2026-12-31 | Improper restriction of excessive authentication attempts vulnerability in Talya Bilişim Ticaret ve Sanayi A.Ş. ElektraW |
| CVE-2026-139824 | 7.5 | 2026-12-31 | Use of Hard-coded Credentials vulnerability in Boryaz Kalıp Bilişim A.Ş. BORYAZ Filo SSH Yönetim allows Read Sensitive C |
| CVE-2026-146619 | 8.8 | 2026-12-31 | A flaw was found in Red Hat Ansible Automation Platform's Automation Hub. When a collection is imported, the documentati |
| CVE-2026-162759 | 7.3 | 2026-12-31 | A security vulnerability has been detected in v-hemanth Payroll Management System 1.0. Affected by this issue is some un |
| CVE-2026-163457 | 7.5 | 2026-12-31 | justhtml 3.0.0 before 3.25.0 contains an inefficient algorithmic complexity vulnerability in the default sanitizing pars |
| CVE-2026-163459 | 8.8 | 2026-12-31 | Ionize CMS through 1.0.8.1 contains a mass assignment vulnerability in TagManager_User::process_data() that allows authe |
| CVE-2026-163463 | 7.5 | 2026-12-31 | Librarr 0.9.0 before 1.4.1 contains a missing authentication vulnerability that allows unauthenticated remote attackers  |
| CVE-2026-163464 | 9.8 | 2026-12-31 | Guaardvark before 3.6.0 contains a missing authentication vulnerability that allows unauthenticated remote attackers to  |
| CVE-2026-163465 | 9.8 | 2026-12-31 | Guaardvark before 3.7.0 contains a missing authentication vulnerability in plugin control routes of backend/api/plugins_ |
| CVE-2026-163466 | 8.8 | 2026-12-31 | Chartbrew before 6.0.1 contains an authorization bypass vulnerability in checkPermissions() of DataRequestRoute.js that  |
| CVE-2026-163467 | 8.3 | 2026-12-31 | Chartbrew before 6.0.1 contains an authorization bypass vulnerability in checkPermissions() of GoogleRoute.js that allow |
| CVE-2026-163473 | 9.8 | 2026-12-31 | Stormkit before 2026.09.29.1 contains a missing authentication vulnerability in the GET /admin/git/github/callback handl |
| CVE-2026-163474 | 9.8 | 2026-12-31 | Stormkit before 2026.09.28.1 contains a missing authentication vulnerability in handlerInboundWebhooks() that allows una |
| CVE-2026-163475 | 8.1 | 2026-12-31 | Dokploy before 0.31.1 contains an authorization bypass vulnerability that allows authenticated organization owners or ad |
| CVE-2026-163487 | 8.8 | 2026-12-31 | LUYA luya-module-admin 3.0.0 before 5.0.9 and 6.0.0 before 6.0.4 contains an information disclosure vulnerability in Use |
| CVE-2026-163490 | 7.8 | 2026-12-31 | NASA Trick through 25.2.0 contains a stack-based buffer overflow vulnerability in convert_units_spec() that allows attac |
| CVE-2026-163491 | 7.8 | 2026-12-31 | DHParser before 1.9.13 contains a code injection vulnerability in ingest_config_data() that passes configuration .ini fi |
| CVE-2026-163492 | 7.8 | 2026-12-31 | pyvcell through 0.5.2 contains an eval injection vulnerability in field_data_refs() in pyvcell/vcml/utils.py that allows |
| CVE-2026-163493 | 7.5 | 2026-12-31 | StarRocks mcp-server-starrocks before 0.5.0 contains an eval injection vulnerability in the query_and_plotly_chart tool  |
| CVE-2026-163494 | 7.8 | 2026-12-31 | Minari through 0.6.0 contains an unsafe reflection vulnerability in MinariStorage.read() and recover_environment() that  |
| CVE-2026-163495 | 9.4 | 2026-12-31 | ComfyUI-Login before 1.0.1 contains an authentication bypass vulnerability in the check_login_status middleware in passw |
| CVE-2026-163496 | 7.8 | 2026-12-31 | pyclibrary before 0.4.3 contains a code injection vulnerability in CParser.eval() that allows attackers to execute Pytho |
| CVE-2026-163497 | 7.8 | 2026-12-31 | getdist through 1.7.7 contains an unsafe deserialization vulnerability in yaml_load() in getdist/yaml_tools.py that allo |
| CVE-2026-163498 | 7.8 | 2026-12-31 | sos-julia before 0.20.2 contains a code injection vulnerability in _julia_repr() that allows attackers to execute Julia  |
| CVE-2026-163499 | 7.8 | 2026-12-31 | osl-dynamics before 3.10.2 contains an unsafe deserialization vulnerability in NumpyLoader, which subclasses yaml.Unsafe |
| CVE-2026-163500 | 7.8 | 2026-12-31 | Rankify through 0.1.4 contains a code execution vulnerability that allows remote attackers to run Python code by abusing |
| CVE-2026-163501 | 7.8 | 2026-12-31 | PyXtal through 1.1.5 contains a code injection vulnerability in read_cif() in pyxtal/io.py that passes CIF space group t |
| CVE-2026-163502 | 7.8 | 2026-12-31 | Janome before 0.6.0 contains an unsafe deserialization vulnerability in CompiledUserDictionary.load_dict() that passes t |
| CVE-2026-163503 | 7.5 | 2026-12-31 | Holix before 1.1.26 contains an eval injection vulnerability in MathCalculatorTool.execute() that allows attackers to ex |
| CVE-2026-163504 | 7.8 | 2026-12-31 | sos-bash before 0.21.2 contains an OS command injection vulnerability in get_vars() in src/sos_bash/kernel.py that build |
| CVE-2026-163505 | 7.0 | 2026-12-31 | ripgrepy before 2.3.0 contains an argument injection vulnerability in Ripgrepy.run() that lets attackers inject ripgrep  |
| CVE-2026-163506 | 7.8 | 2026-12-31 | sos-scilab before 0.21.0 contains a code injection vulnerability in _scilab_repr() in src/sos_scilab/kernel.py, which em |
| CVE-2026-163507 | 7.8 | 2026-12-31 | sos-ruby before 0.20.2 contains a code injection vulnerability in _Ruby_repr() that allows attackers to inject Ruby code |
| CVE-2026-163508 | 7.8 | 2026-12-31 | sos-matlab before 0.20.5 contains a code injection vulnerability in _Matlab_repr() that emits Python repr() strings into |
| CVE-2026-163509 | 7.8 | 2026-12-31 | DAS (Deep Audio Segmenter) before 0.33.3 and 1.0 before 1.0.4 contains a deserialization of untrusted data vulnerability |
| CVE-2026-163510 | 7.8 | 2026-12-31 | NAP (Nagoya Atomistic-simulation Package) nappy through rev260402 contains an eval injection vulnerability in read_cube( |
| CVE-2026-163511 | 7.0 | 2026-12-31 | reasoning-core before 0.5.1 contains an eval injection vulnerability in the sequential_induction and cluster_seed_evolut |
| CVE-2026-163513 | 8.8 | 2026-12-31 | Zillion before 0.16.0 contains an eval injection vulnerability in Report._apply_row_filters() that allows attackers cont |
| CVE-2026-163514 | 7.8 | 2026-12-31 | ComPWA TensorWaves before 0.5.2 contains a deserialization of untrusted data vulnerability in YAMLSummary.load_latest_pa |
| CVE-2026-163515 | 7.8 | 2026-12-31 | Synalinks through 0.11.13 contains a deserialization of untrusted data vulnerability in Program.load() and program_from_ |
| CVE-2026-163518 | 7.5 | 2026-12-31 | BottleCRM 0.47 before 1.69.1 contains an improper case-sensitivity handling vulnerability in UsersListView.post() that m |
| CVE-2026-163519 | 7.5 | 2026-12-31 | BottleCRM 1.3.0 before 1.69.1 contains an inefficient algorithmic complexity vulnerability in readConditionRows() that a |
| CVE-2026-163527 | 9.8 | 2026-12-31 | MONAI Label 0.1.0 before 0.8.9 contains an insecure default initialization vulnerability that allows unauthenticated att |
| CVE-2026-163528 | 7.2 | 2026-12-31 | InnoShop before 1.0.3 contains a path traversal vulnerability in MediaService::moveDirectory() that allows authenticated |
| CVE-2026-163532 | 7.5 | 2026-12-31 | MONAI Label 0.5.2 before 0.7.0 contains a missing authentication vulnerability in api_download_dataset() that allows una |
| CVE-2026-130643 | 7.7 | 2026-12-31 | Missing Authorization vulnerability in Logo Yazılım Sanayi ve Ticaret A.Ş. Logo Pera allows Accessing Functionality Not  |
| CVE-2026-132120 | 7.7 | 2026-12-31 | Missing Authorization vulnerability in Logo Yazılım Sanayi ve Ticaret A.Ş. Logo Pera allows Accessing Functionality Not  |
| CVE-2026-162764 | 7.3 | 2026-12-31 | A vulnerability was determined in Dataelement Bisheng 2.6.0/2.6.0-fix/2.6.0-fix2/2.6.0-fix3. The affected element is an  |
| CVE-2026-162766 | 7.3 | 2026-12-31 | A security flaw has been discovered in Dataelement BiSheng 2.6.0-fix2. This affects the function UserDao.get_user of the |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-107105 | Trellix / Trellix HX Console | 2026-12-30 | 2027-01-02 | Unknown |
| CVE-2026-149566 | Broadcom / VMware vCenter | 2026-12-30 | 2027-01-02 | Unknown |
| CVE-2026-13403 | Trellix / Trellix HX Console | 2026-12-30 | 2027-01-02 | Unknown |
| CVE-2026-107101 | Trellix / Trellix HX Console | 2026-12-30 | 2027-01-02 | Unknown |
| CVE-2026-94182 | PaperCut / PaperCut NG/MF | 2026-12-30 | 2027-01-02 | Unknown |
| CVE-2026-160616 | PaperCut / PaperCut NG/MF | 2026-12-30 | 2027-01-13 | Unknown |
| CVE-2026-160618 | PaperCut / NG/MF | 2026-12-30 | 2027-01-13 | Unknown |
| CVE-2026-160619 | PaperCut / MF | 2026-12-30 | 2027-01-02 | Unknown |
| CVE-2026-161211 | Validator / Nu.Validator | 2026-12-29 | 2027-01-01 | Unknown |
| CVE-2026-52728 | pluginsGLPI / GenericObject | 2026-12-29 | 2027-01-01 | Unknown |
| CVE-2020-15175 | GLPI Project / Teclib / GLPI | 2026-12-29 | 2027-01-01 | Unknown |
| CVE-2026-149358 | CAREL / boss Supervisors | 2026-12-29 | 2027-01-01 | Unknown |
| CVE-2026-152654 | SonicWall / SMA1000 Appliances | 2026-12-28 | 2026-12-31 | Unknown |
| CVE-2026-139968 | Six Apart / Movable Type | 2026-12-28 | 2026-12-31 | Unknown |
| CVE-2026-155261 | Rocket Software / Rocket Terminal Emulator | 2026-12-28 | 2026-12-31 | Unknown |

---

*Total entries in CISA KEV catalog: 1882*