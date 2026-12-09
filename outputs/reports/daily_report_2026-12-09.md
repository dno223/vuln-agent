# Vulnerability Intelligence Report

**Date:** 2026-12-09  
**Generated:** 2026-12-09T23:05:34Z  

---

## Executive Summary

Our environment faces critical exposure across two primary attack surfaces: Adobe Experience Manager Forms JEE and Fortra DCS for Windows. Among 612 high-severity CVEs, the most dangerous include a deserialization flaw enabling remote code execution (CVSS 8.8), multiple CSRF vulnerabilities enabling arbitrary file reads, and an XXE injection risk. Compounding this, a monitored CVE in F5 BIG-IP APM has been confirmed actively exploited and added to the CISA Known Exploited Vulnerabilities catalog with a remediation deadline of December 12, 2026. Eleven new KEV entries in the past seven days signal an aggressive threat landscape. Immediate action is required to prevent system compromise, data exfiltration, and privilege escalation.

---

## Risk Narrative

Threat actors are actively exploiting known vulnerabilities at an accelerating pace, as evidenced by 11 new CISA KEV additions in a single week. The confirmed exploitation of F5 BIG-IP APM represents an immediate business risk, as APM systems are typically gateway controls protecting sensitive applications. Adobe Experience Manager Forms JEE vulnerabilities expose document workflows and sensitive data to unauthorized access and code execution. Fortra DCS weaknesses create pathways for credential theft and insider privilege abuse. Collectively, these vulnerabilities threaten data confidentiality, operational continuity, and regulatory compliance. Organizations failing to remediate within mandated windows face heightened risk of ransomware deployment, lateral movement, and significant reputational and financial damage.

---

## Prioritized Action Items

