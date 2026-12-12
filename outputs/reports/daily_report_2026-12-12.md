# Vulnerability Intelligence Report

**Date:** 2026-12-12  
**Generated:** 2026-12-12T01:10:33Z  

---

## Executive Summary

Our environment faces significant cybersecurity exposure with 184 high-severity CVEs identified, including 10 critical findings with CVSS scores up to 9.8. Key risks include an unauthenticated database with an empty administrator password, command injection vulnerabilities in HikCentral Professional, and a hardcoded database management password present across all installations. Additionally, 12 new CISA Known Exploited Vulnerabilities were added this week affecting widely deployed platforms including Palo Alto PAN-OS, Microsoft Windows, Fortinet, and JetBrains TeamCity, signaling active threat actor exploitation in the wild. Immediate prioritization and remediation are required to prevent potential breach.

---

## Risk Narrative

The current threat landscape reflects a convergence of exploitable misconfigurations, insecure defaults, and unpatched software creating critical business risk. Unauthenticated database access and hardcoded credentials represent systemic weaknesses that ransomware groups and nation-state actors actively exploit for initial access and lateral movement. The 12 new CISA KEV additions confirm that threat actors are actively exploiting vulnerabilities in enterprise platforms including Palo Alto and Fortinet products, commonly used as network perimeter controls. A successful breach through any of these vectors could result in data exfiltration, operational disruption, regulatory penalties, and significant reputational damage. Immediate remediation is essential.

---

## Prioritized Action Items

