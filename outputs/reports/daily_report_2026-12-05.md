# Vulnerability Intelligence Report

**Date:** 2026-12-05  
**Generated:** 2026-12-05T16:49:32Z  

---

## Executive Summary

Our environment faces significant exposure across 227 high-severity vulnerabilities, including a critical CVSS 9.6 flaw in the Grav API plugin enabling potential server-side request forgery or credential theft. Six new CISA Known Exploited Vulnerabilities were added this week affecting Microsoft Azure APIM, Ping Identity PingIDM, Acronis Backup, and TYPO3 CMS, signaling active threat actor exploitation in the wild. Key risks include MFA bypass in ZITADEL, resource exhaustion in Zebra and Samba, privilege escalation in Graylog, and TLS enforcement bypass in SiYuan. Immediate prioritization of patching and compensating controls is required to reduce organizational risk.

---

## Risk Narrative

Threat actors are actively exploiting vulnerabilities in widely deployed enterprise platforms, as evidenced by six CISA KEV additions in seven days targeting backup, identity, CMS, and cloud API infrastructure. The CVSS 9.6 Grav API flaw and the ZITADEL MFA bypass represent critical authentication and access control failures that could enable full account takeover. Unauthenticated resource exhaustion vulnerabilities in Zebra increase denial-of-service risk to network infrastructure. Privilege management gaps in Graylog and TLS bypass in SiYuan expose sensitive data and administrative functions to unauthorized actors. Collectively, these vulnerabilities present material risk to business continuity, data confidentiality, and regulatory compliance.

---

## Prioritized Action Items

