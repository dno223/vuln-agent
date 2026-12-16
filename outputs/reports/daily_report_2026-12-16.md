# Vulnerability Intelligence Report

**Date:** 2026-12-16  
**Generated:** 2026-12-16T03:29:01Z  

---

## Executive Summary

Our environment faces significant exposure from 264 high-severity vulnerabilities, including critical flaws in MIT Kerberos 5 affecting authentication infrastructure and multiple WordPress plugin vulnerabilities enabling remote code execution, SQL injection, and authentication bypass. Thirteen new CISA Known Exploited Vulnerabilities were added this week across widely deployed platforms including VMware vCenter, Fortinet, and JetBrains TeamCity, signaling active threat actor exploitation. Immediate patching and compensating controls are required to protect identity infrastructure and web-facing assets.

---

## Risk Narrative

Threat actors are actively exploiting vulnerabilities across identity, virtualization, and DevOps platforms based on this week's CISA KEV additions. Kerberos flaws expose core authentication infrastructure to denial-of-service and privilege escalation, potentially enabling lateral movement across the enterprise. WordPress vulnerabilities present serious risk to web properties, with remote code execution and authentication bypass capable of leading to full site compromise and data exfiltration. The combination of identity infrastructure attacks and web-layer exploitation represents a layered threat posture that could facilitate persistent access and significant operational or reputational damage if left unaddressed.

---

## Prioritized Action Items