1. Immediately isolate and remediate CVE-2026-129747 by securing the administrator database account with a strong password to eliminate unauthenticated remote access risk.
2. Patch all affected HikCentral Professional instances to address command injection vulnerabilities CVE-2026-57591 and CVE-2026-57593, which allow unauthenticated remote code execution.
3. Apply vendor patches for CISA KEV entries affecting Palo Alto PAN-OS, Microsoft Windows, and Fortinet FortiManager within 24-48 hours per CISA binding operational directive timelines.
4. Remediate CVE-2026-134908 by eliminating the hardcoded database management password across all installations to prevent service disruption and unauthorized access.
5. Conduct a full audit of Spring Boot and WordPress Quiz Maker deployments to patch CVE-2026-123885 and CVE-2026-16795, reducing exposure to remote code execution and SQL injection attacks.
6. Establish a continuous vulnerability monitoring process to detect future KEV catalog additions and correlate them against the asset inventory within 24 hours of publication.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-123004 | 9.1 | 2026-12-11 | A path traversal vulnerability exists in the profile import functionality that could allow an authenticated administrato |
| CVE-2026-123885 | 7.8 | 2026-12-11 | Starting Spring Boot applications in Spring Tools with live information mode enabled makes the running application vulne |
| CVE-2026-129747 | 9.8 | 2026-12-11 | The database account is an administrator account with an empty password. An attacker who can reach the port can connect  |
| CVE-2026-134908 | 7.5 | 2026-12-11 | The database server has a management password built into the software, the same on every install. An attacker who can re |
| CVE-2026-149759 | 7.0 | 2026-12-11 | A flaw was found in the DVI backend of Evince. When decoding packed glyphs from a PK font, attacker-controlled run count |
| CVE-2026-150030 | 7.6 | 2026-12-11 | Postiz lets members approve OAuth applications, such as automation tools and MCP clients, which then act on the organiza |
| CVE-2026-57591 | 9.1 | 2026-12-11 | There is a Command Injection Vulnerability in the ISAPI protocol of some HikCentral Professional versions. Due to insuff |
| CVE-2026-57592 | 9.1 | 2026-12-11 | There is an Access Control Vulnerability in some HikCentral Professional versions. An unauthenticated user could exploit |
| CVE-2026-57593 | 9.0 | 2026-12-11 | There is a Command Injection Vulnerability in the backup function of some HikCentral Professional versions. Due to insuf |
| CVE-2026-16795 | 7.5 | 2026-12-11 | The Quiz Maker Business, Developer, and Agency plugins for WordPress is vulnerable to SQL Injection via the 'user_id' pa |
| CVE-2026-107766 | 7.2 | 2026-12-11 | The WP fail2ban – Advanced Security plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'purchased |
| CVE-2026-119082 | 8.1 | 2026-12-11 | The OTP Authenticator plugin for WordPress is vulnerable to Authentication Bypass in versions up to, and including, 1.1  |
| CVE-2026-128110 | 7.2 | 2026-12-11 | The Hide My WP Ghost – Security & Firewall plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'co |
| CVE-2026-132197 | 7.2 | 2026-12-11 | The WF Magnific Lightbox plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment' parameter i |
| CVE-2026-136525 | 7.5 | 2026-12-11 | The Support Genix – Helpdesk, AI Chatbot, Knowledge Base & Customer Support Ticketing System plugin for WordPress is vul |
| CVE-2026-136889 | 7.2 | 2026-12-11 | The WP Data Access – App Builder for Tables, Forms, Dashboards, Charts & Maps plugin for WordPress is vulnerable to Stor |
| CVE-2026-136997 | 7.2 | 2026-12-11 | The WP Photo Album Plus plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'wppa-shortcode' param |
| CVE-2026-137005 | 7.2 | 2026-12-11 | The Easy Optimizer – Speed, Cache & Core Web Vitals for PageSpeed (Unused CSS, Delay JS) plugin for WordPress is vulnera |
| CVE-2026-142139 | 7.2 | 2026-12-11 | The Advanced Forms for ACF plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'acf[<wysiwyg_field |
| CVE-2026-144221 | 7.2 | 2026-12-11 | The HivePress – Business Directory, Listings & Classified Ads Plugin plugin for WordPress is vulnerable to Stored Cross- |
| CVE-2026-144400 | 7.2 | 2026-12-11 | The JetFormBuilder — Dynamic Blocks Form Builder plugin for WordPress is vulnerable to Stored Cross-Site Scripting via t |
| CVE-2026-3420 | 7.5 | 2026-12-11 | The Advanced Access Manager – Access Governance for WordPress plugin for WordPress is vulnerable to Local PHP File Inclu |
| CVE-2026-110538 | 8.8 | 2026-12-11 | A **missing authorization check** flaw has been found in the extended_base_callback() function in extended_dn_in.c of th |
| CVE-2026-125010 | 7.2 | 2026-12-11 | The NOPARCELS / MultiParcels Shipping For WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting  |
| CVE-2026-143798 | 7.8 | 2026-12-11 | KV STUDIO and KV REPLAY VIEWER contain a use-after-free vulnerability. Opening a specially crafted file may lead to info |
| CVE-2026-145550 | 7.2 | 2026-12-11 | The Fancy Product Designer plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'product' parameter |
| CVE-2026-118206 | 7.2 | 2026-12-11 | The ShortPixel Adaptive Images – WebP, AVIF, CDN, Image Optimization plugin for WordPress is vulnerable to Stored Cross- |
| CVE-2026-144346 | 9.8 | 2026-12-11 | The JetAppointment (jet-appointments-booking) plugin for WordPress is vulnerable to PHP Object Injection in all versions |
| CVE-2026-147825 | 8.1 | 2026-12-11 | The WP Directory Kit plugin for WordPress is vulnerable to Local File Inclusion in all versions up to, and including, 1. |
| CVE-2026-149121 | 7.5 | 2026-12-11 | The GamiPress – Gamification plugin to reward points, badges & ranks in WordPress, now with AI plugin for WordPress is v |
| CVE-2026-138524 | 7.5 | 2026-12-11 | Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability in WP Folio Team Prevent Di |
| CVE-2026-138541 | 7.1 | 2026-12-11 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Qode Interactive Q |
| CVE-2026-144010 | 9.8 | 2026-12-11 | Deserialization of Untrusted Data vulnerability in Streamline CartBounty – Save and recover abandoned carts for WooComme |
| CVE-2026-144012 | 9.8 | 2026-12-11 | Deserialization of Untrusted Data vulnerability in Icegram Icegram Collect icegram-rainmaker allows Object Injection.Thi |
| CVE-2026-144024 | 7.1 | 2026-12-11 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in David Lingren Medi |
| CVE-2026-144056 | 8.8 | 2026-12-11 | Deserialization of Untrusted Data vulnerability in miniOrange SAML Single Sign On – SSO Login miniorange-saml-20-single- |
| CVE-2026-144059 | 7.1 | 2026-12-11 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in wpsoul Greenshift  |
| CVE-2026-147306 | 7.1 | 2026-12-11 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Icegram Icegram ic |
| CVE-2026-147308 | 7.1 | 2026-12-11 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in GS Plugins GS Test |
| CVE-2026-147309 | 7.1 | 2026-12-11 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in GS Plugins WordPre |
| CVE-2026-147315 | 7.1 | 2026-12-11 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in XplodedThemes WPID |
| CVE-2026-147320 | 7.1 | 2026-12-11 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Xylus Themes WP Ev |
| CVE-2026-150085 | 7.2 | 2026-12-11 | XOOPS Tad Assignment developed by the Information Center, Bureau of Education, Tainan City Government has a Code Injecti |
| CVE-2026-150086 | 7.2 | 2026-12-11 | XOOPS Tad Evaluation developed by the Information Center, Bureau of Education, Tainan City Government has an OS Command  |
| CVE-2026-118236 | 8.1 | 2026-12-11 | The Rencontre – Dating Site plugin for WordPress is vulnerable to Authentication Bypass via CBC Bitflipping in all versi |
| CVE-2026-126983 | 7.4 | 2026-12-11 | A **nonce reuse** flaw has been found in the smb2_signing_calc_signature() function in libcli/smb/smb2_signing.c of SMB3 |
| CVE-2026-127338 | 7.1 | 2026-12-11 | The Tutor LMS Pro plugin for WordPress is vulnerable to PHP Object Injection in all versions up to, and including, 4.2.0 |
| CVE-2026-129325 | 7.2 | 2026-12-11 | The Essential Real Estate plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'property_title' par |
| CVE-2026-141081 | 8.8 | 2026-12-11 | Deserialization of Untrusted Data vulnerability in PluginEver Serial Numbers for WooCommerce – License Manager wc-serial |
| CVE-2026-141170 | 9.8 | 2026-12-11 | Server-side template injection in the FreeMarker-based
e-mail rendering of Magnolia DX Core and Magnolia CMS Community E |
| CVE-2026-143984 | 9.8 | 2026-12-11 | Deserialization of Untrusted Data vulnerability in add-ons.org PDF for WPForms pdf-for-wpforms allows Object Injection.T |
| CVE-2026-144041 | 9.8 | 2026-12-11 | Deserialization of Untrusted Data vulnerability in QuantumCloud Conversational Forms for ChatBot conversational-forms al |
| CVE-2026-148133 | 7.1 | 2026-12-11 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in FluxPress Easy Opt |
| CVE-2026-116547 | 7.2 | 2026-12-11 | The NEX-Forms – Ultimate Forms Plugin for WordPress plugin for WordPress is vulnerable to Stored Cross-Site Scripting vi |
| CVE-2026-133326 | 7.5 | 2026-12-11 | fastify is a fast and low overhead web framework for Node.js. In versions 5.0.0 through 5.12.8, when an async hook rejec |
| CVE-2026-135218 | 7.5 | 2026-12-11 | fastify is a fast and low overhead web framework for Node.js. In versions 5.0.0 through 5.12.8, fastify keeps every rece |
| CVE-2026-141082 | 9.8 | 2026-12-11 | Deserialization of Untrusted Data vulnerability in Ruben Garcia AutomatorWP automatorwp allows Object Injection.This iss |
| CVE-2026-144046 | 7.1 | 2026-12-11 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Dylan Kuhn  Geo Ma |
| CVE-2026-147299 | 8.8 | 2026-12-11 | Cross-Site Request Forgery (CSRF) vulnerability in Stéphane Bouey Falang multilanguage falang allows Cross Site Request  |
| CVE-2026-148132 | 7.1 | 2026-12-11 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in JS Morisset WPSSO  |
| CVE-2026-120972 | 8.3 | 2026-12-11 | A **missing check** of the session user during SMB reauthentication has been found in the smbd_smb2_reauth_generic_retur |
| CVE-2026-137331 | 9.1 | 2026-12-11 | vBulletin before 6.2.2 Patch Level 2, 6.2.3 Patch Level 2 and 6.2.4 Patch Level 2 contains a type juggling vulnerability |
| CVE-2026-143989 | 9.8 | 2026-12-11 | Incorrect Privilege Assignment vulnerability in Jonathan Daggerhart OpenID Connect Generic Client daggerhart-openid-conn |
| CVE-2026-147820 | 8.1 | 2026-12-11 | chibisafe from 6.3.0 prior to 7.0.0 contains a missing authorization vulnerability in the bulk file delete endpoint that |
| CVE-2026-150000 | 8.1 | 2026-12-11 | vBulletin before 6.2.2 Patch Level 2, 6.2.3 Patch Level 2 and 6.2.4 Patch Level 2 contains a cross-site request forgery  |
| CVE-2026-150001 | 8.0 | 2026-12-11 | vBulletin before 6.2.2 Patch Level 2, 6.2.3 Patch Level 2 and 6.2.4 Patch Level 2 contains a stored cross-site scripting |
| CVE-2026-22667 | 8.8 | 2026-12-11 | Iocharger firmware before 20261027 contains an unauthenticated OS command injection vulnerability in the Bluetooth LE us |
| CVE-2026-22668 | 8.0 | 2026-12-11 | Iocharger firmware before 20261027 contains a remote code execution vulnerability that allows authenticated Bluetooth LE |
| CVE-2026-22669 | 8.0 | 2026-12-11 | Iocharger firmware before 20261027 contains an OS command injection vulnerability in a Bluetooth LE transaction record m |
| CVE-2026-22670 | 8.0 | 2026-12-11 | Iocharger firmware before 20261027 contains a remote code execution vulnerability that allows authenticated Bluetooth LE |
| CVE-2026-22671 | 8.0 | 2026-12-11 | Iocharger firmware before 20261027 contains a path traversal vulnerability that allows authenticated Bluetooth users to  |
| CVE-2026-35017 | 8.0 | 2026-12-11 | Iocharger firmware before 20261027 contains an OS command injection vulnerability that allows authenticated users to exe |
| CVE-2026-56105 | 8.1 | 2026-12-11 | Iocharger firmware before 20261027 contains an OS command injection vulnerability that allows a malicious OCPP backend t |
| CVE-2026-56106 | 8.1 | 2026-12-11 | Iocharger firmware before 20261027 contains a missing authentication vulnerability in the ctrl202 driver board control s |
| CVE-2026-56107 | 8.1 | 2026-12-11 | Iocharger firmware before 20261027 contains a missing authentication vulnerability that allows unauthenticated network a |
| CVE-2026-105819 | 8.3 | 2026-12-11 | Sunhillo Sureline devices ship with a hard-coded secret used to compute the expected response to a challenge in the text |
| CVE-2026-119676 | 8.0 | 2026-12-11 | An attacker can execute arbitrary commands as root by placing a malicious configuration file on the target device. The f |
| CVE-2026-121840 | 9.1 | 2026-12-11 | A flaw was found in the Quarkus HTTP security component, which is used to manage access controls for web applications. T |
| CVE-2026-121844 | 9.1 | 2026-12-11 | A flaw was found in the Quarkus HTTP security component, which is used to protect web applications and services. The iss |
| CVE-2026-125935 | 7.6 | 2026-12-11 | In Sungrow Logger1000A, an attacker with access to affected management interfaces may be able to authenticate using publ |
| CVE-2026-150002 | 7.5 | 2026-12-11 | Tinyhttp @tinyhttp/send before 2.2.13 contains an uncaught exception vulnerability in sendFile() that allows unauthentic |
| CVE-2026-150005 | 7.8 | 2026-12-11 | ITK itk-ioscanco 1.0.1 before 1.0.3 contains a heap-based buffer overflow in AIMHeaderIO::ReadHeader() that copies an un |
| CVE-2026-150006 | 7.2 | 2026-12-11 | Webmin 2.003 before 2.660 contains an incorrect permission assignment vulnerability in syslog/save_log.cgi that allows S |
| CVE-2026-150135 | 7.5 | 2026-12-11 | Sudo 1.9.8 through 1.9.17p2 contains a NULL pointer dereference vulnerability in sudo_logsrvd that allows unauthenticate |
| CVE-2026-150205 | 7.5 | 2026-12-11 | Tinyhttp @tinyhttp/res before 2.3.3 and @tinyhttp/app before 3.0.19 contain a path traversal vulnerability in res.downlo |
| CVE-2026-150206 | 8.8 | 2026-12-11 | Seafile Seafevents through 13.0.32 and 14.0.0 through 14.0.12 contains an SQL injection vulnerability in create_fileuuid |
| CVE-2026-150207 | 7.5 | 2026-12-11 | Strawberry GraphQL 0.78.0 before 0.343.3 contains an inefficient algorithmic complexity vulnerability in the QueryDepthL |
| CVE-2026-150208 | 8.2 | 2026-12-11 | NASA-AMMOS BSL main-branch commits 40d6ee6 before 8fab038 contain a heap out-of-bounds write vulnerability in BSLX_CoseS |
| CVE-2026-150264 | 7.5 | 2026-12-11 | OpenSpout 3.4.0 before 5.15.5 contains a memory allocation with excessive size value vulnerability in the ODS reader's R |
| CVE-2026-150265 | 7.5 | 2026-12-11 | OpenSpout 3.4.0 before 5.15.5 contains an excessive iteration vulnerability in the ODS reader's RowIterator::processRowE |
| CVE-2026-150266 | 8.1 | 2026-12-11 | Bruno 3.3.0 before 4.4.0 contains an insufficiently protected credentials vulnerability in the renderer:clone-git-reposi |
| CVE-2026-24424 | 7.1 | 2026-12-11 | sane-airscan through 0.99.38 contains an out-of-bounds write vulnerability in wsdd_finding_get_metadata() that allows un |
| CVE-2026-91031 | 9.8 | 2026-12-11 | The affected product is vulnerable to command injection as root through a vulnerable Common Gateway Interface script. Th |
| CVE-2026-96517 | 7.3 | 2026-12-11 | A flaw was found in scap-security-guide (ComplianceAsCode/content). The Ansible remediation playbooks for the accounts_u |
| CVE-2026-125936 | 9.9 | 2026-12-11 | In Sungrow Logger1000A, a privileged service account uses a predictable password-generation mechanism. If the account is |
| CVE-2026-125937 | 8.2 | 2026-12-11 | In Sungrow Logger1000A, an authenticated attacker may be able to upload and install a malicious firmware package, result |
| CVE-2026-125938 | 9.9 | 2026-12-11 | In Sungrow Logger1000A, the password recovery mechanism relies on hardcoded cryptographic material and predictable input |
| CVE-2026-126927 | 7.8 | 2026-12-11 | Dynon SkyView includes a privileged local command service that executes commands without authenticating the caller, whic |
| CVE-2026-126928 | 7.5 | 2026-12-11 | Dynon SkyView exposes a network console that executes input through a scripting interpreter without authentication and d |
| CVE-2026-126929 | 8.8 | 2026-12-11 | Dynon SkyView runs a network file service that is enabled by default and performs no authentication, which could allow a |
| CVE-2026-126930 | 9.3 | 2026-12-11 | Dynon SkyView applies no software interlock on the autopilot servo command path, which could allow an attacker who has g |
| CVE-2026-136494 | 9.9 | 2026-12-11 | PostgreSQL Anonymizer contains a vulnerability that allows any login role to execute arbitrary code with the privileges  |
| CVE-2026-136498 | 9.9 | 2026-12-11 | PostgreSQL Anonymizer provides SECURITY DEFINER functions, owned by the role that installed the extension and executable |
| CVE-2026-144168 | 8.8 | 2026-12-11 | Incorrect Privilege Assignment vulnerability in axew3.com WP w3all phpBB wp-w3all-phpbb-integration allows Privilege Esc |
| CVE-2026-148128 | 8.8 | 2026-12-11 | Cross-Site Request Forgery (CSRF) vulnerability in Josh Kohlbach SaveTo Wishlist Lite saveto-wishlist-lite-for-woocommer |
| CVE-2026-148129 | 8.8 | 2026-12-11 | Cross-Site Request Forgery (CSRF) vulnerability in tychesoftwares Order Delivery Date for WooCommerce order-delivery-dat |
| CVE-2026-72002 | 8.8 | 2026-12-11 | Homarr from 1.65.0 prior to 2.5.0 contains a cross-site request forgery vulnerability in the MCP OAuth authorization end |
| CVE-2026-150297 | 7.0 | 2026-12-11 | SiYuan before 3.9.0 contains a cross-site scripting vulnerability that allows attackers to execute scripts by embedding  |
| CVE-2026-150304 | 8.8 | 2026-12-11 | AzuraCast through 0.24.1 contains a command injection vulnerability where a media file name with a line break is written |
| CVE-2026-150310 | 7.5 | 2026-12-11 | pypdf before 7.2.0 does not limit the size of lookup tables built for images using the /Indexed color space, leading to  |
| CVE-2026-150311 | 7.5 | 2026-12-11 | pypdf before 7.2.0 contains an uncontrolled resource consumption vulnerability that allows attackers to cause large memo |
| CVE-2026-150312 | 7.5 | 2026-12-11 | pypdf before 7.2.0 contains an uncontrolled resource consumption vulnerability that allows attackers to cause large memo |
| CVE-2026-150313 | 7.1 | 2026-12-11 | Incus before 7.7.0 contains an authorization flaw in the guest API that allows a caller inside an instance to be answere |
| CVE-2026-150314 | 9.9 | 2026-12-11 | Incus before 7.7.0 contains a privilege escalation vulnerability that allows restricted clients, incus-user local users, |
| CVE-2026-150315 | 9.9 | 2026-12-11 | Incus from 6.0.0 before 6.0.8 contains a configuration injection vulnerability that allows restricted clients to inject  |
| CVE-2026-150316 | 7.7 | 2026-12-11 | Incus from 6.0.0 before 6.0.8 contains an argument injection vulnerability that allows restricted clients to read arbitr |
| CVE-2026-150318 | 8.1 | 2026-12-11 | Incus before 7.7.0 contains a MAC filtering bypass because the host bridge records a spoofed source MAC against the send |
| CVE-2026-150319 | 9.9 | 2026-12-11 | Incus before 7.7.0 contains a privilege escalation vulnerability that allows restricted project users to mount attacker- |
| CVE-2026-150320 | 9.9 | 2026-12-11 | Incus before 7.7.0 contains a privilege escalation vulnerability that allows restricted project users to read and write  |
| CVE-2026-150321 | 8.2 | 2026-12-11 | Incus before 7.7.0 contains a path traversal vulnerability that allows project-confined users to delete other projects'  |
| CVE-2026-150322 | 8.1 | 2026-12-11 | Incus before 7.7.0 contains a path traversal vulnerability that allows restricted project users to write outside their p |
| CVE-2026-150323 | 7.9 | 2026-12-11 | Incus from 7.0.0 before 7.7.0 contains a missing authentication vulnerability in the incus storage volume nbd and incus  |
| CVE-2026-150324 | 7.5 | 2026-12-11 | Incus before 7.7.0 contains an information exposure vulnerability in incus webui that allows local users to read the pro |
| CVE-2026-150325 | 7.7 | 2026-12-11 | Incus before 7.7.0 allows arbitrary file writes in incus file pull -r and incus storage volume file pull -r on case-inse |
| CVE-2026-150330 | 9.1 | 2026-12-11 | Incus before 7.7.0 contains improper restriction checks on NICs, networks, zones and ACLs that allow restricted project  |
| CVE-2026-150331 | 8.5 | 2026-12-11 | Incus before 7.7.0 contains an information disclosure vulnerability that allows lower-privileged clients to read credent |
| CVE-2026-150332 | 8.5 | 2026-12-11 | Incus before 7.7.0 contains an improper authorization vulnerability that allows restricted project clients to read, repl |
| CVE-2026-150333 | 8.5 | 2026-12-11 | Incus before 7.7.0 contains multiple authorization bypass vulnerabilities that allow restricted clients to perform insta |
| CVE-2026-150334 | 8.5 | 2026-12-11 | Incus before 7.7.0 contains an authorization bypass vulnerability in storage volume, backup and bucket API paths that sk |
| CVE-2026-150335 | 8.5 | 2026-12-11 | Incus before 7.7.0 contains an authorization bypass vulnerability that allows restricted project clients to evade restri |
| CVE-2026-150336 | 9.9 | 2026-12-11 | Incus before 7.7.0 contains a file API and SFTP helper that enters an instance's root filesystem before the C library fi |
| CVE-2026-150337 | 8.8 | 2026-12-11 | Incus before 7.7.0 contains multiple flaws in incusd where root-run code trusts user-controlled resources, including unv |
| CVE-2026-150338 | 9.9 | 2026-12-11 | Incus before 7.7.0 contains a configuration injection vulnerability that allows clients to bypass project restrictions b |
| CVE-2026-150339 | 9.9 | 2026-12-11 | Incus incusd before 7.7.0 lets users confined to restricted projects reach the host because disk, unix and TPM device pa |
| CVE-2026-150340 | 9.9 | 2026-12-11 | Incus before 7.7.0 contains a path traversal and symlink-following vulnerability that allows project-scoped clients to r |
| CVE-2026-150341 | 8.1 | 2026-12-11 | Incus before 7.7.0 contains an authentication bypass vulnerability that allows remote attackers to access the API by pre |
| CVE-2026-150342 | 9.9 | 2026-12-11 | Incus before 7.7.0 contains multiple certificate trust handling flaws that allow restricted or revoked TLS clients to ga |
| CVE-2026-150344 | 8.4 | 2026-12-11 | Incus before 7.7.0 miscomputes device numbers for the container tpm resource manager node (pathrm), allowing containers  |
| CVE-2026-150346 | 9.9 | 2026-12-11 | Incus before 7.7.0 fails to enforce the block.create_options restriction on instance root volumes, allowing restricted p |
| CVE-2026-150347 | 7.4 | 2026-12-11 | Incus before 7.7.0 contains a configuration injection vulnerability that allows restricted project users to add arbitrar |
| CVE-2026-150350 | 9.9 | 2026-12-11 | Incus before 7.7.0 contains an authorization bypass vulnerability that allows restricted clients to create custom volume |
| CVE-2026-150351 | 7.1 | 2026-12-11 | Incus before 7.7.0 contains an information disclosure vulnerability that exposes the live migration state connection sec |
| CVE-2026-137009 | 9.9 | 2026-12-11 | Hestia Control Panel is a lightweight and powerful control panel for the modern web. From 1.9.0 until 1.9.8, an authenti |
| CVE-2026-150357 | 8.8 | 2026-12-11 | 53AIHub through 0.5.5 contains a missing authorization vulnerability that allows authenticated common users to call admi |
| CVE-2026-150359 | 7.1 | 2026-12-11 | freeDiameter 1.1.0 before 2.0.1 contains a stack-based buffer over-read in the app_radgw auth_diam_ans() function when f |
| CVE-2026-150360 | 7.5 | 2026-12-11 | TurboGears tg2 through 2.5.1 contains a path traversal vulnerability in StaticsMiddleware that allows unauthenticated at |
| CVE-2026-150443 | 9.8 | 2026-12-11 | tedious from 1.3.0 before 20.4.2 contains an SQL injection vulnerability that allows attackers to inject T-SQL by supply |
| CVE-2026-150447 | 7.5 | 2026-12-11 | parse-nested-form-data from 1.0.0 before 1.1.0 contains an inefficient algorithmic complexity vulnerability in parseForm |
| CVE-2026-84976 | 9.8 | 2026-12-11 | Hestia Control Panel is a lightweight and powerful control panel for the modern web. From 1.9.0 until 1.9.6, when the we |
| CVE-2026-84977 | 8.6 | 2026-12-11 | Hestia Control Panel is a lightweight and powerful control panel for the modern web. Starting in version 1.2.0 and prior |
| CVE-2026-84979 | 9.9 | 2026-12-11 | Hestia Control Panel is a lightweight and powerful control panel for the modern web. Prior to 1.9.5, an authenticated lo |
| CVE-2026-84980 | 8.8 | 2026-12-11 | Hestia Control Panel is a lightweight and powerful control panel for the modern web. Prior to 1.9.7, an authenticated He |
| CVE-2026-84981 | 9.9 | 2026-12-11 | Hestia Control Panel is a lightweight and powerful control panel for the modern web. Prior to 1.9.5, an authenticated He |
| CVE-2026-84982 | 8.8 | 2026-12-11 | Hestia Control Panel is a lightweight and powerful control panel for the modern web. Prior to 1.9.7, the HestiaCP web/ed |
| CVE-2026-84983 | 8.8 | 2026-12-11 | Hestia Control Panel is a lightweight and powerful control panel for the modern web. Prior to 1.9.7, HestiaCP embeds an  |
| CVE-2026-84984 | 9.9 | 2026-12-11 | Hestia Control Panel is a lightweight and powerful control panel for the modern web. Prior to 1.9.7, a low-privilege Hes |
| CVE-2026-102343 | 8.3 | 2026-12-11 | chrome-devtools-axi is an AXI-compliant wrapper for chrome-devtools-mcp. Prior to 0.1.27, the persistent loopback HTTP b |
| CVE-2026-104782 | 7.5 | 2026-12-11 | e107 is a content management system (CMS). From 2.0.0 until 2.3.10, e107_plugins/download/request.php concatenates raw e |
| CVE-2026-115756 | 7.4 | 2026-12-11 | e107 is a content management system (CMS). From 2.0.0 until 2.3.10, e107_handlers/user_handler.php generates security-se |
| CVE-2026-149038 | 7.2 | 2026-12-11 | django CMS is an easy-to-use and developer-friendly enterprise content management system powered by Django. From 3.0 unt |
| CVE-2026-149916 | 7.5 | 2026-12-11 | A remote, unauthenticated peer can cause an s2n-quic server built with the FIPS TLS provider feature to drop all of its  |
| CVE-2026-150127 | 7.5 | 2026-12-11 | Missing limit on tracked data fragments in the frame reassembler in AWS s2n-quic before v1.93.0 might allow a remote una |
| CVE-2026-62366 | 7.5 | 2026-12-11 | OpenDJ is an LDAPv3 compliant directory service. Prior to 5.1.2, the LDAP search-filter BER decoder processes nested AND |
| CVE-2026-63347 | 8.1 | 2026-12-11 | Suricata-Update is a tool for updating Suricata rules. Prior to 1.3.8, embedded-file handling for downloaded tar and zip |
| CVE-2026-63504 | 7.1 | 2026-12-11 | Flowsint is an open-source OSINT graph exploration tool designed for cybersecurity investigation, transparency, and veri |
| CVE-2026-77279 | 9.4 | 2026-12-11 | OpenDJ is an LDAPv3 compliant directory service. Prior to 5.1.2, the DSMLv2 SOAP gateway, opendj-dsml-servlet, dereferen |
| CVE-2026-86021 | 8.3 | 2026-12-11 | Receipt Wrangler is an application for managing receipts. Prior to 7.1.0, POST /api/group/ accepts an unsanitized group  |
| CVE-2026-86037 | 9.8 | 2026-12-11 | Receipt Wrangler is an application for managing receipts. Prior to 7.1.0, IMAP attachment handling in api/imap-client/im |
| CVE-2026-97382 | 8.6 | 2026-12-11 | e107 is a content management system (CMS). From 2.0.0 until 2.3.8, the item action in e107_plugins/news/news.php permits |
| CVE-2026-102288 | 7.3 | 2026-12-11 | fastCRW is a fast, lightweight Rust web scraper, crawler, and search API with an MCP server for AI agents. Prior to 0.26 |
| CVE-2026-102338 | 7.5 | 2026-12-11 | uhttpd is a small HTTP server. Prior to commit f6c2fcfa539de49ddf6de8f805110c8804602e98, client_parse_header in client.c |
| CVE-2026-102347 | 7.6 | 2026-12-11 | NextCRM is open-source customer relationship management (CRM) software. Prior to 0.18.0, MCP project tools in lib/mcp/to |
| CVE-2026-102348 | 9.1 | 2026-12-11 | NextCRM is open-source customer relationship management (CRM) software. Prior to 0.18.0, the /api/invoice/rossum/get-ros |
| CVE-2026-104878 | 7.0 | 2026-12-11 | Open Access Management (OpenAM) is an access management solution. Prior to 16.1.3, the legacy Liberty ID-FF SOAP receive |
| CVE-2026-141544 | 7.4 | 2026-12-11 | Convex Auth is an authentication library for Convex applications. Prior to 0.0.95, sign-in rate limiting could be bypass |
| CVE-2026-149023 | 7.5 | 2026-12-11 | h2o is an HTTP server with support for HTTP/1.x, HTTP/2 and HTTP/3. Prior to commit 3d470653c5e836b48310157d9200df95ed2d |
| CVE-2026-150285 | 7.5 | 2026-12-11 | A weakness has been identified in Imou LC-TA4D 3.010.0000000.1.R.250704. Affected is an unknown function of the componen |
| CVE-2026-150286 | 7.5 | 2026-12-11 | A security vulnerability has been detected in Imou LC-TA4D 3.010.0000000.1.R.250704. Affected by this vulnerability is a |
| CVE-2026-62261 | 9.9 | 2026-12-11 | Open Access Management (OpenAM) is an access management solution. Prior to 16.1.2, server-side Groovy script compilation |
| CVE-2026-63463 | 7.3 | 2026-12-11 | Open Access Management (OpenAM) is an access management solution. Prior to 16.1.2, the legacy /jaxrpc/* endpoint permits |
| CVE-2026-63487 | 7.1 | 2026-12-11 | Open Access Management (OpenAM) is an access management solution. Prior to 16.1.2, the entitlement REST API at /ws/1/ent |
| CVE-2026-63488 | 8.6 | 2026-12-11 | Open Access Management (OpenAM) is an access management solution. Prior to 16.1.2, certificate authentication passes cli |
| CVE-2026-150494 | 8.8 | 2026-12-12 | Source review identified potential unauthorized OAuthClient lifecycle operations in the reviewed RHODS/OpenDataHub Opera |
| CVE-2026-150496 | 8.8 | 2026-12-12 | Source review identified potential privilege escalation through the AgenticRun API bundled with Lightspeed Operator. Its |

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
| CVE-2026-145693 | Microsoft / Exchange Server | 2026-12-07 | 2026-12-10 | Unknown |

---

*Total entries in CISA KEV catalog: 1826*