1. Immediately patch or mitigate CVE-2026-145025 (Grav API plugin, CVSS 9.6) to prevent header injection and credential compromise attacks.
2. Apply vendor patches for all six newly added CISA KEV entries affecting Azure APIM, Ping Identity PingIDM, Acronis Backup, and TYPO3 CMS within 24-48 hours per federal guidance.
3. Remediate CVE-2026-145022 (ZITADEL MFA bypass, CVSS 8.1) by upgrading to version 4.20.5 or later and auditing recent authenticator enrollments for unauthorized changes.
4. Address resource exhaustion vulnerabilities in Zebra (CVE-2026-145021, CVE-2026-145031) and Samba (CVE-2026-135109) by deploying patches and implementing rate-limiting controls.
5. Conduct a full audit of Graylog privilege configurations (CVE-2026-144463) and enforce TLS in SiYuan (CVE-2026-145020) to eliminate privilege escalation and plaintext authentication risks.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-135109 | 7.5 | 2026-12-04 | An **allocation of resources without limits or throttling** issue has been found in the dcesrv_samr_ChangePasswordUser4  |
| CVE-2026-144463 | 7.2 | 2026-12-04 | Graylog before 7.0.13 and 7.1.x before 7.1.9 contains an improper privilege management vulnerability in UsersResource (g |
| CVE-2026-144776 | 7.3 | 2026-12-04 | A security flaw has been discovered in toss es-toolkit up to 1.53.0. Affected by this vulnerability is the function temp |
| CVE-2026-145020 | 7.3 | 2026-12-04 | SiYuan from 3.8.7 before 3.8.11 contains a TLS enforcement bypass vulnerability that allows remote attackers to receive  |
| CVE-2026-145021 | 7.5 | 2026-12-04 | Zebra before 7.1.0 contains an uncontrolled resource consumption vulnerability that allows unauthenticated clients to ex |
| CVE-2026-145022 | 8.1 | 2026-12-04 | ZITADEL from 4.0.0 before 4.20.5 contains an MFA bypass vulnerability in Login V2 that allows attackers knowing a user's |
| CVE-2026-145025 | 9.6 | 2026-12-04 | Grav API plugin before 1.1.21 validates the client-supplied admin_base_url or Origin header with PHP parse_url() but pla |
| CVE-2026-145026 | 7.1 | 2026-12-04 | The wasmtime-wasi crate in Wasmtime before 36.0.22, 37.x through 48.x before 48.0.10, 49.x before 49.0.7, and 50.x befor |
| CVE-2026-145028 | 7.5 | 2026-12-04 | WWBN AVideo before 29.9.0 contains a missing authorization vulnerability in the public Roku feed (feed/index.php?roku=1) |
| CVE-2026-145031 | 7.5 | 2026-12-04 | Zebra zebrad before 7.1.0, zebra-consensus before 19.0.0, and zebra-network before 16.0.0 trust a downloaded block's coi |
| CVE-2026-145033 | 7.2 | 2026-12-04 | Grav from 1.7.0 before 1.7.53.11 contains a privilege escalation vulnerability that allows non-super-admin user managers |
| CVE-2026-145034 | 7.5 | 2026-12-04 | Zebra before 7.1.0 contains a denial of service vulnerability that allows a single malicious P2P peer to halt chain sync |
| CVE-2026-145038 | 8.3 | 2026-12-04 | SiYuan 3.8.8-alpha.4 before 3.8.11 contains a stored cross-site scripting vulnerability because the unused asset cleanup |
| CVE-2026-145039 | 9.0 | 2026-12-04 | SiYuan before 3.8.11 contains a stored cross-site scripting vulnerability in the protyle asset picker's renderAssetList, |
| CVE-2026-145040 | 9.8 | 2026-12-04 | WWBN AVideo before 29.9.0 contains a blind sql injection vulnerability that allows unauthenticated attackers to infer da |
| CVE-2026-145042 | 7.5 | 2026-12-04 | Zebra zebrad before 7.1.0 and zebra-state before 17.0.0 contain a memory exhaustion vulnerability because each non-final |
| CVE-2026-145043 | 7.1 | 2026-12-04 | Stoatchat through 0.16.1 contains a missing authorization vulnerability in the PATCH /servers/:server/members/:member en |
| CVE-2026-145051 | 9.8 | 2026-12-04 | WWBN AVideo before 29.9.0 contains an authentication bypass vulnerability in the LoginWordPress plugin that allows unaut |
| CVE-2026-145055 | 9.8 | 2026-12-04 | PraisonAI pip praisonai before 4.8.0, praisonaiagents and npm praisonai before 1.8.0, and praisonai-bot, praisonai-brows |
| CVE-2026-145060 | 7.5 | 2026-12-04 | pypdf before 7.1.1 contains a resource exhaustion vulnerability that allows attackers to cause large memory usage throug |
| CVE-2026-145061 | 8.5 | 2026-12-04 | Frappe before 15.127.1 and 16.0.0 before 16.60.1 contains an incorrect authorization vulnerability in email communicatio |
| CVE-2026-145062 | 8.8 | 2026-12-04 | SiYuan 3.8.10 before 3.8.11 fails to escape custom block attribute names from imported .sy.zip files in openFileAttr's a |
| CVE-2026-145069 | 7.5 | 2026-12-04 | Zebra zebrad before 7.1.0 and zebra-state before 17.0.0 treat any queued child of the last checkpoint-verified block as  |
| CVE-2026-145077 | 8.8 | 2026-12-04 | OpenClaw 2026.9.2 before 2026.10.33 and 2026.11.1 before 2026.11.4 contains an authorization bypass in delegation throug |
| CVE-2026-145078 | 7.5 | 2026-12-04 | SiYuan before 3.8.11 contains a stored cross-site scripting vulnerability because the transactions WebSocket push fails  |
| CVE-2026-145079 | 7.5 | 2026-12-04 | pypdf before 7.1.1 contains an uncontrolled resource consumption vulnerability that allows attackers to cause large memo |
| CVE-2026-145081 | 7.5 | 2026-12-04 | Zebra zebrad before 7.1.0, zebra-state before 17.0.0, and zebra-consensus before 19.0.0 lack any total bound or eviction |
| CVE-2026-145082 | 7.5 | 2026-12-04 | pypdf before 7.1.1 contains an uncontrolled resource consumption vulnerability that allows attackers to cause large memo |
| CVE-2026-145083 | 8.1 | 2026-12-04 | MONAI through 1.5.2 contains a path traversal vulnerability in download_large_files that allows attackers to write files |
| CVE-2026-145085 | 7.5 | 2026-12-04 | pypdf before 7.1.1 does not enforce cross-reference stream entry limits when parsing PDFs with hybrid cross-reference ta |
| CVE-2026-145088 | 8.1 | 2026-12-04 | Snipe-IT from 8.8.0 before 8.8.1 contains an authentication bypass vulnerability in the OIDC API bearer-token resolver t |
| CVE-2026-145091 | 7.5 | 2026-12-04 | pypdf before 7.1.1 contains a resource exhaustion vulnerability that allows attackers to trigger large memory usage thro |
| CVE-2026-145153 | 8.1 | 2026-12-04 | LangChain4j before 1.5.4-beta11, 1.11.12-beta19, 1.19.4-beta29, and 1.23.0-beta33 contains an injection vulnerability in |
| CVE-2026-145157 | 8.8 | 2026-12-04 | orange-orm before 5.6.1 contains an authorization bypass vulnerability that allows authenticated clients to override ser |
| CVE-2026-145164 | 7.5 | 2026-12-04 | domutils 2.8.0 before 4.1.0 contains a memory exhaustion vulnerability in getFeed() that allows remote attackers to cras |
| CVE-2026-145165 | 7.5 | 2026-12-04 | domutils 1.3.0 before 4.1.0 contains an inefficient algorithm in removeSubsets() that allows remote attackers to cause C |
| CVE-2026-145173 | 7.8 | 2026-12-04 | radare2 6.1.6 through 6.2.6 contains an OS command injection vulnerability that allows attackers to execute commands by  |
| CVE-2026-145179 | 8.2 | 2026-12-04 | StoreEngine plugin for WordPress before 2.7.1 contains a missing authorization vulnerability that exposes webhook signin |
| CVE-2026-145182 | 7.5 | 2026-12-04 | Mullvad gotatun 0.1.0 before 0.10.1 contains a denial of service vulnerability that allows unauthenticated remote attack |
| CVE-2026-145189 | 7.1 | 2026-12-04 | Wiki.js 3.0.0 before 3.3.0 contains an authorization bypass vulnerability in backend/api/assets.ts that allows authentic |
| CVE-2026-145191 | 7.5 | 2026-12-04 | ChronoFrame before 1.2.0 contains a missing authorization vulnerability in the single-setting settings API route that al |
| CVE-2026-45262 | 9.9 | 2026-12-04 | FacturaScripts is an open source accounting and invoicing software. Prior to version 2026.2, Core/Where.php::sqlColumn() |
| CVE-2026-45263 | 8.0 | 2026-12-04 | FacturaScripts is an open source accounting and invoicing software. Prior to version 2026.2, Core/Lib/Export/CSVExport.p |
| CVE-2026-45693 | 7.5 | 2026-12-04 | FacturaScripts is an open source accounting and invoicing software. Prior to version 2026.2, the static file controllers |
| CVE-2026-76768 | 7.0 | 2026-12-04 | Dell SCG 5.0 Appliance versions prior to 5.36.00.16 and Dell SCG 5.0 Application versions prior to 5.36.00.00, contain(s |
| CVE-2026-77456 | 8.1 | 2026-12-04 | OpenID4VP is an open-source credential parsing library for SD-JWT VC and mDOC/mDL formats. Prior to version 0.9.0, verif |
| CVE-2026-144337 | 9.3 | 2026-12-04 | osTicket before 1.17.9 and 1.18.0 before 1.18.5 contains an unauthenticated stored cross-site scripting vulnerability in |
| CVE-2026-144410 | 8.8 | 2026-12-04 | Emby Server is a personal media server. Prior to 4.10.2.0 and beta 4.11.0.9, an authenticated user can supply an empty o |
| CVE-2026-144412 | 7.5 | 2026-12-04 | GotaTun is a userspace WireGuard implementation in Rust. Prior to 0.10.0, an unauthenticated sender can deliver a UDP da |
| CVE-2026-77526 | 9.9 | 2026-12-04 | FacturaScripts is an open source accounting and invoicing software. From version 2025 to before version 2026.3, FacturaS |
| CVE-2026-115520 | 7.9 | 2026-12-04 | A flaw was found in crun. This vulnerability allows an attacker to achieve privilege escalation by supplying a malicious |
| CVE-2026-11705 | 8.8 | 2026-12-04 | On affected platforms running Arista EOS with Streaming Telemetry Agent (TerminAttr) configured to run as TerminAttrRW,  |
| CVE-2026-144813 | 7.5 | 2026-12-04 | A flaw has been found in Shenzhen Xiaopai Technology LC2310-CSD53 1.00.18. This affects an unknown part of the component |
| CVE-2026-144815 | 7.5 | 2026-12-04 | A flaw has been found in EZVIZ CS-C2C and CS-C6c 5.3. This impacts an unknown function of the component RTSP Service. Ex |
| CVE-2026-144817 | 7.5 | 2026-12-04 | A vulnerability was found in EZVIZ CS-C2C and CS-C6c 5.3. Affected by this vulnerability is an unknown functionality of  |
| CVE-2026-145259 | 8.1 | 2026-12-04 | RayLabsHQ gitea-mirror before 3.57.0 contains a missing authorization vulnerability in /api/auth/sso/register that allow |
| CVE-2026-92728 | 8.1 | 2026-12-04 | A heap out-of-bounds write flaw was found in GRUB2's DNS response parser. In recv_hook() (grub-core/net/dns.c), the addr |
| CVE-2026-144419 | 7.4 | 2026-12-04 | Istio is an open platform to connect, manage, and secure microservices. From 1.29.0 until 1.29.9, 1.30.6, and 1.31.2, Au |
| CVE-2026-144420 | 7.7 | 2026-12-04 | Istio is an open platform to connect, manage, and secure microservices. From 1.29.0 until 1.29.9, 1.30.6, and 1.31.2, in |
| CVE-2026-144884 | 10.0 | 2026-12-04 | A vulnerability was determined in D-Link DIR-505 1.10B02. The affected element is the function get_input_entries of the  |
| CVE-2026-144885 | 7.3 | 2026-12-04 | A vulnerability was identified in SourceCodester Secured E-Voting System 1.0. The impacted element is an unknown functio |
| CVE-2026-144886 | 7.3 | 2026-12-04 | A security flaw has been discovered in Kinkando Dormitory-Management-System fec1a4d56880483124294772e42369cb319ae99b/4a1 |
| CVE-2026-145238 | 7.7 | 2026-12-04 | Istio is an open platform to connect, manage, and secure microservices. From 1.30.0 until 1.30.8 and 1.31.4, parseAndVal |
| CVE-2026-145240 | 7.4 | 2026-12-04 | Istio is an open platform to connect, manage, and secure microservices. From 1.30.0 until 1.30.8 and 1.31.4, sidecar TPR |
| CVE-2026-145355 | 7.1 | 2026-12-04 | Turso AgentFS 0.4.0 through 0.6.4 contains a path traversal vulnerability that allows NFS clients to escape the overlay  |
| CVE-2026-145359 | 8.1 | 2026-12-04 | MCPJungle 0.1.11 through 0.4.7 contains a missing authentication vulnerability in the POST /init endpoint that allows un |
| CVE-2026-145360 | 7.4 | 2026-12-04 | bb-browser 0.12.0 through 0.14.2 contains a missing authentication vulnerability that allows remote attackers to invoke  |
| CVE-2026-145364 | 8.2 | 2026-12-04 | Istio is an open platform to connect, manage, and secure microservices. From 1.30.0 until 1.30.8 and 1.31.4, an operator |
| CVE-2026-145366 | 8.2 | 2026-12-04 | Istio is an open platform to connect, manage, and secure microservices. From 1.30.0 until 1.30.9, 1.31.5, and 1.32.1, Ex |
| CVE-2026-145367 | 7.7 | 2026-12-04 | Istio is an open platform to connect, manage, and secure microservices. From 1.30.0 until 1.30.9, 1.31.5, and 1.32.1, in |
| CVE-2026-145368 | 7.7 | 2026-12-04 | Istio is an open platform to connect, manage, and secure microservices. From 1.30.0 until 1.30.9, 1.31.5, and 1.32.1, an |
| CVE-2026-145370 | 7.7 | 2026-12-04 | Istio is an open platform to connect, manage, and secure microservices. Prior to 1.30.9, 1.31.5, and 1.32.1, getRemoteCo |
| CVE-2026-145371 | 7.7 | 2026-12-04 | Istio is an open platform to connect, manage, and secure microservices. From 1.30.0 until 1.30.9, 1.31.5, and 1.32.1, in |
| CVE-2026-145372 | 7.7 | 2026-12-04 | Istio is an open platform to connect, manage, and secure microservices. From 1.30.0 until 1.30.9, 1.31.5, and 1.32.1, wh |
| CVE-2026-144497 | 7.5 | 2026-12-05 | Chaptarr before 0.9.999 contains an authentication bypass vulnerability that allows remote attackers to access the UI by |
| CVE-2026-144912 | 7.3 | 2026-12-05 | A vulnerability was detected in SourceCodester Online Clothing Store 1.0. This vulnerability affects unknown code of the |
| CVE-2026-116760 | 7.2 | 2026-12-05 | The The Plus Addons for Elementor – Mega Menu, Header Footer, Post Grid, AI Widgets & Templates plugin for WordPress is  |
| CVE-2026-129138 | 7.2 | 2026-12-05 | The Fluent Forms – Customizable Contact Forms, Survey, Quiz, & Conversational Form Builder plugin for WordPress is vulne |
| CVE-2026-138502 | 7.5 | 2026-12-05 | Improper Control of Filename for Include/Require Statement in PHP Program ('PHP Remote File Inclusion') vulnerability in |
| CVE-2026-141017 | 7.6 | 2026-12-05 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Xtemos WoodMart wo |
| CVE-2026-144914 | 7.3 | 2026-12-05 | A vulnerability has been found in Youzan ZanProxy 5.0.0/5.1.0. Impacted is the function getDataFilePath of the file src/ |
| CVE-2026-118203 | 7.5 | 2026-12-05 | The Events Manager – Calendar, Bookings, Tickets, Appointments and more! plugin for WordPress is vulnerable to Sensitive |
| CVE-2026-129331 | 7.2 | 2026-12-05 | The WPLP Cookie Consent – Cookie Banner & Consent Management for GDPR, CCPA & Google Consent Mode plugin for WordPress i |
| CVE-2026-133402 | 7.2 | 2026-12-05 | The Events Manager plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the '#_CONTACTNAME', '#_CONTACT |
| CVE-2026-136895 | 7.5 | 2026-12-05 | The Arigato Autoresponder and Newsletter plugin for WordPress is vulnerable to blind SQL Injection via the 'wpforms[fiel |
| CVE-2026-137040 | 7.2 | 2026-12-05 | The 우커머스 포트원 플러그인 (국내 모든 PG를 한 번에) plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'reason' pa |
| CVE-2026-137047 | 7.2 | 2026-12-05 | The Click to Chat – HoliThemes plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'position' para |
| CVE-2026-137146 | 7.2 | 2026-12-05 | The ELEX WooCommerce Request a Quote plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'order_co |
| CVE-2026-137980 | 7.5 | 2026-12-05 | undici is an HTTP client for Node.js. In versions 7.0.0 through 7.30.3 and 8.0.0 through 8.14.0, the built-in cache stor |
| CVE-2026-137987 | 7.5 | 2026-12-05 | undici is an HTTP client for Node.js. In versions 7.17.0 through 7.30.3 and 8.0.0 through 8.14.0, a malicious or comprom |
| CVE-2026-138000 | 7.5 | 2026-12-05 | undici is an HTTP client for Node.js. In versions 8.12.0 through 8.14.0, when an application composes the retry intercep |
| CVE-2026-139829 | 7.5 | 2026-12-05 | undici is an HTTP client for Node.js. In versions 7.0.0 through 7.30.3 and 8.0.0 through 8.14.0, when an application use |
| CVE-2026-139849 | 7.4 | 2026-12-05 | undici is an HTTP client for Node.js. In versions 6.14.0 through 6.29.1, 7.0.0 through 7.30.3, and 8.0.0 through 8.14.0, |
| CVE-2026-141996 | 7.4 | 2026-12-05 | undici is an HTTP client for Node.js. In versions 6.8.0 through 6.29.1, 7.0.0 through 7.30.3, and 8.0.0 through 8.14.0,  |
| CVE-2026-141997 | 7.5 | 2026-12-05 | undici is an HTTP client for Node.js. In versions 6.26.0 through 6.29.1, 7.26.0 through 7.30.3, and 8.3.0 through 8.4.0, |
| CVE-2026-142509 | 7.2 | 2026-12-05 | The InPost PL plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'extensions.inpost.inpost-parcel |
| CVE-2026-142640 | 9.8 | 2026-12-05 | The FireBox – WooCommerce Popup Builder, Exit Intent Popup, Email Optin & Cart Abandonment plugin for WordPress is vulne |
| CVE-2026-142685 | 9.8 | 2026-12-05 | The Essential Widgets plugin for WordPress is vulnerable to Privilege Escalation via Administrator Account Takeover in a |
| CVE-2026-144916 | 7.3 | 2026-12-05 | A vulnerability was determined in eosphoros-ai DB-GPT up to 0.8.3. The impacted element is an unknown function of the fi |
| CVE-2026-97018 | 7.2 | 2026-12-05 | The Events Manager – Calendar, Bookings, Tickets, Appointments and more! plugin for WordPress is vulnerable to Stored Cr |
| CVE-2026-133890 | 7.4 | 2026-12-05 | undici is an HTTP client for Node.js. In versions 7.30.1 through 7.30.3 and 8.12.2 through 8.14.0, the fix for the cross |
| CVE-2026-130620 | 8.8 | 2026-12-05 | Deserialization of Untrusted Data vulnerability in Zephyr Project Manager Zephyr Project Manager zephyr-project-manager  |
| CVE-2026-131736 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in HTMega HT Mega ht- |
| CVE-2026-134943 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Creative-Solutions |
| CVE-2026-134975 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in RSJoomla! RSFirewa |
| CVE-2026-135925 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Datasolution AcyMa |
| CVE-2026-135934 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Stéphane Bouey Fal |
| CVE-2026-135987 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Awesomemotive Next |
| CVE-2026-135988 | 7.5 | 2026-12-05 | Insertion of Sensitive Information Into Sent Data vulnerability in Datasolution AcyMailing SMTP Newsletter acymailing al |
| CVE-2026-136008 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Bold Grid Post and |
| CVE-2026-136014 | 8.8 | 2026-12-05 | Deserialization of Untrusted Data vulnerability in Booking Activities Team Booking Activities booking-activities allows  |
| CVE-2026-136016 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Aman NextMove Lite |
| CVE-2026-136019 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Royal Bard bard |
| CVE-2026-136020 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in BlazeThemes Digita |
| CVE-2026-136024 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Motov.net Ebook St |
| CVE-2026-136031 | 7.5 | 2026-12-05 | Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability in theMarketer theMarketer  |
| CVE-2026-136032 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Premio Quick 301 R |
| CVE-2026-136037 | 9.3 | 2026-12-05 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Evgeny Viner EvoLv |
| CVE-2026-136045 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Nks wordpress vert |
| CVE-2026-136062 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Roland Murg WP Boo |
| CVE-2026-136064 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Supsystic Photo Ga |
| CVE-2026-136068 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Nks Post Sliders & |
| CVE-2026-136069 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in iConvert iConvert  |
| CVE-2026-136070 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in dFactory Responsiv |
| CVE-2026-136080 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Bestwebsoft Profil |
| CVE-2026-136081 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in ExtendThemes One P |
| CVE-2026-136084 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Dylan Kuhn  Geo Ma |
| CVE-2026-136093 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Nks Video Grid vid |
| CVE-2026-136099 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Brainstorm Force V |
| CVE-2026-136100 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Acato Branded Soci |
| CVE-2026-136103 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in QuantumCloud ChatB |
| CVE-2026-136105 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Estatik Estatik es |
| CVE-2026-136106 | 8.8 | 2026-12-05 | Cross-Site Request Forgery (CSRF) vulnerability in WP ManageNinja LLC FluentCommunity fluent-community allows Cross Site |
| CVE-2026-137885 | 8.8 | 2026-12-05 | Cross-Site Request Forgery (CSRF) vulnerability in Brainstorm Force SureDonation &#8211; Donation Forms, Fundraising Cam |
| CVE-2026-137920 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Nks Full Width Ban |
| CVE-2026-137950 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Nks WP Responsive  |
| CVE-2026-138123 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in MailUp MailUp for  |
| CVE-2026-138124 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Jeff Sterup Plugin |
| CVE-2026-138125 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in LuckyWP LuckyWP Ta |
| CVE-2026-138126 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Delight Star Inc.  |
| CVE-2026-138129 | 8.8 | 2026-12-05 | Deserialization of Untrusted Data vulnerability in Creator LMS Creator LMS creatorlms allows Object Injection.This issue |
| CVE-2026-138130 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Knit Pay UPI QR Co |
| CVE-2026-138142 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Bosa Themes Bosa b |
| CVE-2026-138321 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Magepeople inc. Ta |
| CVE-2026-138325 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Elchanan Levavi Ai |
| CVE-2026-138451 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in g5theme Essential  |
| CVE-2026-138452 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WPClever WPC AJAX  |
| CVE-2026-138479 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Booknetic Bookneti |
| CVE-2026-138480 | 9.3 | 2026-12-05 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Booknetic Bookneti |
| CVE-2026-138483 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Desk Flexible P |
| CVE-2026-138496 | 7.5 | 2026-12-05 | Missing Authorization vulnerability in PluginUs.Net MDTF wp-meta-data-filter-and-taxonomy-filter allows Exploiting Incor |
| CVE-2026-138498 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in NSquared Simply Sc |
| CVE-2026-138499 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WPFactory Product  |
| CVE-2026-138506 | 7.5 | 2026-12-05 | Insertion of Sensitive Information Into Sent Data vulnerability in MultiVendorX MultiVendorX dc-woocommerce-multi-vendor |
| CVE-2026-138508 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in CyberChimps Respon |
| CVE-2026-138511 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in e4jvikwp VikBookin |
| CVE-2026-138520 | 9.8 | 2026-12-05 | Improper Control of Filename for Include/Require Statement in PHP Program ('PHP Remote File Inclusion') vulnerability in |
| CVE-2026-138530 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in pimwick PW WooComm |
| CVE-2026-138535 | 7.7 | 2026-12-05 | Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability in VideoWhisper.com Video S |
| CVE-2026-138540 | 9.8 | 2026-12-05 | Deserialization of Untrusted Data vulnerability in Gravity Wiz GP Populate Anything gp-populate-anything allows Object I |
| CVE-2026-138543 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Visual Composer Vi |
| CVE-2026-138544 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Travel Engine W |
| CVE-2026-138545 | 9.3 | 2026-12-05 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in CRM Perks Contact  |
| CVE-2026-140992 | 9.8 | 2026-12-05 | Deserialization of Untrusted Data vulnerability in ThemeREX Flexify flexify allows Object Injection.This issue affects F |
| CVE-2026-140994 | 7.3 | 2026-12-05 | Improper Control of Filename for Include/Require Statement in PHP Program ('PHP Remote File Inclusion') vulnerability in |
| CVE-2026-140995 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Wasiliy Strecker C |
| CVE-2026-140997 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in DBAR Productions V |
| CVE-2026-140998 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WPDeveloper Essent |
| CVE-2026-140999 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Wasiliy Strecker C |
| CVE-2026-141000 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in OptiUser Opti-Beha |
| CVE-2026-141005 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in ELEXtensions ELEX  |
| CVE-2026-141018 | 7.5 | 2026-12-05 | Insertion of Sensitive Information into Externally-Accessible File or Directory vulnerability in InstaWP InstaMigrate in |
| CVE-2026-141023 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in accessiBe Web Acce |
| CVE-2026-141047 | 9.8 | 2026-12-05 | Deserialization of Untrusted Data vulnerability in Tribulant Software Newsletters newsletters-lite allows Object Injecti |
| CVE-2026-141050 | 9.8 | 2026-12-05 | Improper Control of Filename for Include/Require Statement in PHP Program ('PHP Remote File Inclusion') vulnerability in |
| CVE-2026-141052 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in OwnerRez, Inc Owne |
| CVE-2026-141054 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Plover Plover K |
| CVE-2026-141060 | 9.4 | 2026-12-05 | Improper Control of Generation of Code ('Code Injection') vulnerability in OnTheGoSystems WooCommerce Multilingual & Mul |
| CVE-2026-141062 | 7.5 | 2026-12-05 | Missing Authorization vulnerability in WPFunnels Team WPFunnels wpfunnels allows Exploiting Incorrectly Configured Acces |
| CVE-2026-81147 | 7.1 | 2026-12-05 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Neutralization of Argu |
| CVE-2026-81216 | 8.6 | 2026-12-05 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains a Use of Hard-coded Credentials vu |
| CVE-2026-81219 | 7.5 | 2026-12-05 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Incomplete List of Disallowed I |
| CVE-2026-134721 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in properfraction Pro |
| CVE-2026-135940 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Alimir WP ULike wp |
| CVE-2026-135956 | 8.8 | 2026-12-05 | Deserialization of Untrusted Data vulnerability in ThimPress LearnPress learnpress allows Object Injection.This issue af |
| CVE-2026-135990 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Awesomemotive Envi |
| CVE-2026-135996 | 8.8 | 2026-12-05 | Cross-Site Request Forgery (CSRF) vulnerability in NSquared Simply Schedule Appointments simply-schedule-appointments al |
| CVE-2026-135997 | 8.8 | 2026-12-05 | Deserialization of Untrusted Data vulnerability in ShortPixel Enable Media Replace enable-media-replace allows Object In |
| CVE-2026-136002 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Brainstorm Force S |
| CVE-2026-136015 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in HamidReza Yazdani  |
| CVE-2026-136021 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Softaculous SiteSE |
| CVE-2026-136026 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Liquid Web / Stell |
| CVE-2026-136028 | 8.1 | 2026-12-05 | Incorrect Privilege Assignment vulnerability in Liquid Web / StellarWP GiveWP give allows Privilege Escalation.This issu |
| CVE-2026-136046 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Liquid Web / Stell |
| CVE-2026-136047 | 8.8 | 2026-12-05 | Cross-Site Request Forgery (CSRF) vulnerability in Code Snippets Pro Code Snippets code-snippets allows Cross Site Reque |
| CVE-2026-136049 | 9.1 | 2026-12-05 | Weak Authentication vulnerability in ShopApper Mobile App for WooCommerce mobile-app-for-woocommerce allows Authenticati |
| CVE-2026-136052 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in LatePoint LatePoin |
| CVE-2026-136071 | 9.8 | 2026-12-05 | Incorrect Privilege Assignment vulnerability in Tim's Solutions Tim’s Nextcloud SSO OAuth2 tims-nextcloud-sso-oauth2 all |
| CVE-2026-136107 | 8.8 | 2026-12-05 | Cross-Site Request Forgery (CSRF) vulnerability in weDevs Dokan dokan-lite allows Cross Site Request Forgery.This issue  |
| CVE-2026-138057 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Jegtheme Jeg Kit f |
| CVE-2026-138127 | 7.5 | 2026-12-05 | Missing Authorization vulnerability in Softaculous FormLayer formlayer allows Exploiting Incorrectly Configured Access C |
| CVE-2026-138320 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in CusRev Customer Re |
| CVE-2026-138449 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Desk Flexible C |
| CVE-2026-138459 | 8.6 | 2026-12-05 | Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability in Everest Forms Everest Fo |
| CVE-2026-138472 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Brainstorm Force P |
| CVE-2026-138482 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Omnisend Email Mar |
| CVE-2026-138488 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Unlimited Elements |
| CVE-2026-138504 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WPFactory Product  |
| CVE-2026-141002 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Brainstorm Force M |
| CVE-2026-141019 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Igor Funa Ad Inser |
| CVE-2026-141066 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Mohammed Kaludi AM |
| CVE-2026-144181 | 8.8 | 2026-12-05 | Deserialization of Untrusted Data vulnerability in VibeThemes Inc. VibeBP vibebp allows Object Injection.This issue affe |
| CVE-2026-144489 | 7.5 | 2026-12-05 | Teleport 15.4.0 before 17.7.30 and 18.x before 18.11.3 contain an uncontrolled memory allocation vulnerability in websoc |
| CVE-2026-145556 | 8.1 | 2026-12-05 | SiYuan before 3.9.0-alpha.14 contains a stored cross-site scripting vulnerability in the Inbox dock that allows attacker |
| CVE-2026-145558 | 8.6 | 2026-12-05 | WuKongIM 2.0.8-20241129 through 2.2.5-20260422 contains an authentication bypass vulnerability that allows unauthenticat |
| CVE-2026-81233 | 7.7 | 2026-12-05 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains a Download of Code Without Integri |
| CVE-2026-144937 | 9.9 | 2026-12-05 | A vulnerability has been found in Tenda AC5 03.03.14.11. Affected is the function app_set_ucloud_info_manage_en of the c |
| CVE-2026-144939 | 8.8 | 2026-12-05 | A vulnerability was found in Tenda AC5 03.03.14.11. Affected by this vulnerability is the function app_set_ucloud_info_c |
| CVE-2026-145571 | 7.4 | 2026-12-05 | Mesop before 1.3.5 contains a class-level attribute pollution vulnerability in _recursive_update_dataclass_from_json_obj |
| CVE-2026-145572 | 8.2 | 2026-12-05 | Verbb Formie for Craft CMS 1.4.22 before 1.7.0, 2.x before 2.2.34, and 3.x before 3.1.37 contains a server-side template |
| CVE-2026-136050 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Bold Grid W3 Total |
| CVE-2026-141014 | 7.1 | 2026-12-05 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Exactly WWW LLC EW |
| CVE-2026-141056 | 9.8 | 2026-12-05 | Deserialization of Untrusted Data vulnerability in ExpressTech Quiz And Survey Master quiz-master-next allows Object Inj |
| CVE-2026-141061 | 7.5 | 2026-12-05 | Missing Authorization vulnerability in WPFunnels Team WPFunnels wpfunnels allows Exploiting Incorrectly Configured Acces |
| CVE-2026-141087 | 8.8 | 2026-12-05 | Cross-Site Request Forgery (CSRF) vulnerability in WPFunnels Team Mail Mint mail-mint allows Cross Site Request Forgery. |
| CVE-2026-144988 | 10.0 | 2026-12-05 | A vulnerability has been found in TOTOLINK CA1200-PoE 5.9c.3994_B20190326. This affects the function Form_Login of the f |
| CVE-2026-144990 | 10.0 | 2026-12-05 | A vulnerability was found in TOTOLINK CA1200-PoE 5.9c.3994_B20190326. This impacts the function NTPSyncWithHost in the l |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-139934 | Microsoft / Azure API Management (APIM) | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-80325 | Ping Identity / PingIDM | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-80326 | Ping Identity / PingIDM | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-87887 | Acronis / Acronis Backup | 2026-12-03 | 2026-12-17 | Unknown |
| CVE-2026-125160 | TYPO3 / TYPO3 CMS | 2026-11-30 | 2026-12-14 | Unknown |
| CVE-2026-61500 | Rejetto / HTTP File Server (HFS) | 2026-11-30 | 2026-12-03 | Unknown |

---

*Total entries in CISA KEV catalog: 1814*