1. Patch all MIT Kerberos 5 installations to version 1.22.4 or later immediately to remediate KDC crash, memory exhaustion, and PAC validation flaws being actively targeted.
2. Assess and remediate the 13 newly added CISA KEV entries — prioritizing VMware vCenter and Fortinet FortiAnalyzer/FortiManager — within 24-48 hours per CISA binding guidance.
3. Audit and update all WordPress plugins, especially those with known RCE, SQL injection, and authentication bypass vulnerabilities, or temporarily disable until patches are applied.
4. Isolate and restrict network access to Kerberos Key Distribution Centers to minimize exposure from unauthenticated denial-of-service and cross-realm ticket forgery attacks.
5. Accelerate vulnerability scanning cadence and ensure KEV catalog monitoring is configured to alert on any future matches within monitored asset inventory.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-111423 | 8.2 | 2026-12-15 | MIT krb5 (aka Kerberos 5) 1.21 through 1.22.x before 1.22.3 can improperly treat PACs as verified due to a logic error w |
| CVE-2026-137717 | 8.6 | 2026-12-15 | In MIT krb5 (aka Kerberos 5) 1.10 through 1.22.x before 1.22.4, an unauthenticated attacker can crash the KDC by exhaust |
| CVE-2026-141368 | 7.2 | 2026-12-15 | The Advanced Product Fields (Product Addons) for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scr |
| CVE-2026-144258 | 7.2 | 2026-12-15 | The WowAddons – Product Addons and Product Options With Custom Fields plugin for WordPress is vulnerable to Stored Cross |
| CVE-2026-144713 | 8.2 | 2026-12-15 | In MIT krb5 (aka Kerberos 5) 1.8 through 1.22.x before 1.22.4, an attacker with control of a Kerberos realm connected to |
| CVE-2026-144714 | 8.6 | 2026-12-15 | In MIT krb5 (aka Kerberos 5) before 1.22.4, an authenticated attacker can exhaust the memory resources of a KDC via a si |
| CVE-2026-146632 | 7.1 | 2026-12-15 | The WP All Export – User Export Add-On plugin for WordPress is vulnerable to Remote Code Execution in all versions up to |
| CVE-2026-146736 | 7.5 | 2026-12-15 | The KiviCare – Clinic & Patient Management System (EHR) plugin for WordPress is vulnerable to generic SQL Injection via  |
| CVE-2026-149544 | 8.8 | 2026-12-15 | The Master Addons for Elementor – Elementor Addons, Widgets, Mega Menu Builder, Popup Builder, Widget Builder & Template |
| CVE-2026-149586 | 7.5 | 2026-12-15 | The Groundhogg — AI CRM, Newsletters, and Marketing Automation plugin for WordPress is vulnerable to Authentication Bypa |
| CVE-2026-149587 | 7.5 | 2026-12-15 | The PixelYourSite – Your smart PIXEL (TAG) & API Manager plugin for WordPress is vulnerable to unauthorized modification |
| CVE-2026-149698 | 8.8 | 2026-12-15 | The Post Type Transfer plugin for WordPress is vulnerable to PHP Object Injection in all versions up to, and including,  |
| CVE-2026-150449 | 8.1 | 2026-12-15 | The Location Weather plugin for WordPress is vulnerable to Missing Authorization in versions up to, and including, 3.1.3 |
| CVE-2026-151536 | 7.3 | 2026-12-15 | A flaw has been found in vraj404 Criminal-Management-System up to 2808d057e7ddc5295519a487365b0cacfd0ba8c4. This issue a |
| CVE-2026-151540 | 7.5 | 2026-12-15 | A vulnerability was identified in D-Link R15 1.22.01. This affects an unknown function of the file /bin/httpd of the com |
| CVE-2026-151557 | 7.3 | 2026-12-15 | A vulnerability was detected in AllskyTeam Allsky up to 2026.10.01_01. Affected by this issue is the function DisplayAll |
| CVE-2026-151558 | 7.3 | 2026-12-15 | A flaw has been found in AllskyTeam Allsky up to 2026.10.01_01. This affects the function initialize_variables of the fi |
| CVE-2026-151559 | 7.3 | 2026-12-15 | A vulnerability has been found in AllskyTeam Allsky up to 2026.10.01_01. This vulnerability affects the function quoteIt |
| CVE-2026-83529 | 9.8 | 2026-12-15 | The Front End Users plugin for WordPress is vulnerable to privilege escalation via account takeover in all versions up t |
| CVE-2025-12179 | 8.1 | 2026-12-15 | The Roneous - Creative Multi-Purpose WordPress Theme theme for WordPress is vulnerable to Local File Inclusion in all ve |
| CVE-2026-118058 | 7.2 | 2026-12-15 | The Testimonial – Testimonial Slider and Showcase Plugin plugin for WordPress is vulnerable to Stored DOM-Based Cross-Si |
| CVE-2026-120523 | 9.8 | 2026-12-15 | The UserPro - Community and User Profile WordPress Plugin plugin for WordPress is vulnerable to Privilege Escalation in  |
| CVE-2026-125002 | 7.2 | 2026-12-15 | The Simply Static – The Static Site Generator plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the  |
| CVE-2026-135662 | 7.2 | 2026-12-15 | The wpuntexturize plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment' parameter in all v |
| CVE-2026-136532 | 7.2 | 2026-12-15 | The Checkout Field Manager (Checkout Manager) for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Sc |
| CVE-2026-137121 | 7.2 | 2026-12-15 | The Testimonial – Testimonial Slider and Showcase Plugin plugin for WordPress is vulnerable to Stored Cross-Site Scripti |
| CVE-2026-142461 | 7.5 | 2026-12-15 | The Sunshine Photo Cart – Client Photo Gallery & Photo Proofing for Photographers plugin for WordPress is vulnerable to  |
| CVE-2026-151564 | 7.3 | 2026-12-15 | A vulnerability was identified in Tencent RapidJSON 1.1.0. The affected element is the function GenericSchemaValidator:: |
| CVE-2026-151566 | 7.1 | 2026-12-15 | A weakness has been identified in e-m-b-a emba up to 2.0.5-ice-edt. This affects the function radare_decompilation of th |
| CVE-2026-152117 | 7.5 | 2026-12-15 | In the Zephyr TCP stack, tcp_queue_recv_data() trims overlapping data from the out-of-order reassembly queue using an of |
| CVE-2026-102440 | 9.9 | 2026-12-15 | An out-of-bounds write vulnerability (CWE-787) in the Matter bridge service of the Bosch Smart Home Controller II (BSHC2 |
| CVE-2026-104731 | 8.1 | 2026-12-15 | The Realtyna Organic IDX plugin + WPL Real Estate plugin for WordPress is vulnerable to arbitrary file deletion due to i |
| CVE-2026-110006 | 8.8 | 2026-12-15 | The Kids Online Store theme for WordPress is vulnerable to Arbitrary File Upload in all versions up to, and including, 1 |
| CVE-2026-111742 | 8.8 | 2026-12-15 | The Mobile Repair Zone theme for WordPress is vulnerable to arbitrary file upload due to a missing capability check and  |
| CVE-2026-111743 | 8.8 | 2026-12-15 | The Hotel Booking Lite theme for WordPress is vulnerable to arbitrary file upload in versions up to, and including, 2.5. |
| CVE-2026-116521 | 7.2 | 2026-12-15 | The Shutter Reloaded plugin for WordPress is vulnerable to Stored DOM-Based Cross-Site Scripting via the 'comment (title |
| CVE-2026-119789 | 9.1 | 2026-12-15 | A flaw was found in kubev2v/forklift, the upstream of Red Hat Migration Toolkit for Virtualization (MTV). A Provider's s |
| CVE-2026-136770 | 7.5 | 2026-12-15 | In Eclipse Mojarra versions 2.3.3.102 through 4.0.31, 4.1.0 through 4.1.22 and 5.0.0-M1 through 5.0.0-M14, an applicatio |
| CVE-2026-139814 | 7.7 | 2026-12-15 | A flaw was found in Migration Toolkit for Virtualization (MTV) in the forklift-api component. The admission webhook serv |
| CVE-2026-149352 | 9.9 | 2026-12-15 | An enrolled client system passes an XPath filter that the connector evaluates with document access enabled. Through it t |
| CVE-2026-149353 | 10.0 | 2026-12-15 | The alternative login for the factory reset accepts a
fixed response outside the reset window. An unauthenticated attack |
| CVE-2026-149355 | 8.6 | 2026-12-15 | Shopware 6 contained an SQL injection vulnerability in
the Store API. An unauthenticated remote attacker with a valid Sa |
| CVE-2026-151568 | 10.0 | 2026-12-15 | A flaw has been found in D-Link DIR-505L 1.03.B07. Affected by this vulnerability is an unknown functionality of the com |
| CVE-2026-151570 | 8.3 | 2026-12-15 | A vulnerability was found in Linksys WRT320N 1.0.05.002. This affects an unknown part of the file /tmUnblock.cgi of the  |
| CVE-2026-151571 | 10.0 | 2026-12-15 | A vulnerability was determined in D-Link DIR-651 1.10NA B02. This vulnerability affects unknown code of the file /mp_mod |
| CVE-2026-151616 | 9.9 | 2026-12-15 | A vulnerability has been found in D-Link DIR-651 1.10NA B02. Affected is the function callback_ccp_get_set of the file / |
| CVE-2026-151619 | 9.1 | 2026-12-15 | A vulnerability was identified in D-Link DIR-651 1.10NA B02. This affects the function callback_ccp_cfg_op of the file / |
| CVE-2026-151621 | 10.0 | 2026-12-15 | A weakness has been identified in Belkin F7D4301 1.00.30. This issue affects some unknown processing of the component HT |
| CVE-2026-151635 | 7.5 | 2026-12-15 | The Groundhogg — AI CRM, Newsletters, and Marketing Automation plugin for WordPress is vulnerable to Local File Inclusio |
| CVE-2026-152130 | 7.2 | 2026-12-15 | The Directorist plugin for WordPress is vulnerable to PHP Object Injection in all versions up to and including 8.7.3, th |
| CVE-2026-10541 | 7.2 | 2026-12-15 | A SQL vulnerability exists in the MACH SCM server that may allow an attacker to submit a specially crafted SQL query usi |
| CVE-2026-120742 | 7.2 | 2026-12-15 | The AMP for WP – Accelerated Mobile Pages plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'com |
| CVE-2026-126700 | 7.2 | 2026-12-15 | The AMP for WP – Accelerated Mobile Pages plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'com |
| CVE-2026-129701 | 9.8 | 2026-12-15 | Improper Verification of Cryptographic Signature vulnerability in the encrypted JWT support of Apache Grails Spring Secu |
| CVE-2026-136892 | 7.2 | 2026-12-15 | The AMP for WP – Accelerated Mobile Pages plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'com |
| CVE-2026-146565 | 7.5 | 2026-12-15 | In Eclipse Mojarra versions 2.3.3.102 through 4.0.31, 4.1.0 through 4.1.22 and 5.0.0-M1 through 5.0.0-M14, the "con" req |
| CVE-2026-150196 | 7.5 | 2026-12-15 | In JetBrains Exposed before 1.6.2 an SQL injection via string literals was possible on MySQL and MariaDB |
| CVE-2026-150197 | 7.5 | 2026-12-15 | In JetBrains Exposed before 1.6.2 an SQL injection was possible via query comment content |
| CVE-2026-151622 | 10.0 | 2026-12-15 | A security vulnerability has been detected in Linksys WRT54GL 4.30.18. Impacted is an unknown function of the component  |
| CVE-2026-151623 | 10.0 | 2026-12-15 | A vulnerability was detected in Linksys E2500 2.0.00.001. The affected element is an unknown function of the component h |
| CVE-2026-151718 | 7.8 | 2026-12-15 | A flaw was found in Evince. The DVI backend’s TFM/OFM, GF, VF, and PK font parsers mishandle attacker-controlled lengths |
| CVE-2026-151937 | 10.0 | 2026-12-15 | A security flaw has been discovered in DrayTek Vigor2962, Vigor2962P, Vigor3910, Vigor3912 and Vigor3912S up to 4.4.6.3. |
| CVE-2026-151994 | 9.8 | 2026-12-15 | A vulnerability was detected in D-Link AQUILA PRO AI M32 1.03.01/1.10B02. This issue affects some unknown processing of  |
| CVE-2026-58221 | 8.8 | 2026-12-15 | A flaw was found in Samba Active Directory Domain Controller (AD DC). Improper authorization checks allow an authenticat |
| CVE-2026-115228 | 7.5 | 2026-12-15 | Time-of-check time-of-use (TOCTOU) race condition vulnerability in TÜBİTAK BİLGEM Yazılım Teknolojileri Araştırma Enstit |
| CVE-2026-133313 | 8.1 | 2026-12-15 | NVIDIA Isaac GR00T for Linux contains a vulnerability where an attacker could cause an untrusted pointer dereference. A  |
| CVE-2026-133314 | 7.8 | 2026-12-15 | NVIDIA Cosmos for Linux contains a vulnerability where an attacker could cause a deserialization of untrusted data. A su |
| CVE-2026-133315 | 9.8 | 2026-12-15 | NVIDIA Cosmos for Linux contains a vulnerability where an attacker could cause a deserialization of untrusted data. A su |
| CVE-2026-135219 | 7.8 | 2026-12-15 | In Eclipse Theia versions 1.65.0 up to but not including 1.78.0, the preference service does not enforce the declared sc |
| CVE-2026-147768 | 7.8 | 2026-12-15 | NVIDIA NeMo Automodel contains a vulnerability where an attacker could cause deserialization of untrusted data. A succes |
| CVE-2026-151049 | 8.8 | 2026-12-15 | Invalid pointer in the Layout: Generated Content, Lists, and Counters component. This vulnerability was fixed in Firefox |
| CVE-2026-152158 | 10.0 | 2026-12-15 | A vulnerability was detected in Netis NC63 3.0.0.3327. Affected is the function FUN_0040e460 of the file /bin/netis.cgi. |
| CVE-2026-24256 | 7.0 | 2026-12-15 | NVIDIA Isaac Sim contains a vulnerability in how it processes user-controlled input. A successful exploit of this vulner |
| CVE-2026-67464 | 7.5 | 2026-12-15 | NVIDIA Isaac Sim contains a vulnerability where an attacker could cause unsafe deserialization of untrusted data. A succ |
| CVE-2025-33021 | 10.0 | 2026-12-15 | An input validation vulnerability was discovered in ZTS' CLI and SFTP Log Services. The vulnerability could potentially  |
| CVE-2026-112932 | 7.8 | 2026-12-15 | The led_write_channels() system call verifier z_vrfy_led_write_channels() in drivers/led/led_handlers.c checked the devi |
| CVE-2026-146477 | 8.7 | 2026-12-15 | An authentication bypass vulnerability in Security Management Servers and Multi-Domain Servers could expose Remote Acces |
| CVE-2026-152159 | 10.0 | 2026-12-15 | A flaw has been found in Netis NC63 up to 3.0.0.3327. Affected by this vulnerability is the function FUN_0040f7f4 of the |
| CVE-2026-152160 | 10.0 | 2026-12-15 | A vulnerability has been found in Netis NC63 3.0.0.3327. Affected by this issue is some unknown functionality of the com |
| CVE-2026-152161 | 10.0 | 2026-12-15 | A vulnerability was found in Netis NC63 3.0.0.3327. This affects the function tools_set of the file /bin/netis.cgi of th |
| CVE-2026-5421 | 9.6 | 2026-12-15 | A SSRF vulnerability was identified in Nokia NPC SBI Service. The exploitation of the vulnerability could lead to remote |
| CVE-2026-112206 | 7.5 | 2026-12-15 | A flaw was found in the Pushed Authorization Request (PAR) endpoint of the Keycloak identity and access management serve |
| CVE-2026-114461 | 8.1 | 2026-12-15 | A flaw was found in the WebAuthn Passwordless Authenticator component of Keycloak, which provides secure, password-free  |
| CVE-2026-127227 | 9.6 | 2026-12-15 | A flaw was found in Keycloak. When completing an identity provider broker login flow, Keycloak records that the flow was |
| CVE-2026-133222 | 7.4 | 2026-12-15 | A flaw was found in Keycloak. When an external identity provider is configured as link-only to connect accounts without  |
| CVE-2026-133227 | 7.4 | 2026-12-15 | A flaw was found in Keycloak. When default email delivery settings are used, Keycloak converts recipient domain names co |
| CVE-2026-133431 | 7.2 | 2026-12-15 | A flaw was found in Keycloak. An authenticated user in the master realm with impersonation permissions can achieve privi |
| CVE-2026-133434 | 8.1 | 2026-12-15 | A flaw was found in Keycloak. Its client registration endpoints rely on a separate verification process that fails to ch |
| CVE-2026-135100 | 7.2 | 2026-12-15 | A flaw was found in the client registration endpoint of Keycloak, an identity and access management solution. Keycloak u |
| CVE-2026-146956 | 7.5 | 2026-12-15 | Improper
symbolic link handling in the clipboard file transfer functionality of
TeamViewer for macOS prior version 15.85 |
| CVE-2026-146958 | 7.0 | 2026-12-15 | A heap-based buffer overflow vulnerability
in the TeamViewer Audio kernel driver, included in TeamViewer Full Client and |
| CVE-2026-152162 | 9.9 | 2026-12-15 | A vulnerability was determined in Trendnet TEW-635BRM 1.00.1C. This vulnerability affects the function Edit of the file  |
| CVE-2026-152163 | 10.0 | 2026-12-15 | A vulnerability was identified in D-Link DIR-629 1.03.B01. This issue affects the function ssdpcgi_main of the file /htd |
| CVE-2026-152164 | 10.0 | 2026-12-15 | A security flaw has been discovered in D-Link AQUILA PRO AI M60 1.20.B02/1.87.01. Impacted is an unknown function of the |
| CVE-2026-152213 | 7.7 | 2026-12-15 | Source review identified potential event interception in Kogito Serverless Operator. Tenant-supplied Knative broker name |
| CVE-2026-152625 | 7.4 | 2026-12-15 | Pangolin 1.5.0 before 1.27.0 contains a missing authentication vulnerability in the internal API server that allows atta |
| CVE-2026-152628 | 8.5 | 2026-12-15 | Pangolin before 1.27.2 contains a server-side request forgery vulnerability that allows organization administrators to e |
| CVE-2026-152629 | 8.3 | 2026-12-15 | PowerDNS-Admin before 2026.11.0 contains an authorization bypass vulnerability in the api_zone_subpath_forward route tha |
| CVE-2026-152633 | 7.5 | 2026-12-15 | aioquic before 1.8.0 contains an uncontrolled resource allocation vulnerability in H3Connection._decode_headers() that a |
| CVE-2026-152634 | 9.1 | 2026-12-15 | Schmitech ORBIT before 2.23.1 contains an authentication bypass vulnerability that allows remote unauthenticated attacke |
| CVE-2026-152635 | 7.3 | 2026-12-15 | Schmitech ORBIT before 2.23.2 contains a missing authentication vulnerability in the /ws/voice/{adapter_name} WebSocket  |
| CVE-2026-152636 | 7.2 | 2026-12-15 | Schmitech ORBIT through 2.23.2 contains a privilege escalation vulnerability that allows authenticated non-admin operato |
| CVE-2026-152637 | 8.1 | 2026-12-15 | GoDoxy 0.35.2 before 0.35.3 contains an authentication bypass by spoofing vulnerability in the ForwardAuth middleware th |
| CVE-2026-152638 | 9.1 | 2026-12-15 | EDM115 unzip-bot before 7.4.1 contains a path traversal vulnerability in the thumbrename rename callback that lets Teleg |
| CVE-2026-152644 | 7.1 | 2026-12-15 | Contao 4.0.0 before 5.3.56, 5.4.0 before 5.7.19, and 6.0.0 before 6.0.9 contains an incorrect authorization vulnerabilit |
| CVE-2026-152749 | 9.6 | 2026-12-15 | Source review identified potential cross-tenant security-policy manipulation in Security Profiles Operator. Tenant-autho |
| CVE-2026-112349 | 9.8 | 2026-12-15 | Imperial College London WACC Reference Compiler, as deployed prior to the December 2026 sandboxing of emulated programs, |
| CVE-2026-135103 | 7.5 | 2026-12-15 | Uncontrolled Resource Consumption vulnerability in Apache Tomcat during parsing of h2c connection preface can lead to a  |
| CVE-2026-136450 | 7.5 | 2026-12-15 | Insertion of sensitive information into Externally-Accessible file or directory vulnerability in Apache Tomcat due to mi |
| CVE-2026-147407 | 7.4 | 2026-12-15 | Netty's PEM certificate loading does not honor the trust settings in OpenSSL `TRUSTED CERTIFICATE` blocks. `PemReader` a |
| CVE-2026-147409 | 7.0 | 2026-12-15 | A race condition in `AdaptivePoolingAllocator` in `netty-buffer` can cause a pooled buffer to overrun its allocated rang |
| CVE-2026-147410 | 7.5 | 2026-12-15 | The kqueue transport in Netty fails to handle a TCP connection that the client resets before the server accepts it. On m |
| CVE-2026-147424 | 7.5 | 2026-12-15 | `UnpooledDirectByteBuf` and `UnpooledHeapByteBuf` in `netty-buffer` override the typed numeric accessors `setShort`, `se |
| CVE-2026-150246 | 8.8 | 2026-12-15 | A flaw was found in shadow-utils. The prefix option processing in the account
management utilities scans the full comman |
| CVE-2026-152603 | 9.9 | 2026-12-15 | A vulnerability was detected in D-Link DIR-629 1.03.B01_CN. This issue affects the function pigwidgeoncgi_main of the fi |
| CVE-2026-18389 | 8.6 | 2026-12-15 | A flaw was found in the Red Hat Dependency Analytics VS Code extension. The extension processes tool executable paths fr |
| CVE-2026-127241 | 7.7 | 2026-12-15 | SolarWinds Observability Kubernetes collector was affected by an information disclosure vulnerability. A specific pod co |
| CVE-2026-151562 | 8.8 | 2026-12-15 | Improperly controlled modification of user attributes in the Cognito user pool configuration in Media Resource Manager b |
| CVE-2026-152697 | 9.9 | 2026-12-15 | A privilege escalation flaw was found in the Compliance Operator. A user with permission to create or modify certain Com |
| CVE-2026-152760 | 7.7 | 2026-12-15 | A flaw was found in org.jgroups:jgroups. The X509Token authentication protocol uses a shared Cipher instance without syn |
| CVE-2026-127240 | 7.3 | 2026-12-15 | SolarWinds Application Performance Monitor python library was affected by a local privilege escalation vulnerability. Th |
| CVE-2026-136597 | 8.1 | 2026-12-15 | SuiteCRM 7.15.2 contains a broken access control vulnerability in the SecurityGroups module where the MassAssign action  |
| CVE-2026-139850 | 8.1 | 2026-12-15 | A flaw was found in Flight Control (flightctl), where bearer and refresh tokens are parsed without restricting the accep |
| CVE-2026-143980 | 9.8 | 2026-12-15 | MistServer before 3.13.1 contains a server-side request forgery vulnerability in the RTMP output handler that allows una |
| CVE-2026-145711 | 8.8 | 2026-12-15 | Relative path traversal in Windows Admin Center allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-145712 | 7.8 | 2026-12-15 | Out-of-bounds read in Windows Distributed File System (DFS) allows an authorized attacker to elevate privileges locally. |
| CVE-2026-145713 | 7.0 | 2026-12-15 | Relative path traversal in Microsoft AutoUpdate (MAU) allows an authorized attacker to elevate privileges locally. |
| CVE-2026-150231 | 7.0 | 2026-12-15 | context-mode before 2.0.0 contains an untrusted search path vulnerability in its code execution runtime that allows a ma |
| CVE-2026-152803 | 9.8 | 2026-12-15 | Improper verification of cryptographic signature in the API authorizer in Media Resource Manager before 1.0.4 might allo |
| CVE-2026-152804 | 8.8 | 2026-12-15 | Missing authorization in the API request handlers in Media Resource Manager before 1.0.4 might allow an authenticated re |
| CVE-2026-152863 | 7.5 | 2026-12-15 | pdfminer.six through 20260107 contains an inefficient regular expression vulnerability in ascii85decode that allows remo |
| CVE-2026-152864 | 7.5 | 2026-12-15 | pdfminer.six through 20260107 contains a denial of service vulnerability in LZWDecoder.run that allows attackers to exha |
| CVE-2026-152867 | 7.5 | 2026-12-15 | Dompdf through 3.1.6 contains a path traversal vulnerability in Dompdf::loadHtmlFile() that allows attackers to bypass c |
| CVE-2026-152868 | 7.5 | 2026-12-15 | MJML through 5.4.1 contains a regular expression denial of service vulnerability in buildFontsTags() that interpolates u |
| CVE-2026-152869 | 7.8 | 2026-12-15 | Logseq through 2.0.4 contains an OS command injection vulnerability in its CLI on Windows that allows attackers to execu |
| CVE-2026-152871 | 7.4 | 2026-12-15 | python3-saml through 1.16.0 contains a metadata signature wrapping vulnerability in OneLogin_Saml2_Utils.validate_metada |
| CVE-2026-152877 | 7.5 | 2026-12-15 | lighttpd through 1.4.85 contains an infinite loop vulnerability in mod_webdav_lock() that allows unauthenticated attacke |
| CVE-2023-54427 | 9.8 | 2026-12-15 | One-api through 0.6.11-preview.7 contains a use of default credentials vulnerability that allows unauthenticated remote  |
| CVE-2024-10303 | 7.1 | 2026-12-15 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in FARAZFRANK Marin m |
| CVE-2024-23509 | 7.1 | 2026-12-15 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in FARAZFRANK Crypto  |
| CVE-2026-114922 | 8.8 | 2026-12-15 | Vulnerability in the Enterprise Manager for Miscellaneous Plug-ins product of Oracle Enterprise Manager (component: WebS |
| CVE-2026-114936 | 8.8 | 2026-12-15 | Vulnerability in the Enterprise Manager for Miscellaneous Plug-ins product of Oracle Enterprise Manager (component: JBos |
| CVE-2026-115045 | 7.8 | 2026-12-15 | Vulnerability in the Enterprise Manager for Miscellaneous Plug-ins product of Oracle Enterprise Manager (component: Apac |
| CVE-2026-115121 | 7.5 | 2026-12-15 | Vulnerability in the Helidon product of Oracle Fusion Middleware (component: helidon-webserver-static-content).  Support |
| CVE-2026-119380 | 7.1 | 2026-12-15 | A flaw was found in pulpcore. GroupUserViewSet.create() expands the full request body into User.objects.get(), allowing  |
| CVE-2026-127430 | 9.9 | 2026-12-15 | Vulnerability in the Service Delivery Platform product of Oracle Fusion Middleware (component: Messaging Enabler).  Supp |
| CVE-2026-127432 | 8.6 | 2026-12-15 | Vulnerability in the Service Delivery Platform product of Oracle Fusion Middleware (component: Messaging Enabler).  Supp |
| CVE-2026-127433 | 7.9 | 2026-12-15 | Vulnerability in the Service Delivery Platform product of Oracle Fusion Middleware (component: Messaging Enabler).  Supp |
| CVE-2026-127434 | 9.6 | 2026-12-15 | Vulnerability in the Oracle Business Process Management Suite product of Oracle Fusion Middleware (component: Human Work |
| CVE-2026-127435 | 8.6 | 2026-12-15 | Vulnerability in the Oracle SOA Suite product of Oracle Fusion Middleware (component: Fabric Layer).  Supported versions |
| CVE-2026-127436 | 9.0 | 2026-12-15 | Vulnerability in the Oracle Business Process Management Suite product of Oracle Fusion Middleware (component: BPM Compos |
| CVE-2026-127437 | 8.8 | 2026-12-15 | Vulnerability in the Oracle SOA Suite product of Oracle Fusion Middleware (component: Enterprise Scheduling System).  Su |
| CVE-2026-127438 | 9.8 | 2026-12-15 | Vulnerability in the Oracle Managed File Transfer product of Oracle Fusion Middleware (component: MFT Runtime Server).   |
| CVE-2026-127440 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Business Process Management Suite product of Oracle Fusion Middleware (component: BPM Compos |
| CVE-2026-127441 | 7.1 | 2026-12-15 | Vulnerability in the Oracle SOA Suite product of Oracle Fusion Middleware (component: Fabric Layer).  Supported versions |
| CVE-2026-127442 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Business Process Management Suite product of Oracle Fusion Middleware (component: Human Work |
| CVE-2026-127443 | 8.5 | 2026-12-15 | Vulnerability in the Oracle Business Process Management Suite product of Oracle Fusion Middleware (component: Human Work |
| CVE-2026-127444 | 7.1 | 2026-12-15 | Vulnerability in the Oracle Business Process Management Suite product of Oracle Fusion Middleware (component: Human Work |
| CVE-2026-127445 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127446 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127448 | 9.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127449 | 8.2 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127450 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127451 | 9.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127452 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127453 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127454 | 9.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127455 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127456 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127457 | 9.1 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID Replication Server).  |
| CVE-2026-127458 | 8.5 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127459 | 8.2 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: ODSM Web Console).  Suppo |
| CVE-2026-127460 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127461 | 7.2 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127462 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127463 | 9.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127467 | 7.5 | 2026-12-15 | Vulnerability in the Oracle Forms product of Oracle Fusion Middleware (component: Forms Services, C/S, Charmode).  Suppo |
| CVE-2026-127468 | 9.8 | 2026-12-15 | Vulnerability in the Oracle Forms product of Oracle Fusion Middleware (component: Forms Services, C/S, Charmode).  Suppo |
| CVE-2026-127469 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Forms product of Oracle Fusion Middleware (component: Forms Services, C/S, Charmode).  Suppo |
| CVE-2026-127470 | 9.9 | 2026-12-15 | Vulnerability in the Oracle Forms product of Oracle Fusion Middleware (component: Forms Services, C/S, Charmode).  Suppo |
| CVE-2026-127471 | 8.8 | 2026-12-15 | Vulnerability in the Enterprise Manager for Miscellaneous Plug-ins product of Oracle Enterprise Manager (component: Apac |
| CVE-2026-127482 | 8.2 | 2026-12-15 | Vulnerability in the Oracle Business Process Management Suite product of Oracle Fusion Middleware (component: BPM Compos |
| CVE-2026-127484 | 8.8 | 2026-12-15 | Vulnerability in the Enterprise Manager for Fusion Middleware product of Oracle Enterprise Manager (component: Weblogic  |
| CVE-2026-127489 | 7.5 | 2026-12-15 | Vulnerability in the Oracle Business Intelligence Enterprise Edition product of Oracle Analytics (component: Analytics S |
| CVE-2026-127492 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Business Intelligence Enterprise Edition product of Oracle Analytics (component: BI Platform |
| CVE-2026-127495 | 7.8 | 2026-12-15 | Vulnerability in the Oracle Business Intelligence Enterprise Edition product of Oracle Analytics (component: BI Platform |
| CVE-2026-127501 | 7.8 | 2026-12-15 | Vulnerability in the Oracle Business Intelligence Enterprise Edition product of Oracle Analytics (component: Analytics A |
| CVE-2026-127505 | 9.1 | 2026-12-15 | Vulnerability in the Oracle Autonomous Database Serverless product of Oracle Autonomous Database Serverless  (component: |
| CVE-2026-127506 | 9.9 | 2026-12-15 | Vulnerability in the Oracle Text component of Oracle Database Server.  Supported versions that are affected are 19.3-19. |
| CVE-2026-127507 | 9.8 | 2026-12-15 | Vulnerability in the XML Database component of Oracle Database Server.  Supported versions that are affected are 19.3-19 |
| CVE-2026-127508 | 7.1 | 2026-12-15 | Vulnerability in the XML Database component of Oracle Database Server.  Supported versions that are affected are 23.4.0- |
| CVE-2026-127510 | 7.5 | 2026-12-15 | Vulnerability in the Oracle Financial Services Enterprise Case Management product of Oracle Financial Services Applicati |
| CVE-2026-127511 | 7.5 | 2026-12-15 | Vulnerability in the Oracle Business Intelligence Enterprise Edition product of Oracle Analytics (component: Analytics S |
| CVE-2026-127512 | 7.4 | 2026-12-15 | Vulnerability in the Application Testing Suite product of Oracle Application Testing Suite (component: Load Testing for  |
| CVE-2026-127513 | 8.8 | 2026-12-15 | Vulnerability in the Application Testing Suite product of Oracle Application Testing Suite (component: Load Testing for  |
| CVE-2026-127514 | 8.1 | 2026-12-15 | Vulnerability in the Application Testing Suite product of Oracle Application Testing Suite (component: OpenScript).   Th |
| CVE-2026-127515 | 7.8 | 2026-12-15 | Vulnerability in the Application Testing Suite product of Oracle Application Testing Suite (component: OpenScript).   Th |
| CVE-2026-127516 | 7.8 | 2026-12-15 | Vulnerability in the Application Testing Suite product of Oracle Application Testing Suite (component: OpenScript).   Th |
| CVE-2026-127517 | 7.5 | 2026-12-15 | Vulnerability in the Oracle Commerce Guided Search / Oracle Commerce Experience Manager product of Oracle Commerce (comp |
| CVE-2026-127520 | 8.7 | 2026-12-15 | Vulnerability in the Document Management and Collaboration product of Oracle E-Business Suite (component: Attachments).  |
| CVE-2026-127521 | 8.6 | 2026-12-15 | Vulnerability in the Oracle Customer Support product of Oracle E-Business Suite (component: Update Service Request).  Su |
| CVE-2026-127523 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Teleservice product of Oracle E-Business Suite (component: Rel Only - Internal Operations).  |
| CVE-2026-127524 | 7.2 | 2026-12-15 | Vulnerability in the Oracle Manufacturing Operations Center product of Oracle E-Business Suite (component: Internal Oper |
| CVE-2026-127525 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Field Service product of Oracle E-Business Suite (component: HTML Dispatch Center).  Support |
| CVE-2026-127527 | 7.5 | 2026-12-15 | Vulnerability in the Oracle Partner Management product of Oracle E-Business Suite (component: Internal Operations).  Sup |
| CVE-2026-127528 | 7.2 | 2026-12-15 | Vulnerability in the Oracle Lease and Finance Management product of Oracle E-Business Suite (component: Internal Operati |
| CVE-2026-127529 | 8.2 | 2026-12-15 | Vulnerability in the Oracle Customer Care product of Oracle E-Business Suite (component: Internal Operations).  Supporte |
| CVE-2026-127530 | 7.5 | 2026-12-15 | Vulnerability in the Oracle SDP Number Portability product of Oracle E-Business Suite (component: Internal Operations).  |
| CVE-2026-127531 | 7.2 | 2026-12-15 | Vulnerability in the Oracle SDP Number Portability product of Oracle E-Business Suite (component: Internal Operations).  |
| CVE-2026-127532 | 7.7 | 2026-12-15 | Vulnerability in the Oracle Email Center product of Oracle E-Business Suite (component: Message Component).  Supported v |
| CVE-2026-127533 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Universal Work Queue product of Oracle E-Business Suite (component: Work Provider Site Level |
| CVE-2026-127534 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Application Object Library product of Oracle E-Business Suite (component: AOL function/data  |
| CVE-2026-127536 | 8.5 | 2026-12-15 | Vulnerability in the Oracle CRM Technical Foundation product of Oracle E-Business Suite (component: Application Framewor |
| CVE-2026-127537 | 7.1 | 2026-12-15 | Vulnerability in the Oracle Common Applications Calendar product of Oracle E-Business Suite (component: Applications Cal |
| CVE-2026-127539 | 7.7 | 2026-12-15 | Vulnerability in the Oracle Application Object Library product of Oracle E-Business Suite (component: Core).  Supported  |
| CVE-2026-127540 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Web Applications Desktop Integrator product of Oracle E-Business Suite (component: File down |
| CVE-2026-127541 | 7.2 | 2026-12-15 | Vulnerability in the Oracle Web Applications Desktop Integrator product of Oracle E-Business Suite (component: File down |
| CVE-2026-127542 | 7.2 | 2026-12-15 | Vulnerability in the Oracle Web Applications Desktop Integrator product of Oracle E-Business Suite (component: File down |
| CVE-2026-127543 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Report Manager product of Oracle E-Business Suite (component: Security).  Supported versions |
| CVE-2026-127544 | 7.2 | 2026-12-15 | Vulnerability in the Oracle Lease and Finance Management product of Oracle E-Business Suite (component: Internal Operati |
| CVE-2026-127551 | 7.1 | 2026-12-15 | Vulnerability in the PeopleSoft Enterprise PeopleTools product of Oracle PeopleSoft (component: Ren Server).  Supported  |
| CVE-2026-127556 | 8.1 | 2026-12-15 | Vulnerability in the Siebel CRM Deployment product of Oracle Siebel CRM (component: Siebel Management Console).  Support |
| CVE-2026-127566 | 9.1 | 2026-12-15 | Vulnerability in the Oracle Business Intelligence Enterprise Edition product of Oracle Analytics (component: BI Platform |
| CVE-2026-127572 | 7.5 | 2026-12-15 | Vulnerability in the Oracle VM VirtualBox product of Oracle Virtualization (component: Core).   The supported version th |
| CVE-2026-127573 | 8.2 | 2026-12-15 | Vulnerability in the Oracle VM VirtualBox product of Oracle Virtualization (component: Core).   The supported version th |
| CVE-2026-127580 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Hospitality OPERA 5 Property Services product of Oracle Hospitality Applications (component: |
| CVE-2026-127581 | 9.0 | 2026-12-15 | Vulnerability in the Oracle Hospitality OPERA 5 Property Services product of Oracle Hospitality Applications (component: |
| CVE-2026-127582 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Hyperion Financial Data Quality Management, Enterprise Edition product of Oracle Hyperion (c |
| CVE-2026-127583 | 9.9 | 2026-12-15 | Vulnerability in the Oracle Hyperion Calculation Manager product of Oracle Hyperion (component: Rules).   The supported  |
| CVE-2026-140285 | 7.1 | 2026-12-15 | With WISE enabled, ARKIME_ALLOW_WISE_GUI_CONFIG=true set, and the example PIN left unchanged, an attacker who can reach  |
| CVE-2026-140309 | 7.1 | 2026-12-15 | A local attacker pre-creates a symbolic link at a predictable path (e.g. /tmp/malcolm.answer) pointing at a target file  |
| CVE-2026-140310 | 7.1 | 2026-12-15 | An attacker supplies, or convinces an administrator to import, a Malcolm configuration file (via `--import-malcolm-confi |
| CVE-2026-140311 | 8.7 | 2026-12-15 | An authenticated user with upload access submits an HTML file containing an inline script through FilePond’s process ste |
| CVE-2026-142554 | 7.7 | 2026-12-15 | A flaw was found in pulpcore. Azure Domain storage settings for sas_token, connection_string, and token_credential are n |
| CVE-2026-151629 | 7.8 | 2026-12-15 | Uncontrolled search path element in the update command in AWS CLI v2 versions 2.36.0 through 2.39.0 on Windows might all |
| CVE-2026-151630 | 8.8 | 2026-12-15 | Improper preservation of permissions in the Gen1 to Gen2 migration storage generator in AWS Amplify CLI before 14.6.0 mi |
| CVE-2026-152944 | 7.5 | 2026-12-15 | mcp-atlassian before 0.24.5 contains a denial of service vulnerability that allows users with write access to stall the  |
| CVE-2026-152945 | 7.5 | 2026-12-15 | mcp-atlassian before 0.24.5 contains a denial of service vulnerability that allows remote callers to stall HTTP transpor |
| CVE-2026-152946 | 7.5 | 2026-12-15 | mcp-atlassian before 0.24.5 contains a DNS rebinding vulnerability that allows malicious web pages to use the operator's |
| CVE-2026-152949 | 7.5 | 2026-12-15 | mcp-atlassian before 0.24.5 contains a path traversal vulnerability because several tools insert caller-supplied IDs int |
| CVE-2026-152952 | 9.6 | 2026-12-15 | mcp-atlassian before 0.24.1 contains a path injection and SSRF vulnerability that allows tool callers to make authentica |
| CVE-2026-152962 | 7.5 | 2026-12-15 | mcp-atlassian before 0.24.1 contains a credential disclosure vulnerability in its Jira and Confluence attachment downloa |
| CVE-2026-152963 | 7.1 | 2026-12-15 | mcp-atlassian from 0.22.1 before 0.24.1 contains a server-side request forgery vulnerability in SsrfPinningAdapter that  |
| CVE-2026-152966 | 7.2 | 2026-12-15 | mcp-atlassian from 0.22.0 before 0.24.1, when run with the streamable-http or sse transport, contains a server-side requ |
| CVE-2026-152967 | 7.5 | 2026-12-15 | mcp-atlassian from 0.22.0 before 0.24.0 contains an information disclosure vulnerability in jira_add_comment that silent |
| CVE-2026-152968 | 7.5 | 2026-12-15 | mcp-atlassian from 0.22.0 before 0.24.1 contains a missing path restriction in the ConfluenceFetcher download_attachment |
| CVE-2026-152975 | 8.1 | 2026-12-15 | mcp-atlassian before 0.24.1 contains an authorization bypass vulnerability that allows restricted users to escape JIRA_P |
| CVE-2026-152979 | 10.0 | 2026-12-15 | mcp-atlassian from 0.22.0 before 0.23.1 contains an authentication bypass vulnerability that allows unauthenticated atta |
| CVE-2026-3127 | 8.0 | 2026-12-15 | A flaw was found in realmd. A network attacker can exploit this vulnerability by impersonating an Active Directory (AD)  |
| CVE-2026-71516 | 7.8 | 2026-12-15 | minizip-ng 4.2.2 contains a heap-based buffer overflow in mz_path_is_symlink_target_safe() in mz_os.c that allows an att |
| CVE-2026-153073 | 7.2 | 2026-12-15 | Improper neutralization of special elements in the Windows patch deployment script generator of Cyberwatch Vulnerability |
| CVE-2026-153080 | 7.0 | 2026-12-15 | Uncontrolled search path element in the fr.cyberwatch.agent.pkg LaunchDaemon of the Cyberwatch agent for macOS 3.0 befor |
| CVE-2026-153081 | 7.8 | 2026-12-15 | Uncontrolled search path element in the optional Linux applicative packages scan of Cyberwatch Vulnerability Manager and |
| CVE-2026-153082 | 7.8 | 2026-12-15 | Uncontrolled search path element in the optional Linux Log4j, Spring4Shell and Apache Commons Text scans of Cyberwatch V |
| CVE-2026-152981 | 7.4 | 2026-12-16 | libEtPan through 2.0.1 contains an improper certificate validation vulnerability in mailstream_openssl.c that fails to v |
| CVE-2026-152982 | 7.4 | 2026-12-16 | libEtPan through 2.0.1 contains an improper certificate validation vulnerability in the GnuTLS backend that accepts any  |
| CVE-2026-84459 | 7.1 | 2026-12-16 | Sync-in Desktop is a full-featured application for file synchronization and server access. Prior to 2.2.0, Windows NSIS  |
| CVE-2026-133331 | 7.2 | 2026-12-16 | The FunnelKit Payment Gateway for Stripe WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting v |
| CVE-2026-133408 | 8.8 | 2026-12-16 | The ERP: Complete HR, Accounting & CRM Suite Built for WooCommerce plugin for WordPress is vulnerable to Privilege Escal |
| CVE-2026-136595 | 7.2 | 2026-12-16 | The ERP: Complete HR, Accounting & CRM Suite Built for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Si |
| CVE-2026-142484 | 7.2 | 2026-12-16 | The GPTranslate – Multilingual AI Translation Agent for WordPress: Translate Your Site with AI plugin for WordPress is v |
| CVE-2026-145549 | 7.2 | 2026-12-16 | The Event Tickets Manager for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting via event ti |
| CVE-2026-146672 | 7.2 | 2026-12-16 | The WebToffee eCommerce Marketing Automation – Email marketing, Popups, Email customizer plugin for WordPress is vulnera |
| CVE-2026-151961 | 7.2 | 2026-12-16 | The CodeColorer plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment' parameter in all ver |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-142119 | ONLYOFFICE / Workspace | 2026-12-15 | 2026-12-18 | Unknown |
| CVE-2026-123903 | Broadcom / VMware vCenter Server | 2026-12-15 | 2026-12-18 | Unknown |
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

*Total entries in CISA KEV catalog: 1828*