1. Patch or mitigate CVE-2026-145717 in F5 BIG-IP APM immediately, as it is actively exploited and carries a CISA-mandated remediation deadline of December 12, 2026.
2. Apply vendor patches for CVE-2026-132868 (CVSS 8.8) in Adobe Experience Manager Forms JEE to eliminate the critical deserialization remote code execution risk.
3. Remediate all Adobe Experience Manager Forms JEE CSRF and XXE vulnerabilities (CVE-2026-122376, CVE-2026-127033, CVE-2026-125727, CVE-2026-125728) to prevent arbitrary file system access.
4. Address Fortra DCS for Windows vulnerabilities including default credential use, insecure password delivery, and local privilege escalation (CVE-2026-123452, CVE-2026-123454, CVE-2026-123456) through vendor patches and configuration hardening.
5. Review and assess exposure to all 11 new CISA KEV entries, particularly those affecting WhatsApp, Linux Kernel, Microsoft .NET Framework, and F5 AI Guardrails, and apply patches on an accelerated schedule.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-121274 | 7.4 | 2026-12-08 | Adobe Experience Manager Forms JEE is affected by a Cross-Site Request Forgery (CSRF) vulnerability that could result in |
| CVE-2026-121275 | 7.5 | 2026-12-08 | Adobe Experience Manager Forms JEE is affected by a Missing Authentication for Critical Function vulnerability that coul |
| CVE-2026-122376 | 8.1 | 2026-12-08 | Adobe Experience Manager Forms JEE is affected by a Cross-Site Request Forgery (CSRF) vulnerability that could lead to a |
| CVE-2026-123452 | 7.8 | 2026-12-08 | A local privilege escalation vulnerability exists in the Fortra DCS for Windows installer. During maintenance or reinsta |
| CVE-2026-123454 | 7.5 | 2026-12-08 | Fortra DCS for Windows uses default Windows credentials when polling administrator-configured ConfigFileURI locations fo |
| CVE-2026-123456 | 7.5 | 2026-12-08 | Fortra DCS for Windows contains an insecure password-delivery mechanism in password-protected attachment workflows. When |
| CVE-2026-125727 | 7.7 | 2026-12-08 | Adobe Experience Manager Forms JEE is affected by an Improper Restriction of XML External Entity Reference ('XXE') vulne |
| CVE-2026-125728 | 7.7 | 2026-12-08 | Adobe Experience Manager Forms JEE is affected by an Improper Restriction of XML External Entity Reference ('XXE') vulne |
| CVE-2026-127033 | 8.1 | 2026-12-08 | Adobe Experience Manager Forms JEE is affected by a Cross-Site Request Forgery (CSRF) vulnerability that could lead to a |
| CVE-2026-132868 | 8.8 | 2026-12-08 | Adobe Experience Manager Forms JEE is affected by a Deserialization of Untrusted Data vulnerability that could result in |
| CVE-2026-132869 | 8.8 | 2026-12-08 | Adobe Experience Manager Forms JEE is affected by an Incorrect Authorization vulnerability that could result in a securi |
| CVE-2026-132874 | 9.6 | 2026-12-08 | Adobe Experience Manager Forms JEE is affected by a Server-Side Request Forgery (SSRF) vulnerability that could result i |
| CVE-2026-132875 | 7.6 | 2026-12-08 | Adobe Experience Manager Forms JEE is affected by a stored Cross-Site Scripting (XSS) vulnerability that could result in |
| CVE-2026-138017 | 8.6 | 2026-12-08 | Acrobat Reader is affected by an Improper Control of Generation of Code ('Code Injection') vulnerability that could resu |
| CVE-2026-138022 | 7.8 | 2026-12-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the  |
| CVE-2026-140061 | 7.8 | 2026-12-08 | Acrobat Reader is affected by an out-of-bounds read vulnerability when parsing a crafted file, which could result in a r |
| CVE-2026-140140 | 7.8 | 2026-12-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the  |
| CVE-2026-140143 | 7.8 | 2026-12-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the  |
| CVE-2026-140158 | 7.8 | 2026-12-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the  |
| CVE-2026-140167 | 7.8 | 2026-12-08 | Acrobat Reader is affected by a Use After Free vulnerability that could result in arbitrary code execution in the contex |
| CVE-2026-140169 | 7.8 | 2026-12-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the  |
| CVE-2026-140172 | 7.8 | 2026-12-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the  |
| CVE-2026-140185 | 7.8 | 2026-12-08 | Acrobat Reader is affected by a Use After Free vulnerability that could result in arbitrary code execution in the contex |
| CVE-2026-140195 | 7.8 | 2026-12-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the  |
| CVE-2026-140198 | 7.8 | 2026-12-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the  |
| CVE-2026-140200 | 7.8 | 2026-12-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the  |
| CVE-2026-140203 | 7.8 | 2026-12-08 | Acrobat Reader is affected by a Stack-based Buffer Overflow vulnerability that could result in arbitrary code execution  |
| CVE-2026-140208 | 7.8 | 2026-12-08 | Acrobat Reader is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the  |
| CVE-2026-140209 | 8.6 | 2026-12-08 | Acrobat Reader is affected by an Improperly Controlled Modification of Object Prototype Attributes ('Prototype Pollution |
| CVE-2026-140210 | 7.3 | 2026-12-08 | Acrobat Reader is affected by an Incorrect Authorization vulnerability that could result in privilege escalation. A low- |
| CVE-2026-140215 | 7.8 | 2026-12-08 | Acrobat Reader is affected by an Uncontrolled Search Path Element vulnerability that could result in arbitrary code exec |
| CVE-2026-146838 | 7.4 | 2026-12-08 | MB_CUR_MAX is incorrectly set to 1 for the CP1255 character set, due to which calling wcrtomb or wcsrtombs with an input |
| CVE-2024-58345 | 7.3 | 2026-12-09 | OS Command Injection Vulnerability in Hitachi Storage Navigator.

This issue affects Hitachi Virtual Storage Platform G1 |
| CVE-2024-58346 | 7.3 | 2026-12-09 | OS Command Injection Vulnerability in Hitachi Storage Navigator.

This issue affects Hitachi Virtual Storage Platform G1 |
| CVE-2024-58347 | 7.3 | 2026-12-09 | OS Command Injection Vulnerability in Hitachi Storage Navigator.

This issue affects Hitachi Virtual Storage Platform G1 |
| CVE-2025-71481 | 8.1 | 2026-12-09 | Shinobi before commit faf94ed6 contains an authentication bypass vulnerability in s.superAuth and superUserAuth that acc |
| CVE-2026-101332 | 8.1 | 2026-12-09 | The BackWPup  WordPress plugin before 5.7.9 does not avoid storing a reusable administrator authentication cookie in the |
| CVE-2026-103698 | 8.1 | 2026-12-09 | The Anti-Malware Security and Brute-Force Firewall WordPress plugin before 4.23.91 does not require authentication on it |
| CVE-2026-103699 | 7.5 | 2026-12-09 | The Anti-Malware Security and Brute-Force Firewall WordPress plugin before 4.23.91 does not use WordPress nonces and bui |
| CVE-2026-103700 | 7.1 | 2026-12-09 | The Anti-Malware Security and Brute-Force Firewall WordPress plugin before 4.23.91 does not escape stored firewall-defin |
| CVE-2026-117589 | 7.2 | 2026-12-09 | The Flying Scripts: Delay JavaScript to Improve Site Speed & Performance WordPress plugin before 1.2.6 does not properly |
| CVE-2026-118044 | 10.0 | 2026-12-09 | The Black-Desk WordPress plugin before 1.10.14 does not perform capability or nonce checks on a request handler and does |
| CVE-2026-118429 | 7.1 | 2026-12-09 | The Duplicator  WordPress plugin before 5.1.1, duplicator-pro WordPress plugin before 5.1.1 does not honour the declared |
| CVE-2026-118441 | 7.5 | 2026-12-09 | The W3 Total Cache WordPress plugin before 2.11.1 does not sanitize and escape some user-supplied input before reusing i |
| CVE-2026-118442 | 7.5 | 2026-12-09 | The W3 Total Cache WordPress plugin before 2.11.1 does not sanitize and escape some user-supplied input before reusing i |
| CVE-2026-118512 | 7.5 | 2026-12-09 | The Complianz GDPR/CCPA Cookie Consent Banner WordPress plugin before 7.5.8 does not escape the placeholder value it inj |
| CVE-2026-118524 | 7.5 | 2026-12-09 | The Complianz GDPR/CCPA Cookie Consent Banner WordPress plugin before 7.5.8 does not escape a value it injects while rew |
| CVE-2026-119633 | 8.8 | 2026-12-09 | The BackWPup – WordPress Backup & Restore Plugin plugin for WordPress is vulnerable to Remote Code Execution in all vers |
| CVE-2026-123457 | 8.8 | 2026-12-09 | Fortra DCS for Windows opens Office attachments through COM automation when applying attachment password protection. The |
| CVE-2026-124275 | 8.0 | 2026-12-09 | A security issue was discovered in Kubernetes where an authenticated user who can create or update a CustomResourceDefin |
| CVE-2026-124661 | 8.2 | 2026-12-09 | The Greenpay Payment Gateway WordPress plugin before 4.0.10, GreenPay Payment Service WordPress plugin before 1.0.8 do n |
| CVE-2026-124800 | 8.8 | 2026-12-09 | The Ajax Login Registration WordPress plugin before 1.0.5 does not build password reset links from a trusted site URL, a |
| CVE-2026-124801 | 8.1 | 2026-12-09 | The Ajax Login Registration WordPress plugin before 1.0.5 does not properly validate password reset tokens, allowing una |
| CVE-2026-125730 | 7.5 | 2026-12-09 | The LiteSpeed Cache WordPress plugin before 7.9.4 does not restrict one of its CDN URL rewriting routines to genuine att |
| CVE-2026-126533 | 8.8 | 2026-12-09 | A security issue was discovered in Kubernetes where an authenticated user who can create resources and control Services, |
| CVE-2026-126674 | 9.8 | 2026-12-09 | The HelpGent  WordPress plugin before 3.1.6 does not validate the extension of files uploaded through a route available  |
| CVE-2026-126690 | 7.1 | 2026-12-09 | The WP STAGING  WordPress plugin before 4.22.0 does not limit its table prefix placeholder rewrite to table names when i |
| CVE-2026-126691 | 7.1 | 2026-12-09 | The WP STAGING  WordPress plugin before 4.22.0 does not restrict its collation compatibility rewrite to table definition |
| CVE-2026-127006 | 7.1 | 2026-12-09 | The Nexi XPay WordPress plugin before 8.5.0 does not sanitize and escape a parameter before outputting it back in a page |
| CVE-2026-127023 | 9.3 | 2026-12-09 | The Coupon API WordPress plugin before 6.2.18 does not properly verify the API key on a public REST route, nor properly  |
| CVE-2026-128820 | 8.1 | 2026-12-09 | The WP STAGING  WordPress plugin before 4.22.0 does not make a staging copy non-bootable when it deletes the copy's data |
| CVE-2026-128839 | 9.9 | 2026-12-09 | The Sirat Demo Importer WordPress plugin before 0.0.2 does not have authorisation and CSRF checks in an AJAX action, nor |
| CVE-2026-132624 | 7.5 | 2026-12-09 | The SiteOrigin Widgets Bundle plugin for WordPress is vulnerable to Local File Inclusion in all versions up to, and incl |
| CVE-2026-133417 | 7.5 | 2026-12-09 | The Seraphinite Accelerator plugin for WordPress is vulnerable to PHP Code Injection in all versions up to, and includin |
| CVE-2026-135181 | 8.2 | 2026-12-09 | The woocommerce-xcore-plugin WordPress plugin before 1.15.3 does not perform authorization checks on some of its REST AP |
| CVE-2026-137752 | 8.4 | 2026-12-09 | Type confusion vulnerability in the key management module. Impact: Successful exploitation of this vulnerability may aff |
| CVE-2026-137757 | 7.4 | 2026-12-09 | Vulnerability of improper authentication in the update module. Impact: Successful exploitation of this vulnerability may |
| CVE-2026-137758 | 8.4 | 2026-12-09 | SQL injection vulnerability in the media library module. Impact: Successful exploitation of this vulnerability may affec |
| CVE-2026-137768 | 7.9 | 2026-12-09 | OOB array vulnerability in the virtualization module. Impact: Successful exploitation of this vulnerability may affect a |
| CVE-2026-137769 | 7.6 | 2026-12-09 | Vulnerability of improper input verification in the configuration framework module. Impact: Successful exploitation of t |
| CVE-2026-137771 | 7.5 | 2026-12-09 | Permission bypass vulnerability in the system service framework. Impact: Successful exploitation of this vulnerability m |
| CVE-2026-140900 | 9.8 | 2026-12-09 | A security vulnerability in HCL Commerce 8.0.0.0 through 8.0.4.30 could allow denial of service, disclosure of user pers |
| CVE-2026-141680 | 8.3 | 2026-12-09 | Incorrect authorization in SiteIsolation in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had comp |
| CVE-2026-141682 | 8.8 | 2026-12-09 | Type confusion in Sources in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineeri |
| CVE-2026-141683 | 8.8 | 2026-12-09 | Use after free in Canvas in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-141685 | 9.6 | 2026-12-09 | Use after free in Input in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-141686 | 8.3 | 2026-12-09 | Buffer overflow in Chromecast in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised the |
| CVE-2026-141687 | 8.8 | 2026-12-09 | Use after free in SVG in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-141689 | 8.3 | 2026-12-09 | Buffer overflow in IndexedDB in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised the  |
| CVE-2026-141690 | 8.8 | 2026-12-09 | Use after free in Editing in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-141691 | 9.6 | 2026-12-09 | Use after free in ANGLE in Google Chrome on on Android prior to 158.0.8127.107 allowed a remote attacker to execute arbi |
| CVE-2026-141692 | 9.6 | 2026-12-09 | Out of bounds write in ANGLE in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute a |
| CVE-2026-141693 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141695 | 8.8 | 2026-12-09 | Out of bounds read in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-141697 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141698 | 8.8 | 2026-12-09 | Use after free in Track in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-141700 | 9.6 | 2026-12-09 | Use after free in Linux Toolkit Theming in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging so |
| CVE-2026-141701 | 9.6 | 2026-12-09 | Use after free in Chromoting in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary cod |
| CVE-2026-141702 | 9.6 | 2026-12-09 | Use after free in PageInfo in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineer |
| CVE-2026-141703 | 8.8 | 2026-12-09 | Use after free in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141705 | 8.8 | 2026-12-09 | Use after free in Selection in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code |
| CVE-2026-141707 | 9.6 | 2026-12-09 | Use after free in Blink AI in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute arb |
| CVE-2026-141708 | 8.8 | 2026-12-09 | Use after free in Encrypted in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code |
| CVE-2026-141709 | 8.8 | 2026-12-09 | Use after free in Inline in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-141710 | 9.6 | 2026-12-09 | Use after free in SurfaceCapture in Google Chrome on on Windows prior to 158.0.8127.107 allowed a remote attacker levera |
| CVE-2026-141711 | 9.6 | 2026-12-09 | Use after free in Navigation in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary cod |
| CVE-2026-141712 | 8.3 | 2026-12-09 | Use after free in Accessibility in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised t |
| CVE-2026-141714 | 9.6 | 2026-12-09 | Use after free in FedCM in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code out |
| CVE-2026-141715 | 8.8 | 2026-12-09 | Type confusion in Bindings in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code  |
| CVE-2026-141716 | 8.8 | 2026-12-09 | Memory corruption in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute arbitr |
| CVE-2026-141717 | 8.8 | 2026-12-09 | Use after free in Forms in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-141718 | 8.3 | 2026-12-09 | Use after free in ServiceWorker in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised t |
| CVE-2026-141719 | 9.6 | 2026-12-09 | Use after free in Browser in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineeri |
| CVE-2026-141720 | 8.8 | 2026-12-09 | Use after free in Media in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-141721 | 8.8 | 2026-12-09 | Use after free in Loader in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-141722 | 9.6 | 2026-12-09 | Use after free in Preload in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code o |
| CVE-2026-141724 | 8.8 | 2026-12-09 | Use after free in DOM in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-141725 | 9.6 | 2026-12-09 | Use after free in Browser in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineeri |
| CVE-2026-141727 | 8.8 | 2026-12-09 | Use after free in Paint in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-141728 | 8.8 | 2026-12-09 | Use after free in Animation in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute ar |
| CVE-2026-141729 | 9.6 | 2026-12-09 | Buffer overflow in ANGLE in Google Chrome on on Android prior to 158.0.8127.107 allowed a remote attacker to execute arb |
| CVE-2026-141730 | 7.5 | 2026-12-09 | Race condition in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141732 | 8.8 | 2026-12-09 | Use after free in Skia in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code insi |
| CVE-2026-141733 | 8.8 | 2026-12-09 | Buffer overflow in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-141735 | 8.8 | 2026-12-09 | Use after free in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141736 | 9.6 | 2026-12-09 | Buffer overflow in ANGLE in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code ou |
| CVE-2026-141738 | 8.3 | 2026-12-09 | Use after free in ANGLE in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised the rende |
| CVE-2026-141741 | 9.6 | 2026-12-09 | Out of bounds write in Tint in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code |
| CVE-2026-141742 | 9.6 | 2026-12-09 | Use after free in Autofill in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code  |
| CVE-2026-141743 | 8.8 | 2026-12-09 | Use after free in WebGPU in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-141746 | 8.8 | 2026-12-09 | Use after free in DOM in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-141747 | 8.8 | 2026-12-09 | Use after free in Input in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-141748 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141749 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141750 | 8.8 | 2026-12-09 | Use after free in Services in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code  |
| CVE-2026-141752 | 8.8 | 2026-12-09 | Use after free in Forms in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-141753 | 9.6 | 2026-12-09 | Out of bounds write in Dawn in Google Chrome on on Android prior to 158.0.8127.107 allowed a remote attacker to potentia |
| CVE-2026-141754 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute arbitrary |
| CVE-2026-141755 | 9.6 | 2026-12-09 | Type confusion in ANGLE in Google Chrome on on Android prior to 158.0.8127.107 allowed a remote attacker to potentially  |
| CVE-2026-141757 | 8.8 | 2026-12-09 | Use after free in Blink in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute arbitr |
| CVE-2026-141758 | 8.8 | 2026-12-09 | Use after free in Blink in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-141759 | 7.5 | 2026-12-09 | Buffer overflow in Skia in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised the rende |
| CVE-2026-141760 | 8.8 | 2026-12-09 | Out of bounds write in Loader in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute  |
| CVE-2026-141761 | 8.8 | 2026-12-09 | Buffer overflow in WebCodecs in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary cod |
| CVE-2026-141764 | 8.8 | 2026-12-09 | Out of bounds read in Blink in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code |
| CVE-2026-141765 | 8.8 | 2026-12-09 | Use after free in Forms in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-141766 | 9.6 | 2026-12-09 | Use after free in Network in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code o |
| CVE-2026-141767 | 8.8 | 2026-12-09 | Out of bounds write in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-141768 | 8.3 | 2026-12-09 | Use after free in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised the renderer |
| CVE-2026-141769 | 8.3 | 2026-12-09 | Race condition in FileSystem in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engine |
| CVE-2026-141770 | 8.8 | 2026-12-09 | Concurrent execution using shared resource with improper synchronization in V8 in Google Chrome prior to 158.0.8127.107  |
| CVE-2026-141772 | 8.3 | 2026-12-09 | Use after free in Prerender in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised the r |
| CVE-2026-141773 | 8.8 | 2026-12-09 | Out of bounds write in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute arbi |
| CVE-2026-141774 | 8.8 | 2026-12-09 | Use after free in Safebrowsing in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary c |
| CVE-2026-141775 | 7.5 | 2026-12-09 | Buffer overflow in Skia in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised the rende |
| CVE-2026-141776 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141777 | 9.6 | 2026-12-09 | Out of bounds write in Dawn in Google Chrome on on Windows prior to 158.0.8127.107 allowed a remote attacker to potentia |
| CVE-2026-141778 | 9.6 | 2026-12-09 | Use after free in Skia in Google Chrome on on Android prior to 158.0.8127.107 allowed a remote attacker to execute arbit |
| CVE-2026-141780 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute arbitrary |
| CVE-2026-141781 | 8.8 | 2026-12-09 | Out of bounds write in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-141782 | 9.6 | 2026-12-09 | Use after free in Bluetooth in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code |
| CVE-2026-141783 | 9.6 | 2026-12-09 | Use after free in Extensions in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engine |
| CVE-2026-141784 | 8.3 | 2026-12-09 | Integer overflow in Skia in Google Chrome on on Android prior to 158.0.8127.107 allowed a remote attacker who had compro |
| CVE-2026-141785 | 9.6 | 2026-12-09 | Use after free in ANGLE in Google Chrome on on Android prior to 158.0.8127.107 allowed a remote attacker to execute arbi |
| CVE-2026-141786 | 8.3 | 2026-12-09 | Use after free in ServiceWorker in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised t |
| CVE-2026-141789 | 8.8 | 2026-12-09 | Out of bounds write in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-141790 | 8.3 | 2026-12-09 | Use after free in History in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised the ren |
| CVE-2026-141791 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141792 | 8.8 | 2026-12-09 | Out of bounds read in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-141793 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141794 | 8.8 | 2026-12-09 | Use after free in DOM in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute arbitrar |
| CVE-2026-141795 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141796 | 9.6 | 2026-12-09 | Use after free in Skia in Google Chrome on on Android prior to 158.0.8127.107 allowed a remote attacker to potentially e |
| CVE-2026-141797 | 8.8 | 2026-12-09 | Use after free in Editing in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-141798 | 8.8 | 2026-12-09 | Buffer overflow in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-141800 | 9.6 | 2026-12-09 | Incorrect authorization in FileSystem in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging soci |
| CVE-2026-141801 | 8.8 | 2026-12-09 | Use after free in Media in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-141803 | 9.6 | 2026-12-09 | Out of bounds write in Dawn in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute ar |
| CVE-2026-141804 | 8.3 | 2026-12-09 | Use after free in Mobile in Google Chrome on on iOS prior to 158.0.8127.107 allowed a remote attacker who had compromise |
| CVE-2026-141805 | 9.6 | 2026-12-09 | Use after free in Selection in Google Chrome on on Android prior to 158.0.8127.107 allowed a remote attacker to potentia |
| CVE-2026-141806 | 9.6 | 2026-12-09 | Incorrect authorization in FileSystem in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging soci |
| CVE-2026-141808 | 8.8 | 2026-12-09 | Use after free in WebXR in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-141809 | 9.6 | 2026-12-09 | Improper input validation in GPU in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execu |
| CVE-2026-141812 | 8.8 | 2026-12-09 | Use after free in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141813 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute arbitrary |
| CVE-2026-141814 | 8.8 | 2026-12-09 | Buffer overflow in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-141817 | 8.8 | 2026-12-09 | Use after free in Paint in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-141819 | 8.8 | 2026-12-09 | Use after free in ServiceWorker in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary  |
| CVE-2026-141820 | 8.8 | 2026-12-09 | Use after free in WebCodecs in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code |
| CVE-2026-141821 | 7.5 | 2026-12-09 | Race condition in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141822 | 8.8 | 2026-12-09 | Out of bounds read in Cache in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code |
| CVE-2026-141823 | 9.6 | 2026-12-09 | Use after free in Accessibility in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary  |
| CVE-2026-141825 | 9.6 | 2026-12-09 | Out of bounds write in Tint in Google Chrome on on Mac prior to 158.0.8127.107 allowed a remote attacker to potentially  |
| CVE-2026-141828 | 8.8 | 2026-12-09 | Out of bounds read in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-141829 | 8.8 | 2026-12-09 | Use after free in Compositing in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary co |
| CVE-2026-141830 | 9.6 | 2026-12-09 | Use after free in Payments in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineer |
| CVE-2026-141831 | 8.3 | 2026-12-09 | Type confusion in Accessibility in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised t |
| CVE-2026-141834 | 7.5 | 2026-12-09 | Buffer overflow in Skia in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised the rende |
| CVE-2026-141835 | 8.3 | 2026-12-09 | Buffer overflow in Skia in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised the rende |
| CVE-2026-141836 | 8.8 | 2026-12-09 | Use after free in Object in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-141837 | 9.6 | 2026-12-09 | Use after free in PictureInPicture in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social  |
| CVE-2026-141838 | 8.8 | 2026-12-09 | Type confusion in Sources in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineeri |
| CVE-2026-141839 | 8.8 | 2026-12-09 | Use after free in IndexedDB in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code |
| CVE-2026-141840 | 9.6 | 2026-12-09 | Use after free in Auth in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code outs |
| CVE-2026-141841 | 9.6 | 2026-12-09 | Out of bounds write in ANGLE in Google Chrome on on Android prior to 158.0.8127.107 allowed a remote attacker to potenti |
| CVE-2026-141842 | 9.6 | 2026-12-09 | Incorrect authorization in FileSystem in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging soci |
| CVE-2026-141843 | 8.8 | 2026-12-09 | Use after free in PDF in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-141844 | 9.6 | 2026-12-09 | Use after free in QUIC in Google Chrome on on Android prior to 158.0.8127.107 allowed a remote attacker to execute arbit |
| CVE-2026-141846 | 8.8 | 2026-12-09 | Use after free in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141847 | 9.6 | 2026-12-09 | Use after free in Skia in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute arbitra |
| CVE-2026-141848 | 8.8 | 2026-12-09 | Use after free in WebXR in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-141850 | 8.8 | 2026-12-09 | Use after free in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141852 | 8.8 | 2026-12-09 | Integer overflow in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code insi |
| CVE-2026-141855 | 8.8 | 2026-12-09 | Integer overflow in WebAudio in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute a |
| CVE-2026-141856 | 8.3 | 2026-12-09 | Use after free in XR in Google Chrome on on Android prior to 158.0.8127.107 allowed a remote attacker who had compromise |
| CVE-2026-141857 | 9.6 | 2026-12-09 | Use after free in Web Authentication (Passkeys & Security Keys) in Google Chrome prior to 158.0.8127.107 allowed a remot |
| CVE-2026-141858 | 9.6 | 2026-12-09 | Use after free in WebRTC in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code ou |
| CVE-2026-141859 | 9.6 | 2026-12-09 | Use after free in FedCM in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-141860 | 8.8 | 2026-12-09 | Use after free in DOM in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-141861 | 9.6 | 2026-12-09 | Use after free in Browser in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineeri |
| CVE-2026-141862 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141863 | 8.8 | 2026-12-09 | Concurrent execution using shared resource with improper synchronization in CSS in Google Chrome prior to 158.0.8127.107 |
| CVE-2026-141865 | 7.5 | 2026-12-09 | Out of bounds write in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised the ren |
| CVE-2026-141867 | 8.8 | 2026-12-09 | Type confusion in Turbolev in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code  |
| CVE-2026-141868 | 8.8 | 2026-12-09 | Use after free in History in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-141869 | 9.6 | 2026-12-09 | Use after free in Ozone in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-141870 | 9.6 | 2026-12-09 | Use after free in Cast in Google Chrome prior to 158.0.8127.107 allowed an adjacent attacker to potentially execute arbi |
| CVE-2026-141872 | 8.8 | 2026-12-09 | Buffer overflow in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-141873 | 8.8 | 2026-12-09 | Use after free in Blink in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-141874 | 9.6 | 2026-12-09 | Use after free in Views in Google Chrome on on Windows prior to 158.0.8127.107 allowed a remote attacker leveraging soci |
| CVE-2026-141875 | 8.8 | 2026-12-09 | Use after free in Layout in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-141876 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141877 | 9.6 | 2026-12-09 | Integer overflow in Skia in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute arbit |
| CVE-2026-141878 | 9.6 | 2026-12-09 | Incomplete cleanup in Build in Google Chrome prior to 158.0.8127.107 allowed a local attacker to potentially execute arb |
| CVE-2026-141879 | 8.8 | 2026-12-09 | Use after free in GarbageCollection in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitr |
| CVE-2026-141881 | 8.8 | 2026-12-09 | Use after free in Animation in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code |
| CVE-2026-141882 | 8.8 | 2026-12-09 | Use after free in Input in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-141883 | 8.3 | 2026-12-09 | Use after free in Extensions in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised the  |
| CVE-2026-141884 | 9.6 | 2026-12-09 | Use after free in FedCM in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-141885 | 9.6 | 2026-12-09 | Buffer overflow in ANGLE in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code ou |
| CVE-2026-141886 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141887 | 9.6 | 2026-12-09 | Improper state validation in ANGLE in Google Chrome on on Android prior to 158.0.8127.107 allowed a remote attacker to p |
| CVE-2026-141888 | 8.8 | 2026-12-09 | Use after free in ServiceWorker in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social eng |
| CVE-2026-141889 | 9.6 | 2026-12-09 | Use after free in Plugins in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code o |
| CVE-2026-141893 | 8.3 | 2026-12-09 | Race condition in Dawn in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute arbitra |
| CVE-2026-141895 | 8.8 | 2026-12-09 | Code injection in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141896 | 8.8 | 2026-12-09 | Use after free in Fonts in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-141897 | 8.8 | 2026-12-09 | Use after free in Encrypted in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code |
| CVE-2026-141898 | 9.6 | 2026-12-09 | Use after free in FileSystem in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to potentially execute a |
| CVE-2026-141899 | 8.3 | 2026-12-09 | Buffer overflow in Autofill in Google Chrome prior to 158.0.8127.107 allowed a remote attacker who had compromised the r |
| CVE-2026-141902 | 8.8 | 2026-12-09 | Use after free in V8 in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-141903 | 8.8 | 2026-12-09 | Use after free in Layout in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-141905 | 7.5 | 2026-12-09 | Concurrent execution using shared resource with improper synchronization in V8 in Google Chrome prior to 158.0.8127.107  |
| CVE-2026-141908 | 9.6 | 2026-12-09 | Use after free in FedCM in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-147482 | 10.0 | 2026-12-09 | A security vulnerability has been detected in ABUS Secvest up to 3.01.31. Affected is an unknown function of the compone |
| CVE-2026-147484 | 9.9 | 2026-12-09 | A vulnerability has been found in Finsys Dockhand up to 1.0.54. This affects the function saveStackComposeFile of the fi |
| CVE-2026-147537 | 7.3 | 2026-12-09 | A security flaw has been discovered in AnQiCMS up to 3.8.4. This issue affects some unknown processing of the file /sear |
| CVE-2026-147543 | 7.3 | 2026-12-09 | A flaw has been found in drylikov SupaNext CMS up to 74170af31eee24700232de9bc67ca5b6a398abb5. This affects an unknown f |
| CVE-2026-147617 | 7.1 | 2026-12-09 | AVideo before 29.9.0 contains an authorization bypass vulnerability in getLiveKey.json.php where a forged token skips ow |
| CVE-2026-147640 | 7.5 | 2026-12-09 | Traefik from 3.0.0 before 3.7.20 contains an unbounded memory consumption vulnerability in the Compress middleware's Bro |
| CVE-2026-147650 | 9.9 | 2026-12-09 | Froxlor 2.1.0 before 2.3.17 contains a link-following vulnerability in FileDir::makeCorrectDir(), which resolves only on |
| CVE-2026-147652 | 8.1 | 2026-12-09 | Froxlor 2.2.0 before 2.3.17 contains a PHP code injection vulnerability in its installer, which writes the MySQL passwor |
| CVE-2026-147653 | 9.1 | 2026-12-09 | Froxlor from 2.0.24 before 2.3.17 contains an argument injection vulnerability that allows admins with change_serversett |
| CVE-2026-147654 | 7.5 | 2026-12-09 | Froxlor before 2.3.17 contains a race condition in FileDir::mkDirWithCorrectOwnership() that allows customers to redirec |
| CVE-2026-147655 | 8.8 | 2026-12-09 | OpenBao before 2.6.6 and 2.7.x before 2.7.3 does not enforce the ingress listener's configuration on requests that a sta |
| CVE-2026-147656 | 8.8 | 2026-12-09 | OpenBao before 2.6.6 and 2.7.3 contains a privilege escalation vulnerability that allows authenticated users to assume o |
| CVE-2026-147657 | 7.5 | 2026-12-09 | The DNSSEC verifier in the hickory-net crate of Hickory DNS before 0.26.4 accepts negative responses for queries in sign |
| CVE-2026-147660 | 9.8 | 2026-12-09 | Hickory DNS from 0.26.0-beta.1 before 0.26.4 contains a DNSSEC validation bypass vulnerability because its validation ca |
| CVE-2026-147661 | 7.5 | 2026-12-09 | hickory-proto (Hickory DNS) before 0.26.4 pre-allocates the query vector during message decoding using the QDCOUNT value |
| CVE-2026-147662 | 7.5 | 2026-12-09 | Hickory-dns from 0.25.2 before 0.26.4 contains a denial of service vulnerability because its Prometheus metrics HTTP ser |
| CVE-2026-147665 | 9.8 | 2026-12-09 | Hickory DNS hickory-net 0.26.0-beta.1 before 0.26.4 and hickory-proto through 0.26.0-alpha.1 contain a DNSSEC validation |
| CVE-2026-147668 | 7.5 | 2026-12-09 | imgproxy from 4.0.0 before 4.0.21 contains a reachable assertion in the BMP decoder that lets unauthenticated attackers  |
| CVE-2026-147669 | 7.5 | 2026-12-09 | imgproxy versions from 4.0.12 before 4.0.21 contain an integer overflow in the bundled BMP loader row buffer sizing that |
| CVE-2026-147670 | 7.5 | 2026-12-09 | Kerberos.io Agent before 3.14.4 contains a missing authentication vulnerability that allows unauthenticated attackers to |
| CVE-2026-147671 | 7.5 | 2026-12-09 | Kerberos.io Agent before 3.14.4 contains a missing authentication vulnerability in the /ws WebSocket endpoint that allow |
| CVE-2026-147672 | 7.4 | 2026-12-09 | Kerberos.io Agent before 3.14.4 contains an improper certificate validation vulnerability that allows network attackers  |
| CVE-2026-147674 | 7.5 | 2026-12-09 | Kerberos Agent before 3.14.4 contains an information disclosure vulnerability that allows unauthenticated attackers to a |
| CVE-2026-147675 | 7.5 | 2026-12-09 | Kerberos Agent before 3.13.0 contains a path traversal vulnerability that allows unauthenticated attackers to read arbit |
| CVE-2026-147680 | 8.4 | 2026-12-09 | LiteLLM proxy from 1.63.2 before 1.103.0 adds deployments built from client-supplied api_key, api_base, or base_url to t |
| CVE-2026-147843 | 8.8 | 2026-12-09 | Horde IMP before 7.2.2 contains a cross-site request forgery vulnerability in IMP_Basic_Search::_init() that allows remo |
| CVE-2026-147844 | 8.8 | 2026-12-09 | Horde Imap_Client before 3.3.4 contains an IMAP command injection vulnerability that allows attackers to inject commands |
| CVE-2026-147845 | 8.8 | 2026-12-09 | Horde Imap_Client before 3.3.4 contains an IMAP command injection vulnerability that allows attackers to inject commands |
| CVE-2026-147846 | 8.3 | 2026-12-09 | Wiredoor before 1.8.2 contains a mass assignment vulnerability that allows attackers holding any node personal access to |
| CVE-2026-147847 | 7.4 | 2026-12-09 | Palmr through 3.3.2-beta contains a missing authentication vulnerability in the adminPreValidation hook that skips JWT v |
| CVE-2026-147852 | 9.6 | 2026-12-09 | Improper input validation in FileSystem in Google Chrome prior to 159.0.8154.58 allowed a remote attacker leveraging soc |
| CVE-2026-147855 | 8.3 | 2026-12-09 | Use after free in Ozone in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromised the render |
| CVE-2026-147857 | 7.5 | 2026-12-09 | Use after free in WebMCP in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromised the rende |
| CVE-2026-147862 | 8.3 | 2026-12-09 | Use after free in Compositing in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromised the  |
| CVE-2026-147868 | 8.8 | 2026-12-09 | Use after free in PDFium in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-147870 | 9.6 | 2026-12-09 | Use after free in Images in Google Chrome prior to 159.0.8154.58 allowed a remote attacker leveraging social engineering |
| CVE-2026-147875 | 9.6 | 2026-12-09 | Use after free in WebView in Google Chrome on on Android prior to 159.0.8154.58 allowed a remote attacker to execute arb |
| CVE-2026-147879 | 8.8 | 2026-12-09 | Buffer overflow in DevTools in Google Chrome prior to 159.0.8154.58 allowed a remote attacker leveraging social engineer |
| CVE-2026-147880 | 9.6 | 2026-12-09 | Use after free in Cast in Google Chrome prior to 159.0.8154.58 allowed an adjacent attacker leveraging social engineerin |
| CVE-2026-147881 | 8.3 | 2026-12-09 | Buffer overflow in GPU in Google Chrome on on Windows prior to 159.0.8154.58 allowed a remote attacker who had compromis |
| CVE-2026-147883 | 8.3 | 2026-12-09 | Incorrect reference resolution in DevTools in Google Chrome on on Mac prior to 159.0.8154.58 allowed a remote attacker w |
| CVE-2026-147885 | 8.3 | 2026-12-09 | Incorrect authorization in Core in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromised th |
| CVE-2026-147888 | 7.5 | 2026-12-09 | Race condition in V8 in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code inside  |
| CVE-2026-147890 | 9.6 | 2026-12-09 | Use after free in USB in Google Chrome prior to 159.0.8154.58 allowed a remote attacker leveraging social engineering to |
| CVE-2026-147891 | 9.6 | 2026-12-09 | Use after free in Device in Google Chrome on on Android prior to 159.0.8154.58 allowed a remote attacker to execute arbi |
| CVE-2026-147895 | 8.8 | 2026-12-09 | Use after free in Loader in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-147896 | 9.6 | 2026-12-09 | Use after free in Media in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code outs |
| CVE-2026-147897 | 9.6 | 2026-12-09 | Use after free in Google Lens in Google Chrome prior to 159.0.8154.58 allowed a remote attacker leveraging social engine |
| CVE-2026-147902 | 8.8 | 2026-12-09 | Concurrent execution using shared resource with improper synchronization in V8 in Google Chrome prior to 159.0.8154.58 a |
| CVE-2026-147905 | 9.6 | 2026-12-09 | Use after free in Views in Google Chrome on on Windows prior to 159.0.8154.58 allowed a remote attacker to potentially e |
| CVE-2026-147906 | 8.3 | 2026-12-09 | Missing authorization in Chromoting in Google Chrome on on Windows prior to 159.0.8154.58 allowed a remote attacker who  |
| CVE-2026-147909 | 8.3 | 2026-12-09 | Use after free in Google Lens in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromised the  |
| CVE-2026-147910 | 8.8 | 2026-12-09 | Out of bounds write in GPU in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-147911 | 9.6 | 2026-12-09 | Use after free in DNS in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentially execute arbitrary |
| CVE-2026-147913 | 9.6 | 2026-12-09 | Use after free in ANGLE in Google Chrome on on Android prior to 159.0.8154.58 allowed a remote attacker to potentially e |
| CVE-2026-147914 | 8.3 | 2026-12-09 | Privilege elevation in Core in Google Chrome on on Mac prior to 159.0.8154.58 allowed a remote attacker who had compromi |
| CVE-2026-147916 | 9.6 | 2026-12-09 | Out of bounds read in ANGLE in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentially execute arb |
| CVE-2026-147920 | 8.3 | 2026-12-09 | Use after free in Device in Google Chrome on on Android prior to 159.0.8154.58 allowed a remote attacker who had comprom |
| CVE-2026-147925 | 7.5 | 2026-12-09 | Race condition in Views in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to obtain sensitive informatio |
| CVE-2026-147927 | 8.3 | 2026-12-09 | Buffer overflow in CrashReporting in Google Chrome on on Windows prior to 159.0.8154.58 allowed a remote attacker who ha |
| CVE-2026-147929 | 9.6 | 2026-12-09 | Improper neutralization of special elements in output used by a downstream component in Printing in Google Chrome on on  |
| CVE-2026-147931 | 8.8 | 2026-12-09 | Buffer overflow in Fonts in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-147933 | 9.6 | 2026-12-09 | Buffer overflow in ANGLE in Google Chrome on on Android prior to 159.0.8154.58 allowed a remote attacker to execute arbi |
| CVE-2026-147937 | 8.8 | 2026-12-09 | Use after free in WebAudio in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-147938 | 9.6 | 2026-12-09 | Memory corruption in Media in Google Chrome on on Windows prior to 159.0.8154.58 allowed a remote attacker to execute ar |
| CVE-2026-147939 | 9.6 | 2026-12-09 | Use after free in Chromoting in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code |
| CVE-2026-147941 | 9.6 | 2026-12-09 | Out of bounds write in ANGLE in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentially execute ar |
| CVE-2026-147945 | 9.6 | 2026-12-09 | Incorrect reference resolution in ANGLE in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentially |
| CVE-2026-147950 | 9.6 | 2026-12-09 | Use after free in Extensions in Google Chrome prior to 159.0.8154.58 allowed a remote attacker leveraging social enginee |
| CVE-2026-147952 | 8.8 | 2026-12-09 | Improper state validation in V8 in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentially execute |
| CVE-2026-147954 | 9.6 | 2026-12-09 | Use after free in Proxy in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentially execute arbitra |
| CVE-2026-147955 | 9.6 | 2026-12-09 | Out of bounds write in Tint in Google Chrome on on Windows prior to 159.0.8154.58 allowed a remote attacker to execute a |
| CVE-2026-147956 | 9.6 | 2026-12-09 | Use after free in Core in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code outsi |
| CVE-2026-147960 | 8.8 | 2026-12-09 | Use after free in Blink in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code insi |
| CVE-2026-147962 | 9.6 | 2026-12-09 | Use after free in FileSystem in Google Chrome prior to 159.0.8154.58 allowed a remote attacker leveraging social enginee |
| CVE-2026-147963 | 8.8 | 2026-12-09 | Use after free in Desktop in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-147964 | 8.8 | 2026-12-09 | Use after free in PDFium in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-147965 | 9.6 | 2026-12-09 | Out of bounds write in Tint in Google Chrome on on Windows prior to 159.0.8154.58 allowed a remote attacker to potential |
| CVE-2026-147966 | 8.8 | 2026-12-09 | Use after free in DOM in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-147967 | 8.8 | 2026-12-09 | Use after free in Bindings in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-147970 | 9.6 | 2026-12-09 | Buffer overflow in ShapeDetection in Google Chrome on on Android prior to 159.0.8154.58 allowed a remote attacker to pot |
| CVE-2026-147972 | 8.8 | 2026-12-09 | Type confusion in Extensions in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentially execute ar |
| CVE-2026-147973 | 9.6 | 2026-12-09 | Privilege elevation in OptimizationGuide in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentiall |
| CVE-2026-147975 | 7.5 | 2026-12-09 | Type confusion in Extensions in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromised the r |
| CVE-2026-147982 | 9.6 | 2026-12-09 | Use after free in Browser in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code ou |
| CVE-2026-147984 | 8.8 | 2026-12-09 | Out of bounds read in CSS in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-147987 | 9.6 | 2026-12-09 | Memory corruption in ANGLE in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentially execute arbi |
| CVE-2026-147989 | 9.6 | 2026-12-09 | Use of uninitialized variable in Dawn in Google Chrome on on Android prior to 159.0.8154.58 allowed a remote attacker to |
| CVE-2026-147996 | 8.3 | 2026-12-09 | Out of bounds write in GPU in Google Chrome on on Android prior to 159.0.8154.58 allowed a remote attacker who had compr |
| CVE-2026-147998 | 9.6 | 2026-12-09 | Use after free in Mobile in Google Chrome on on iOS prior to 159.0.8154.58 allowed a remote attacker to potentially exec |
| CVE-2026-148002 | 9.0 | 2026-12-09 | Use after free in Network in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromised the rend |
| CVE-2026-148005 | 8.8 | 2026-12-09 | Use after free in Paint in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code insi |
| CVE-2026-148012 | 8.3 | 2026-12-09 | Use after free in Compositing in Google Chrome on on Android prior to 159.0.8154.58 allowed a remote attacker who had co |
| CVE-2026-148017 | 8.8 | 2026-12-09 | Use after free in Chromecast in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code |
| CVE-2026-148023 | 9.6 | 2026-12-09 | Buffer overflow in WebGL in Google Chrome on on Android prior to 159.0.8154.58 allowed a remote attacker to execute arbi |
| CVE-2026-148024 | 8.3 | 2026-12-09 | Security issue in CacheStorage in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromised the |
| CVE-2026-148027 | 8.8 | 2026-12-09 | Buffer overflow in PDFium in Google Chrome prior to 159.0.8154.58 allowed a remote attacker leveraging social engineerin |
| CVE-2026-148028 | 8.3 | 2026-12-09 | Incorrect reference resolution in Metrics in Google Chrome on on Mac prior to 159.0.8154.58 allowed a remote attacker wh |
| CVE-2026-148029 | 8.3 | 2026-12-09 | Use after free in Printing in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromised the ren |
| CVE-2026-148031 | 9.6 | 2026-12-09 | Buffer overflow in GPU in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code outsi |
| CVE-2026-148033 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code inside  |
| CVE-2026-148034 | 8.8 | 2026-12-09 | Use after free in Input in Google Chrome prior to 159.0.8154.58 allowed a remote attacker leveraging social engineering  |
| CVE-2026-148036 | 9.6 | 2026-12-09 | Use after free in Payments in Google Chrome on on Android prior to 159.0.8154.58 allowed a remote attacker leveraging so |
| CVE-2026-148037 | 8.3 | 2026-12-09 | Use after free in ANGLE in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromised the render |
| CVE-2026-148039 | 8.8 | 2026-12-09 | Buffer overflow in V8 in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-148044 | 9.6 | 2026-12-09 | Use after free in Safebrowsing in Google Chrome prior to 159.0.8154.58 allowed a remote attacker leveraging social engin |
| CVE-2026-148045 | 9.6 | 2026-12-09 | Buffer overflow in Dawn in Google Chrome on on Android prior to 159.0.8154.58 allowed a remote attacker to execute arbit |
| CVE-2026-148047 | 8.8 | 2026-12-09 | Use after free in Media in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code insi |
| CVE-2026-148048 | 8.8 | 2026-12-09 | Use after free in WebRTC in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-148049 | 8.6 | 2026-12-09 | Use after free in Google Lens in Google Chrome prior to 159.0.8154.58 allowed a local attacker to execute arbitrary code |
| CVE-2026-148050 | 9.6 | 2026-12-09 | Missing authorization in Updater in Google Chrome on on Windows prior to 159.0.8154.58 allowed a local attacker to execu |
| CVE-2026-148051 | 8.8 | 2026-12-09 | Use after free in DOM in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentially execute arbitrary |
| CVE-2026-148052 | 8.8 | 2026-12-09 | Use after free in MediaStream in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary cod |
| CVE-2026-148058 | 9.0 | 2026-12-09 | Use after free in Network in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentially execute arbit |
| CVE-2026-148059 | 8.3 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromised the renderer  |
| CVE-2026-148060 | 8.8 | 2026-12-09 | Type confusion in V8 in Google Chrome prior to 159.0.8154.58 allowed a remote attacker leveraging social engineering to  |
| CVE-2026-148064 | 9.6 | 2026-12-09 | Privilege elevation in Mobile in Google Chrome on on iOS prior to 159.0.8154.58 allowed a remote attacker to potentially |
| CVE-2026-148065 | 8.3 | 2026-12-09 | Use after free in PictureInPicture in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromised |
| CVE-2026-148066 | 8.3 | 2026-12-09 | Buffer overflow in ANGLE in Google Chrome on on Android prior to 159.0.8154.58 allowed a remote attacker who had comprom |
| CVE-2026-148068 | 8.8 | 2026-12-09 | Use after free in Extensions in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code |
| CVE-2026-148071 | 8.3 | 2026-12-09 | Incorrect authorization in Chromecast in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromi |
| CVE-2026-148077 | 9.6 | 2026-12-09 | Out of bounds write in ANGLE in Google Chrome on on Windows prior to 159.0.8154.58 allowed a remote attacker to potentia |
| CVE-2026-148079 | 9.6 | 2026-12-09 | Use after free in Notifications in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentially execute |
| CVE-2026-148080 | 8.8 | 2026-12-09 | Use after free in DOM in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-148083 | 9.6 | 2026-12-09 | Use after free in Core in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentially execute arbitrar |
| CVE-2026-148084 | 8.3 | 2026-12-09 | Integer overflow in Partition in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromised the  |
| CVE-2026-148085 | 8.8 | 2026-12-09 | Use after free in V8 in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code inside  |
| CVE-2026-148086 | 8.8 | 2026-12-09 | Use after free in UI in Google Chrome prior to 159.0.8154.58 allowed a remote attacker leveraging social engineering to  |
| CVE-2026-148089 | 8.8 | 2026-12-09 | Use after free in CSS in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-148091 | 8.8 | 2026-12-09 | Use after free in Proxy in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code insi |
| CVE-2026-148093 | 9.6 | 2026-12-09 | Out of bounds write in ANGLE in Google Chrome on on Windows prior to 159.0.8154.58 allowed a remote attacker to execute  |
| CVE-2026-148098 | 8.3 | 2026-12-09 | Privilege elevation in Chromoting in Google Chrome prior to 159.0.8154.58 allowed a remote attacker who had compromised  |
| CVE-2026-148100 | 8.3 | 2026-12-09 | Buffer overflow in CrashReporting in Google Chrome on on Windows prior to 159.0.8154.58 allowed a remote attacker who ha |
| CVE-2026-148103 | 8.3 | 2026-12-09 | Missing authorization in Core in Google Chrome on on Android prior to 159.0.8154.58 allowed a remote attacker who had co |
| CVE-2026-148105 | 8.8 | 2026-12-09 | Use after free in WebGL in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code insi |
| CVE-2026-148106 | 9.6 | 2026-12-09 | Buffer overflow in ANGLE in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentially execute arbitr |
| CVE-2026-148107 | 8.8 | 2026-12-09 | Use after free in DOM in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-148114 | 9.6 | 2026-12-09 | Use after free in Contextual Tasks in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrar |
| CVE-2026-148115 | 8.8 | 2026-12-09 | Buffer overflow in Turbolev in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code  |
| CVE-2026-148117 | 8.8 | 2026-12-09 | Use after free in Ruby in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-148121 | 9.6 | 2026-12-09 | Use after free in Permissions in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to potentially execute a |
| CVE-2026-148124 | 8.8 | 2026-12-09 | Use after free in WebRTC in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-148125 | 7.5 | 2026-12-09 | Race condition in V8 in Google Chrome prior to 159.0.8154.58 allowed a remote attacker to execute arbitrary code inside  |
| CVE-2026-148127 | 8.1 | 2026-12-09 | MediaChips before 2.2.0 contains an external control of file name or path vulnerability that allows authenticated users  |
| CVE-2026-148140 | 8.8 | 2026-12-09 | The HiPKI Local Sign Server of HiCOS PKI Smart Card developed by Chunghwa Telecom has an OS Command Injection vulnerabil |
| CVE-2026-93837 | 8.7 | 2026-12-09 | Sucuri Security is vulnerable to second-order Stored Cross-Site Scripting via its SiteCheck malware-scan results in all  |
| CVE-2026-95678 | 7.2 | 2026-12-09 | The Formidable Forms Pro plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'parent_vals' paramet |
| CVE-2026-120525 | 8.8 | 2026-12-09 | The Code Snippets plugin for WordPress is vulnerable to Cross-Site Request Forgery in all versions up to, and including, |
| CVE-2026-138518 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in ThemeHigh Extra Pr |
| CVE-2026-141089 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Inventory WP In |
| CVE-2026-144048 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Royal Ashe ashe |
| CVE-2026-147024 | 8.0 | 2026-12-09 | A flaw was found in the OpenShift Console. WebSocket upgrade requests bypass Origin validation because the CSRF safe-met |
| CVE-2026-147406 | 7.5 | 2026-12-09 | Netty's kqueue native transport does not detect a TCP connection reset (RST) that arrives after the remote peer has half |
| CVE-2026-147411 | 7.5 | 2026-12-09 | Netty's STOMP codec (netty-codec-stomp) is vulnerable to denial of service through excessive CPU consumption during repe |
| CVE-2026-147419 | 7.5 | 2026-12-09 | The fix for CVE-2025-67735 in `netty-codec-http` is incomplete. `HttpUtil.isEncodingSafeStartLineToken` rejects only CR, |
| CVE-2026-147420 | 7.5 | 2026-12-09 | When `HttpObjectAggregator` rejects a request that carries an `Expect` header, `HttpObjectDecoder` resets its state with |
| CVE-2026-147423 | 7.5 | 2026-12-09 | `HpackDecoder` in `netty-codec-http2` builds a stream error for failed HPACK header validation by passing the validation |
| CVE-2026-147425 | 7.5 | 2026-12-09 | Netty's MQTT codec trusts the attacker-declared Remaining Length of an inbound `SUBACK` or `UNSUBACK` packet. `MqttDecod |
| CVE-2026-147430 | 7.5 | 2026-12-09 | Netty's HTTP/3-to-HTTP/1 conversion in `netty-codec-http3` maps the HTTP/3 `:authority` pseudo-header directly to an HTT |
| CVE-2026-147431 | 7.5 | 2026-12-09 | Netty's HTTP/2 to HTTP/1 request conversion does not validate the `:authority` pseudo-header for userinfo. A request wit |
| CVE-2026-148486 | 9.8 | 2026-12-09 | The CI-T10 Auto-Tracking PTZ Conferencing Camera developed by AREC has an Initialization of a Resource with an Insecure  |
| CVE-2026-148488 | 8.8 | 2026-12-09 | In OpenStack Ironic before 39.0.0, an unprivileged local Linux user on a conductor host may be able to access quadlet de |
| CVE-2026-86329 | 9.8 | 2026-12-09 | A flaw was found in the account_api.create_account endpoint of NooBaa, the Multi-Cloud Object Gateway used in OpenShift  |
| CVE-2026-136017 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Everestthemes Ever |
| CVE-2026-140996 | 8.8 | 2026-12-09 | Cross-Site Request Forgery (CSRF) vulnerability in Yoast Yoast SEO wordpress-seo allows Cross Site Request Forgery.This  |
| CVE-2026-144076 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Katie Seaborn Zotp |
| CVE-2026-144079 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Mamunur Rashid Tes |
| CVE-2026-128822 | 8.8 | 2026-12-09 | Improper neutralization of special elements used in an OS command ('OS command injection') vulnerability in Talentsoft Y |
| CVE-2026-119066 | 7.2 | 2026-12-09 | The WP Travel Engine – Tour Booking Plugin – Tour Operator Software plugin for WordPress is vulnerable to Stored Cross-S |
| CVE-2026-126013 | 7.2 | 2026-12-09 | The IdeaPush plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'tab' parameter of the save_tab_m |
| CVE-2026-127114 | 7.2 | 2026-12-09 | The Awesome Support – WordPress HelpDesk & Support Plugin plugin for WordPress is vulnerable to Stored Cross-Site Script |
| CVE-2026-128063 | 7.5 | 2026-12-09 | The PayPing Gateway For Woocommerce plugin for WordPress is vulnerable to authorization bypass in all versions up to, an |
| CVE-2026-128112 | 8.1 | 2026-12-09 | The Awesome Support – WordPress HelpDesk & Support Plugin plugin for WordPress is vulnerable to authorization bypass in  |
| CVE-2026-129515 | 7.5 | 2026-12-09 | In NLnet Labs Unbound, up to and including version 1.26.2, a malicious actor who controls an authoritative server for a  |
| CVE-2026-130054 | 7.2 | 2026-12-09 | The ACF Frontend Admin by DynamiApps plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'acff[pos |
| CVE-2026-131592 | 7.2 | 2026-12-09 | The Age Verification for your checkout page. Verify your customer’s identity plugin for WordPress is vulnerable to Store |
| CVE-2026-131913 | 7.5 | 2026-12-09 | When NLnet Labs Unbound, 1.22.0 up to and including version 1.26.2, runs with a verbosity value of 3 or higher and the D |
| CVE-2026-136458 | 7.2 | 2026-12-09 | The PPOM – Product Addons & Custom Fields for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Script |
| CVE-2026-136523 | 7.2 | 2026-12-09 | The Extra Product Options For WooCommerce \| Custom Product Addons and Fields plugin for WordPress is vulnerable to Store |
| CVE-2026-136528 | 7.2 | 2026-12-09 | The PagBank / PagSeguro e Vindi para WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting via t |
| CVE-2026-136608 | 7.2 | 2026-12-09 | The Greenshift – animation and page builder blocks plugin for WordPress is vulnerable to Stored Cross-Site Scripting via |
| CVE-2026-136897 | 7.5 | 2026-12-09 | The MP3 Audio Player – Music Player, Podcast Player & Radio by Sonaar plugin for WordPress is vulnerable to authorizatio |
| CVE-2026-137044 | 7.2 | 2026-12-09 | The NP Quote Request for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'rfq_mess |
| CVE-2026-137136 | 7.2 | 2026-12-09 | The VenoBox Lightbox plugin for WordPress is vulnerable to Stored DOM-Based Cross-Site Scripting via the 'href (of an <a |
| CVE-2026-137275 | 8.1 | 2026-12-09 | The ACF Frontend Admin by DynamiApps plugin for WordPress is vulnerable to Privilege Escalation in all versions up to, a |
| CVE-2026-140023 | 7.2 | 2026-12-09 | The Easy Subscribe plugin for WordPress is vulnerable to Stored DOM-Based Cross-Site Scripting via the 'list' parameter  |
| CVE-2026-142684 | 8.1 | 2026-12-09 | The Sitekit plugin for WordPress is vulnerable to Privilege Escalation via Administrator Account Takeover in all version |
| CVE-2026-143941 | 7.5 | 2026-12-09 | A use-after-free in Node.js HTTP/2 file responses lets a remote, unauthenticated client crash a server that uses stream. |
| CVE-2026-143942 | 7.5 | 2026-12-09 | A client certificate validation flaw in Node.js TLS lets a client keep socket.authorized set to true after switching to  |
| CVE-2026-143943 | 7.4 | 2026-12-09 | An incomplete fix for CVE-2026-106072 in Node.js TLS hostname verification lets a certificate that only carries a DNS na |
| CVE-2026-143948 | 7.5 | 2026-12-09 | A denial of service in Node.js crypto lets a remote attacker block the event loop by supplying a PEM public key that car |
| CVE-2026-144401 | 7.2 | 2026-12-09 | The FireBox – WooCommerce Popup Builder, Exit Intent Popup, Email Optin & Cart Abandonment plugin for WordPress is vulne |
| CVE-2026-144942 | 9.1 | 2026-12-09 | The PDF for Ninja Forms + Drag and Drop Template Builder plugin for WordPress is vulnerable to PHP Object Injection in a |
| CVE-2026-145205 | 8.1 | 2026-12-09 | The PDF for Contact Form 7 + Drag and Drop Template Builder plugin for WordPress is vulnerable to PHP Object Injection i |
| CVE-2026-146629 | 9.8 | 2026-12-09 | The Nav Menu Manager plugin for WordPress is vulnerable to Privilege Escalation in all versions up to, and including, 3. |
| CVE-2026-77039 | 8.1 | 2026-12-09 | Because the web management interface sets session cookies without the Secure attribute, an unauthenticated remote attack |
| CVE-2026-97653 | 8.1 | 2026-12-09 | The Frontend Admin by DynamiApps plugin for WordPress is vulnerable to privilege escalation in all versions up to, and i |
| CVE-2026-104071 | 9.8 | 2026-12-09 | ACS (Agence Composants SPIP) plugin for SPIP before 4.3.7, and the 5.1.0 development release, contains a PHP file inclus |
| CVE-2026-135499 | 9.8 | 2026-12-09 | JSONPath Plus (jsonpath-plus) before 11.0.1 contains a sandbox escape vulnerability in the default safe evaluator that a |
| CVE-2026-136220 | 8.1 | 2026-12-09 | Pentaho Data Integration and Analytics versions before 10.2.0.10 and 11.0.0.3 Chart endpoint execute unfiltered, attacke |
| CVE-2026-136524 | 8.2 | 2026-12-09 | A flaw was found in GRUB2. Incomplete repair of the doubly linked command list when removing DYNCMD entries in read_comm |
| CVE-2026-136678 | 7.5 | 2026-12-09 | A flaw was found in grub2's XFS filesystem driver. When parsing a single-extent XFS directory, grub2 uses an untrusted o |
| CVE-2026-138132 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in VillaTheme Pofily  |
| CVE-2026-138448 | 8.8 | 2026-12-09 | Cross-Site Request Forgery (CSRF) vulnerability in VillaTheme Email Template Customizer for WooCommerce email-template-c |
| CVE-2026-138620 | 8.2 | 2026-12-09 | A flaw was found in grub2. Negative width or height values from an unsigned theme file can be stored in unsigned viewpor |
| CVE-2026-144058 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in POSIMYTH Innovatio |
| CVE-2026-144060 | 9.9 | 2026-12-09 | Unrestricted Upload of File with Dangerous Type vulnerability in Pdfcrowd Dev Team Save as PDF save-as-pdf-by-pdfcrowd a |
| CVE-2026-144061 | 9.8 | 2026-12-09 | Incorrect Privilege Assignment vulnerability in Paul Ryan Authorizer authorizer allows Privilege Escalation.This issue a |
| CVE-2026-144067 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Dimitri Grassi Sal |
| CVE-2026-144078 | 8.8 | 2026-12-09 | Cross-Site Request Forgery (CSRF) vulnerability in Forge12 Interactive GmbH Double Opt-In for Contact Form 7 – Secure, G |
| CVE-2026-144080 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Neah Plugins NP Qu |
| CVE-2026-144087 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Webful Creations R |
| CVE-2026-144088 | 8.8 | 2026-12-09 | Deserialization of Untrusted Data vulnerability in Rymera Web Co WC Vendors Marketplace wc-vendors allows Object Injecti |
| CVE-2026-144093 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Ahmad WP Job Porta |
| CVE-2026-144094 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Ahmad Majestic Sup |
| CVE-2026-144124 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in POSIMYTH Innovatio |
| CVE-2026-144126 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in POSIMYTH Innovatio |
| CVE-2026-144135 | 7.1 | 2026-12-09 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Cozmoslabs Profile |
| CVE-2026-147791 | 9.8 | 2026-12-09 | OpenL Studio before 7.0.0 contains an expression language injection vulnerability in TableEditorDispatcher that allows u |
| CVE-2026-147792 | 9.8 | 2026-12-09 | OpenL Studio from 5.26.0 before 7.0.0 contains a code injection vulnerability in the anonymous Excel comparison endpoint |
| CVE-2026-147793 | 8.8 | 2026-12-09 | rConfig Core 8.0.0 before 8.2.20 and Pro before 8.4.2 contain an OS command injection vulnerability in the scheduled tas |
| CVE-2026-147795 | 7.8 | 2026-12-09 | context-mode before 2.0.0 contains an inclusion of functionality from untrusted control sphere vulnerability in the PreT |
| CVE-2026-147797 | 8.2 | 2026-12-09 | context-mode before 2.0.0 contains a server-side request forgery vulnerability in the classifyIp guard used by the ctx_f |
| CVE-2026-147798 | 7.5 | 2026-12-09 | context-mode 1.0.0 before 2.0.0 contains an OS command injection vulnerability in the build tool redirect logic of the P |
| CVE-2026-148141 | 7.5 | 2026-12-09 | Pydantic AI Harness's PlaywrightBrowser and CDPBrowser apply an egress policy whose private-address block refuses reques |
| CVE-2026-148490 | 8.8 | 2026-12-09 | Jenkins Git client Plugin 6.7.1 and earlier does not validate the remote URL and the refspec when pushing to a remote re |
| CVE-2026-148718 | 7.5 | 2026-12-09 | plist (npm) versions 5.0.1 through 5.1.1 contain a denial-of-service vulnerability in the binary property list parser wh |
| CVE-2026-148830 | 8.8 | 2026-12-09 | many-notes before 0.19.0 contains an incomplete fix for a prior path traversal vulnerability, allowing authenticated att |
| CVE-2026-129557 | 8.8 | 2026-12-09 | Description
A vulnerability in NGINX Gateway Fabric may allow an authenticated attacker with administrative permissions  |
| CVE-2026-133570 | 8.8 | 2026-12-09 | Description
A vulnerability in NGINX Gateway Fabric may allow an authenticated attacker with permission to create HTTPRo |
| CVE-2026-136269 | 8.1 | 2026-12-09 | Description

A vulnerability in NGINX Gateway Fabric (NGF) may allow an authenticated attacker with permission to create |
| CVE-2026-144316 | 8.8 | 2026-12-09 | Description
NGINX Gateway Fabric applies tenant-supplied deployment patches using the control plane's permissions withou |
| CVE-2026-145717 | 9.8 | 2026-12-09 | When BIG-IP APM is provisioned and a Virtual Desktop Infrastructure (VDI) profile is configured, undisclosed requests ma |
| CVE-2026-147801 | 8.8 | 2026-12-09 | JumpServer from 3.0.0 before 5.1.0 contains a server-side template injection vulnerability in the Ansible automation inv |
| CVE-2026-147802 | 8.8 | 2026-12-09 | borg-ui before 2.3.4 contains an argument injection vulnerability in its SSH connection handling that allows authenticat |
| CVE-2026-147804 | 7.5 | 2026-12-09 | MindsDB cowork-server before 0.26.12.7.1 contains an origin validation error vulnerability in its local HTTP API that al |
| CVE-2026-147806 | 7.1 | 2026-12-09 | CyberPanel before 3.0.9 contains an absolute path traversal vulnerability in the restoreStatus handler in backup/backupM |
| CVE-2026-75127 | 7.2 | 2026-12-09 | mx-space mx-core before 15.2.0 contains a server-side request forgery vulnerability in the isPrivateIpv6() check of the  |
| CVE-2026-88965 | 7.4 | 2026-12-09 | Grafana's signup completion endpoint did not verify that the caller controlled the email address supplied in the request |
| CVE-2026-143951 | 8.8 | 2026-12-09 | A flaw was found in libdbus. When a system service uses libdbus as its D-Bus client library and makes a method call, a l |
| CVE-2026-63480 | 8.8 | 2026-12-09 | DevGuard provides vulnerability management for the full software supply chain. Prior to version 1.8.0, the in-toto link  |
| CVE-2026-79757 | 8.3 | 2026-12-09 | OpenAI4S is a pure-standard-library hybrid Code-as-Action scientific research agent. Prior to 0.1.0, the OpenAI4S daemon |
| CVE-2026-112196 | 7.5 | 2026-12-09 | The Stork REST API endpoint GET /sse?stream=message is exposed with no authentication required.
This issue affects Stork |
| CVE-2026-122184 | 7.8 | 2026-12-09 | Heap-based buffer overflow in Desktop Window Manager allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122991 | 8.6 | 2026-12-09 | In OpenStack Ironic before 39.0.1, an unauthenticated client can send a request to GET /v1/lookup which returns the agen |
| CVE-2026-123423 | 8.1 | 2026-12-09 | OpenEMR before 8.6.0 contains an authentication bypass vulnerability that allows attackers with a user's password to ski |
| CVE-2026-123428 | 7.6 | 2026-12-09 | OpenEMR 8.2.0 before 8.6.0 contains a stored cross-site scripting vulnerability in portal/messaging/js/messages.js that  |
| CVE-2026-130175 | 8.5 | 2026-12-09 | Snipe-IT is an IT asset/license management system. From 8.7.0 until 8.8.0, strict FMCS deployments with null_company_is_ |
| CVE-2026-145480 | 7.3 | 2026-12-09 | Authorizer is an open-source, self-hostable authentication and authorization server. Prior to 2.0.1, the Cassandra stora |
| CVE-2026-146431 | 8.7 | 2026-12-09 | Dropbear SSH before 2026.95 allows rapid extraction of private keys over a network, in part because ECDSA signing in lib |
| CVE-2026-146624 | 7.8 | 2026-12-09 | Improper link resolution before file access in the ssh_keygen PAM module in AWS Research and Engineering Studio (RES) be |
| CVE-2026-147373 | 7.5 | 2026-12-09 | Uniform::HTMX versions before 0.18 for Perl allow CPU exhaustion via quadratic whitespace trimming of htmx request heade |
| CVE-2026-147495 | 7.5 | 2026-12-09 | Wazuh API from 4.9.0 before 4.14.10 contains a denial of service vulnerability in WazuhAccessLoggerMiddleware that allow |
| CVE-2026-147499 | 8.1 | 2026-12-09 | Wazuh Manager from 4.14.6 before 4.14.10 contains a path traversal vulnerability in delete_diff() that allows authentica |
| CVE-2026-147500 | 7.5 | 2026-12-09 | Wazuh Manager from 4.2.0 before 4.14.10 contains a path traversal vulnerability in wazuh-analysisd doDiff() that allows  |
| CVE-2026-147787 | 7.5 | 2026-12-09 | HTTP::Message::Signature versions from 0.1.1 before 0.2.0 for Perl decompress a downloaded signatures directory without  |
| CVE-2026-147811 | 8.3 | 2026-12-09 | CERN File Transfer Service (FTS3) REST API (fts-rest-flask) before 3.14.5 contains an argument injection vulnerability t |
| CVE-2026-148636 | 7.5 | 2026-12-09 | CPAN::Meta::YAML versions before 0.021 for Perl take quadratic time to load a value containing a long run of whitespace. |
| CVE-2026-148854 | 8.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in the patient portal OnsiteDocument API that lets s |
| CVE-2026-148860 | 8.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in messages/save.php that allows authenticated staff |
| CVE-2026-148866 | 7.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in fax_dispatch.php that allows authenticated users  |
| CVE-2026-148869 | 8.8 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in usergroup_admin.php that lets restricted administ |
| CVE-2026-148873 | 8.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a stored cross-site scripting vulnerability in labdata.php, which renders procedure result |
| CVE-2026-148881 | 8.1 | 2026-12-09 | OpenEMR before 8.6.0 contains an insecure direct object reference in portal/lib/doc_lib.php whose audit_delete branch de |
| CVE-2026-148888 | 7.6 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in library/ESign/Form/Controller.php that allows aut |
| CVE-2026-148889 | 8.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in custom/chart_tracker.php that allows authenticate |
| CVE-2026-148897 | 8.3 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in the module ACL AclController ajaxAction that allo |
| CVE-2026-148898 | 8.1 | 2026-12-09 | OpenEMR before 8.6.0 contains an insecure direct object reference vulnerability in PatientRestController that allows aut |
| CVE-2026-148901 | 8.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in the Standard REST Document API that allows authen |
| CVE-2026-148905 | 7.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in the Prior Authorization Manager public/index.php  |
| CVE-2026-148907 | 7.1 | 2026-12-09 | OpenEMR before 8.6.0 contains IDOR and missing authorization flaws in the Comlink Telehealth module, whose Teleconferenc |
| CVE-2026-148908 | 7.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in portal/lib/doc_lib.php that allows any authentica |
| CVE-2026-148909 | 7.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in library/ajax/upload.php that allows authenticated |
| CVE-2026-148910 | 8.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in multiple Zend modules that allows any authenticat |
| CVE-2026-148912 | 8.8 | 2026-12-09 | OpenEMR before 8.6.0 contains an authorization bypass vulnerability in the patient portal GenericRouter that lets any au |
| CVE-2026-148921 | 7.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in fee_sheet/new.php that allows authenticated users |
| CVE-2026-148922 | 7.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a server-side request forgery vulnerability in the FaxSMS RingCentral fetchTextMessage act |
| CVE-2026-148923 | 8.8 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in eight endpoints, including find_patient_popup.php |
| CVE-2026-148924 | 8.8 | 2026-12-09 | OpenEMR before 8.6.0 contains an authorization bypass vulnerability in user_settings.php that allows authenticated backe |
| CVE-2026-148925 | 8.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in PortalPatientAccessGuard and portal document cont |
| CVE-2026-148926 | 7.2 | 2026-12-09 | OpenEMR before 8.6.0 contains a privilege escalation vulnerability that allows non-superuser ACL administrators to gain  |
| CVE-2026-148929 | 8.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in sl_eob_patient_note.php that allows authenticated |
| CVE-2026-148933 | 8.1 | 2026-12-09 | OpenEMR before 8.6.0 contains a missing authorization vulnerability in create_portallogin.php that allows users with por |
| CVE-2026-148942 | 7.5 | 2026-12-09 | pdfminer.six through 20260107 contains an infinite loop vulnerability in resolve1() and resolve_all() in pdfminer/pdftyp |
| CVE-2026-148946 | 7.5 | 2026-12-09 | valkey-search 1.1.0 through 1.3.0 contains an algorithmic complexity vulnerability in Scanner::PopDouble() that copies r |
| CVE-2026-148947 | 8.1 | 2026-12-09 | C-COM Satellite Systems iNetVu 7715 Firmware before 9.11.1.1 contains an authentication bypass vulnerability that allows |
| CVE-2026-148948 | 9.1 | 2026-12-09 | C-COM Satellite Systems iNetVu 7715 Firmware before 9.11.1.1 contains a missing authentication vulnerability that allows |
| CVE-2026-148949 | 8.1 | 2026-12-09 | C-COM Satellite Systems iNetVu 7715 Firmware before 9.11.1.1 contains a cross-site request forgery vulnerability because |
| CVE-2026-149027 | 8.8 | 2026-12-09 | Cursor through 3.9.8 contains a user interface misrepresentation vulnerability in the mcp/install deeplink handler that  |
| CVE-2026-149029 | 8.6 | 2026-12-09 | Goat Simulator through build 1629888 on Windows contains an exposed dangerous method vulnerability that allows Steam Wor |
| CVE-2026-149030 | 8.1 | 2026-12-09 | D-Link DSL-224 firmware 2.5.0 through 3.0.10 contains a stack-based buffer overflow in the /sbin/tr069 Connection Reques |
| CVE-2026-149064 | 8.8 | 2026-12-09 | Trudesk through 1.2.11 contains a privilege escalation vulnerability that allows authenticated users with the accounts:u |
| CVE-2026-149068 | 8.2 | 2026-12-09 | Algernon before 1.19.0 contains a permission bypass vulnerability in domain mode that allows unauthenticated attackers t |
| CVE-2026-149069 | 7.1 | 2026-12-09 | Openship through 3.0 contains a missing authorization vulnerability in the Keystone User list that allows any signed-in  |
| CVE-2026-149073 | 8.1 | 2026-12-09 | Shairport Sync before 5.8 with AirPlay 2 support contains a use-after-free vulnerability in handle_setup_2() in rtsp.c t |
| CVE-2026-149074 | 7.5 | 2026-12-09 | Shairport Sync before 5.8 built with AirPlay 2 support contains an uninitialized pointer free in handle_get_info() in rt |
| CVE-2026-149077 | 7.5 | 2026-12-09 | NASA JPL ION-DTN before 4.2.1-a.1 contains a heap-based buffer overflow in the bputa CFDP receive adapter that copies bu |
| CVE-2026-149078 | 7.8 | 2026-12-09 | Atomica before 1.32.6 contains a code injection vulnerability in parse_function() in atomica/function_parser.py that all |
| CVE-2026-149082 | 7.1 | 2026-12-09 | RIOT 2026.10 contains a heap out-of-bounds write vulnerability in gnrc_sixlowpan_iphc_recv() that allows unauthenticated |
| CVE-2026-149087 | 7.5 | 2026-12-09 | Trafilatura 0.8.2 before 2.4.0 contains an inefficient regular expression vulnerability in SitemapObject.extract_sitemap |
| CVE-2026-149091 | 8.8 | 2026-12-09 | Witsy through 3.5.2 contains a remote code execution vulnerability that allows attackers controlling model output to rea |
| CVE-2026-149092 | 8.1 | 2026-12-09 | DRYTRIX TimeTracker before 5.23.0 contains a password reset poisoning vulnerability that allows unauthenticated attacker |
| CVE-2026-149095 | 7.5 | 2026-12-09 | YiShaAdmin through 3.1 contains an unauthenticated path traversal vulnerability in FileController.DeleteFile that allows |
| CVE-2026-149098 | 8.1 | 2026-12-09 | ButterBase through 0.2.0 contains a missing authorization vulnerability in the control-api integration routes that allow |
| CVE-2026-149105 | 7.5 | 2026-12-09 | Lakasir before 1.2.0 contains a missing authentication vulnerability that allows unauthenticated attackers to download s |
| CVE-2026-149106 | 7.5 | 2026-12-09 | SGLang through 1.0.0 contains a denial of service vulnerability that allows unauthenticated attackers to crash the serve |
| CVE-2026-19496 | 8.8 | 2026-12-09 | A flaw was found in sources-api-go. An authenticated remote user can exploit a SQL injection vulnerability by injecting  |
| CVE-2026-33927 | 8.8 | 2026-12-09 | A SQL injection vulnerability was discovered in the query filtering functionality due to improper validation of filter p |
| CVE-2026-33928 | 8.8 | 2026-12-09 | A SQL injection vulnerability was discovered in the alert filtering functionality due to insufficient validation of the  |
| CVE-2026-40932 | 8.2 | 2026-12-09 | EVerest is an EV charging software stack. Prior to 2026.02.1, the OCPP 2.0.1 module accepts a SetChargingProfile request |
| CVE-2026-62980 | 7.5 | 2026-12-09 | Bracex is a Bash style brace expander for Python. Prior to 2.7, the literal-character parser in bracex/__init__.py build |
| CVE-2026-62981 | 7.5 | 2026-12-09 | Bracex is a Bash style brace expander for Python. Prior to 2.7, empty comma slots in brace groups processed by bracex.ex |
| CVE-2026-63013 | 8.8 | 2026-12-09 | SkillTree is a micro-learning gamification platform. Prior to 4.5.1, an authenticated user can gain object-level adminis |
| CVE-2026-63185 | 7.5 | 2026-12-09 | Bracex is a Bash style brace expander for Python. Prior to 3.0, the invalid-brace parser in bracex/__init__.py rewinds a |
| CVE-2026-63507 | 7.1 | 2026-12-09 | EVerest is an EV charging software stack. Prior to 2026.02.1, the ISO 15118-20 EV-side deserialization in libiso15118 ac |
| CVE-2026-63659 | 7.4 | 2026-12-09 | lib60870 is a C library implementing IEC 60870-5-based protocols. Prior to 2.4.1, the mbedtls 2.x TLS backend in src/hal |
| CVE-2026-65955 | 7.3 | 2026-12-09 | Elida is a session-aware reverse proxy for AI agents. Prior to 0.14.2, cmd/elida/main.go constructs the policy engine wi |
| CVE-2026-74246 | 7.7 | 2026-12-09 | A flaw was found in Red Hat Quay's custom build trigger handler. This vulnerability allows a user with organization repo |
| CVE-2026-74831 | 8.8 | 2026-12-09 | A bypass of the restriction on system commands was discovered in the internal console interface, which validated the con |
| CVE-2026-76594 | 8.1 | 2026-12-09 | A flaw was found in advisor-backend. A network-adjacent unauthenticated attacker could exploit a vulnerability in the `/ |
| CVE-2026-77509 | 9.6 | 2026-12-09 | Taskosaur is an open source project management platform with conversational AI for task execution in-app. In 0.1.0 and e |
| CVE-2026-77511 | 7.6 | 2026-12-09 | Taskosaur is an open source project management platform with conversational AI for task execution in-app. Prior to 0.1.1 |
| CVE-2026-77512 | 7.1 | 2026-12-09 | Taskosaur is an open source project management platform with conversational AI for task execution in-app. Prior to 0.1.1 |
| CVE-2026-81191 | 7.5 | 2026-12-09 | Micronaut gRPC provides integration between Micronaut and gRPC. From 4.11.0 to before 4.13.0 and 5.0.1, the JSON-to-gRPC |
| CVE-2026-81510 | 8.0 | 2026-12-09 | Tiny Tiny RSS is a free, flexible, open-source, web-based news feed reader and aggregator. Prior to 20260715-174933, an  |
| CVE-2026-81857 | 7.5 | 2026-12-09 | A denial of service vulnerability was discovered in the S7 protocol parsing functionality due to insufficient validation |
| CVE-2026-82366 | 7.8 | 2026-12-09 | An incorrect permission assignment vulnerability was discovered in the Linux container deployment of Guardian/CMC, where |
| CVE-2026-82400 | 8.1 | 2026-12-09 | OpenA2A AIM provides cryptographic identity, capability authorization, and audit trails for AI agents. From 1.0.0 to bef |
| CVE-2026-82687 | 7.5 | 2026-12-09 | A denial of service vulnerability was discovered in the MMS protocol parsing functionality due to insufficient validatio |
| CVE-2026-82711 | 7.5 | 2026-12-09 | A denial of service vulnerability was discovered in the DeltaV protocol parsing functionality due to insufficient valida |
| CVE-2026-83804 | 9.8 | 2026-12-09 | MagnusBilling is an open-source VoIP billing, routing, and management platform. In MagnusBilling 7 through 7.3.0 and lat |
| CVE-2026-83824 | 9.9 | 2026-12-09 | IXP Manager is a full-stack web application for managing Internet Exchange Points. From 4.7.1 until 7.3.1, authenticated |
| CVE-2026-84401 | 8.1 | 2026-12-09 | An injection vulnerability was discovered in the Smart Polling target collection functionality due to insufficient valid |
| CVE-2026-84407 | 7.8 | 2026-12-09 | An argument injection vulnerability was discovered in a network interface configuration script due to unquoted processin |
| CVE-2026-84454 | 9.9 | 2026-12-09 | PicPeak is an open-source, self-hosted photo and video gallery platform for photographers and events. Prior to 3.45.1 an |
| CVE-2026-84468 | 8.8 | 2026-12-09 | PicPeak is an open-source, self-hosted photo and video gallery platform for photographers and events. Prior to 3.45.2 an |
| CVE-2026-85480 | 7.5 | 2026-12-09 | A denial of service vulnerability was discovered in the Modbus protocol parsing functionality due to insufficient valida |
| CVE-2026-86525 | 7.4 | 2026-12-09 | An argument injection vulnerability was discovered in the traffic sandbox archive extraction functionality due to insuff |
| CVE-2026-86528 | 7.2 | 2026-12-09 | An OS command injection vulnerability was discovered in the legacy WMI Smart Polling functionality due to insufficient v |
| CVE-2026-87049 | 8.7 | 2026-12-09 | A flaw was found in operator-foundry. Untrusted external actors can exploit over-permissive GitHub access tokens and Goo |
| CVE-2026-92148 | 8.8 | 2026-12-09 | SkillTree is a micro-learning gamification platform. Prior to 4.6.1, an authenticated user in a deployment using Form au |
| CVE-2026-92218 | 8.2 | 2026-12-09 | A flaw was found in the `release-service-utils` component. This vulnerability, known as Server-Side Template Injection,  |
| CVE-2026-122250 | 7.2 | 2026-12-09 | PicPeak is an open-source, self-hosted photo and video gallery platform for photographers and events. Prior to 3.46.13,  |
| CVE-2026-149019 | 8.1 | 2026-12-09 | Two releases of psqlODBC introduced or made reachable again five defects while fixing earlier ones. 18.00.0007 introduce |
| CVE-2026-149020 | 7.1 | 2026-12-09 | For updatable cursors and the catalog functions, the driver reads table and schema names out of SQL text and builds its  |
| CVE-2026-62358 | 7.5 | 2026-12-09 | secon-tool is a library and command-line tool for secure data exchange in the German health care and social affairs sect |
| CVE-2026-71484 | 7.3 | 2026-12-09 | ContractCase is a contract testing framework. From 0.16.0 until 0.30.0 in the case-connector package, and from 0.19.0 un |
| CVE-2026-77402 | 9.8 | 2026-12-09 | Spiral Framework is a PHP framework. Prior to 3.13.1 and 3.17.1, the HTTP session component accepts an attacker-controll |
| CVE-2026-96630 | 7.2 | 2026-12-09 | AdminNeo is a full-featured database management tool written in PHP. Prior to 5.5.1, the SQLite command filter in admin/ |
| CVE-2026-96631 | 8.2 | 2026-12-09 | AdminNeo is a full-featured database management tool written in PHP. From 4.6.0 until 5.5.1, AdminNeo prepends the clien |
| CVE-2026-96633 | 8.1 | 2026-12-09 | AdminNeo is a full-featured database management tool written in PHP. Prior to 5.5.1, an authenticated SQLite-mode user w |
| CVE-2026-109113 | 8.5 | 2026-12-09 | GitLab has remediated an issue in GitLab CE/EE affecting all versions from 18.1 before 19.4.12, 19.5 before 19.5.10, and |
| CVE-2026-133992 | 8.1 | 2026-12-09 | LM Studio Weak Credentials Authentication Bypass Vulnerability. This vulnerability allows remote attackers to bypass aut |
| CVE-2026-133994 | 9.1 | 2026-12-09 | LM Studio Plugin Sandbox Directory Traversal Arbitrary File Creation Vulnerability. This vulnerability allows remote att |
| CVE-2026-133995 | 9.8 | 2026-12-09 | LM Studio MCP Tool Schema Code Injection Remote Code Execution Vulnerability. This vulnerability allows remote attackers |
| CVE-2026-142383 | 9.8 | 2026-12-09 | An improper limitation of a pathname to a restricted directory ('path traversal') vulnerability in Fortinet FortiWeb 8.0 |
| CVE-2026-142385 | 7.5 | 2026-12-09 | An Excessive Platform Resource Consumption within a Loop vulnerability [CWE-1050] vulnerability in Fortinet FortiMail 8. |
| CVE-2026-142386 | 8.3 | 2026-12-09 | A improper access control vulnerability in Fortinet FortiSIEM 7.5.0 may allow an authenticated user to disclose informat |
| CVE-2026-142388 | 8.8 | 2026-12-09 | An Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') vulnerability [CWE-78] vul |
| CVE-2026-147577 | 9.8 | 2026-12-09 | An improper authentication vulnerability in Fortinet FortiAnalyzer 8.0.1 through 8.0.2, FortiAnalyzer 7.6.8, FortiAnalyz |
| CVE-2026-149018 | 8.1 | 2026-12-09 | In several places the driver writes values from the application or its users into SQL text or a connection string wrongl |
| CVE-2026-149132 | 9.8 | 2026-12-09 | OmniRoute before v3.8.52 contains an OS command injection vulnerability in the ACP registry's tokenizeVersionCommand fun |
| CVE-2026-149133 | 7.5 | 2026-12-09 | A missing release of memory after effective lifetime vulnerability in Fortinet FortiOS 8.0.0 through 8.0.3 may allow an  |
| CVE-2026-149134 | 7.5 | 2026-12-09 | A concurrent execution using shared resource with improper synchronization ('race condition') vulnerability in Fortinet  |
| CVE-2026-149135 | 8.2 | 2026-12-09 | A incorrect comparison vulnerability in Fortinet FortiAnalyzer 8.0.0 through 8.0.3, FortiAnalyzer 7.6.4 through 7.6.9, F |
| CVE-2026-149136 | 9.1 | 2026-12-09 | An improper authentication vulnerability in Fortinet FortiAnalyzer 8.0.0, FortiAnalyzer 7.6.0 through 7.6.7, FortiAnalyz |
| CVE-2026-149137 | 9.8 | 2026-12-09 | An improper limitation of a pathname to a restricted directory ('path traversal') vulnerability in Fortinet FortiAnalyze |
| CVE-2026-149138 | 9.1 | 2026-12-09 | A weak password recovery mechanism for forgotten password vulnerability in Fortinet FortiAuthenticator 8.0.0 through 8.0 |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-23871 | Meta Platforms / WhatsApp | 2026-12-09 | 2026-12-23 | Unknown |
| CVE-2026-52910 | Linux / Kernel | 2026-12-09 | 2026-12-12 | Unknown |
| CVE-2026-142748 | Microsoft / .NET Framework | 2026-12-09 | 2026-12-12 | Unknown |
| CVE-2026-145717 | F5 / BIG-IP APM | 2026-12-09 | 2026-12-12 | Unknown |
| CVE-2026-144435 | F5 / AI Guardrails and Red Team | 2026-12-09 | 2026-12-23 | Unknown |
| CVE-2026-131530 | Cisco / Secure Email Gateway | 2026-12-09 | 2026-12-12 | Unknown |
| CVE-2026-145693 | Microsoft / Exchange Server | 2026-12-07 | 2026-12-10 | Unknown |
| CVE-2026-139934 | Microsoft / Azure API Management (APIM) | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-80325 | Ping Identity / PingIDM | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-80326 | Ping Identity / PingIDM | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-87887 | Acronis / Acronis Backup | 2026-12-03 | 2026-12-17 | Unknown |

---

*Total entries in CISA KEV catalog: 1821*