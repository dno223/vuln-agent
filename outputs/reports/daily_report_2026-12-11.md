# Vulnerability Intelligence Report

**Date:** 2026-12-11  
**Generated:** 2026-12-11T01:07:31Z  

---

## Executive Summary

Our environment faces critical exposure across 324 high-severity vulnerabilities, including a CVSS 10.0 remote code execution flaw in D-Link DIR-2150 routers. Fourteen new entries were added to the CISA Known Exploited Vulnerabilities catalog this week, with one actively monitored CVE—CVE-2026-105519 in Microsoft Windows—requiring remediation by December 13, 2026. Additional high-priority risks include server-side template injection, deserialization attacks, and authorization bypass vulnerabilities across web platforms and network infrastructure. Immediate action is required to prevent exploitation of actively targeted assets.

---

## Risk Narrative

Threat actors are actively exploiting vulnerabilities across enterprise infrastructure, with 14 new CISA KEV additions in seven days spanning Microsoft Windows, Palo Alto, Fortinet, and JetBrains platforms—indicating broad, opportunistic campaigns. The CVSS 10.0 D-Link flaw and multiple authorization bypass vulnerabilities expose critical network and application layers to full compromise. Deserialization and template injection flaws enable remote code execution without deep access requirements. The confirmed KEV match for CVE-2026-105519 signals active in-the-wild exploitation, elevating organizational risk to critical levels and demanding immediate prioritized response before the December 13 compliance deadline.

---

## Prioritized Action Items

1. Patch CVE-2026-105519 (Microsoft Windows path equivalence vulnerability) immediately to meet the CISA KEV mandatory remediation deadline of December 13, 2026.
2. Apply firmware updates to all D-Link DIR-2150 devices to remediate the CVSS 10.0 remote code execution vulnerability CVE-2026-148955.
3. Prioritize patching of Fortinet FortiAnalyzer, FortiManager, JetBrains TeamCity, and Palo Alto PAN-OS systems listed in the CISA KEV catalog this week.
4. Remediate server-side template injection (LaraPaper) and deserialization (numcodecs) vulnerabilities to eliminate high-probability remote code execution paths.
5. Conduct an audit of authorization controls across nopCommerce, Vendure, Corteza, and KiwiFS deployments to close privilege escalation and access bypass gaps.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-148954 | 9.1 | 2026-12-10 | A vulnerability was identified in D-Link DIR-816 1.01CNB04. The impacted element is the function check of the file /cgi- |
| CVE-2026-148955 | 10.0 | 2026-12-10 | A security flaw has been discovered in D-Link DIR-2150 1.06B01. This affects the function wfaStaCliCommand of the file / |
| CVE-2026-147812 | 7.5 | 2026-12-10 | OpenJPEG through 2.5.4 contains an infinite loop vulnerability in the OpenJPIP server's receive_stream() function in src |
| CVE-2026-149201 | 7.2 | 2026-12-10 | nopCommerce before 5.00.2 contains an incorrect authorization vulnerability in the CustomerController Edit and RemoveBin |
| CVE-2026-149203 | 8.8 | 2026-12-10 | Vendure 3.6.0 before 3.7.4 contains a missing authorization vulnerability in the rotateApiKey Admin API mutation that al |
| CVE-2026-149204 | 8.8 | 2026-12-10 | LaraPaper before 0.46.0 contains a server-side template injection vulnerability that allows authenticated users to execu |
| CVE-2026-149205 | 8.8 | 2026-12-10 | numcodecs 0.1.0 before 0.15.2, 0.16.0 before 0.16.6, and 0.17.0 before 0.17.1 contains a deserialization of untrusted da |
| CVE-2026-149207 | 8.1 | 2026-12-10 | @platformatic/mcp 1.1.0 before 2.5.3 contains an open redirect vulnerability in its OAuth routes that allows unauthentic |
| CVE-2026-149209 | 7.5 | 2026-12-10 | KiwiFS 0.3.0 before 0.19.65 and 0.20.0 contains a missing authentication vulnerability because Server.setupRoutes applie |
| CVE-2026-149210 | 7.1 | 2026-12-10 | Corteza before 2026.9.0 contains a missing authorization vulnerability in the Compose attachment Read and Delete handler |
| CVE-2026-149211 | 7.5 | 2026-12-10 | chatery_whatsapp before 2.1.0 contains a missing authentication vulnerability in its Socket.IO server and WebSocket stat |
| CVE-2026-149212 | 8.1 | 2026-12-10 | Taskview Community before 1.57.0 contains a permissive CORS vulnerability in api/src/middlewares/cors.ts that accepts th |
| CVE-2026-149213 | 8.1 | 2026-12-10 | Webmin before 2.680 and Usermin before 2.580 contain a CRLF injection vulnerability in validate_external_user in miniser |
| CVE-2026-149215 | 7.5 | 2026-12-10 | ReportLab before 5.1.3 contains an excessive memory allocation vulnerability in the rl_safe_eval sandbox that leaves shi |
| CVE-2026-149219 | 7.5 | 2026-12-10 | D-Link DIR-820L rev B1 firmware 2.02B04 through 2.03B01 contains a NULL pointer dereference vulnerability in the jjhttpd |
| CVE-2026-125316 | 7.5 | 2026-12-10 | The Abandoned Cart Lite for WooCommerce plugin for WordPress is vulnerable to Authentication Bypass via Cart Recovery Li |
| CVE-2026-137052 | 7.2 | 2026-12-10 | The Xagio SEO & AEO – AI SEO for Google Rankings & AI Visibility plugin for WordPress is vulnerable to Stored Cross-Site |
| CVE-2026-137276 | 8.1 | 2026-12-10 | The WPCOM Member plugin for WordPress is vulnerable to Privilege Escalation via Administrator Account Takeover in all ve |
| CVE-2026-142540 | 9.1 | 2026-12-10 | The WP Database Backup – Unlimited Database & Files Backup by Backup for WP plugin for WordPress is vulnerable to Arbitr |
| CVE-2026-131840 | 9.1 | 2026-12-10 | The ProfilePress – Paid Membership, Online Courses (LMS), Ecommerce, User Registration & Login Form, User Profile & Rest |
| CVE-2026-132204 | 7.2 | 2026-12-10 | The Nexi XPay plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'messaggio' parameter in all ver |
| CVE-2026-135623 | 7.5 | 2026-12-10 | The GamiPress – Gamification plugin to reward points, badges & ranks in WordPress, now with AI plugin for WordPress is v |
| CVE-2026-135624 | 7.5 | 2026-12-10 | The GamiPress – Gamification plugin to reward points, badges & ranks in WordPress, now with AI plugin for WordPress is v |
| CVE-2026-136484 | 7.2 | 2026-12-10 | The wpDataTables – WordPress Data Table, Dynamic Tables & Table Charts Plugin plugin for WordPress is vulnerable to Stor |
| CVE-2026-136938 | 7.2 | 2026-12-10 | The My Tickets – Accessible Event Ticketing plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'm |
| CVE-2026-140088 | 7.2 | 2026-12-10 | The WP Job Portal – AI-Powered Recruitment System for Company or Job Board website plugin for WordPress is vulnerable to |
| CVE-2026-142137 | 7.2 | 2026-12-10 | The Thumbnail Slider With Lightbox plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment' p |
| CVE-2026-147712 | 7.2 | 2026-12-10 | The PB Integrações (antigo PagBank Integrações) para WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site |
| CVE-2026-147714 | 7.2 | 2026-12-10 | The My Tickets – Accessible Event Ticketing plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'm |
| CVE-2026-147721 | 7.2 | 2026-12-10 | The WPC Product Bundles for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'woosb |
| CVE-2026-147722 | 7.2 | 2026-12-10 | The WPGlobus plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'language' parameter in all versi |
| CVE-2026-147758 | 8.1 | 2026-12-10 | The FakerPress plugin for WordPress is vulnerable to Media File Deletion in all versions up to, and including, 0.11.0 vi |
| CVE-2026-105000 | 8.1 | 2026-12-10 | The Mine CloudVod plugin for WordPress is vulnerable to Authentication Bypass in all versions up to, and including, 2.6. |
| CVE-2026-136747 | 7.2 | 2026-12-10 | The LifterLMS  WordPress plugin before 10.0.8 does not check that the user creating or editing an API key is allowed to  |
| CVE-2026-137720 | 8.1 | 2026-12-10 | The WCPOS  WordPress plugin before 1.11.1 does not restrict the host of the redirect destination used by its POS login p |
| CVE-2026-137778 | 7.5 | 2026-12-10 | The WCPOS  WordPress plugin before 2.0.6 does not prevent unauthenticated users from consuming the single-use verificati |
| CVE-2026-141102 | 7.2 | 2026-12-10 | The Business Directory Plugin  WordPress plugin before 6.4.29 does not restrict the upload of directory  packages to use |
| CVE-2026-141103 | 7.5 | 2026-12-10 | The Paid Membership Subscriptions  WordPress plugin before 3.1.6 does not check that the user role submitted when a subs |
| CVE-2026-141109 | 7.2 | 2026-12-10 | The TwinCart Create Generic File Feed for Various Marketplaces WordPress plugin before 1.0.1 does not restrict a product |
| CVE-2026-100165 | 7.5 | 2026-12-10 | The WPCargo Track & Trace plugin for WordPress is vulnerable to Insecure Direct Object Reference in all versions up to,  |
| CVE-2026-104336 | 7.2 | 2026-12-10 | The Leaky Paywall plugin for WordPress is vulnerable to Stored Cross-Site Scripting in all versions up to, and including |
| CVE-2026-107628 | 7.2 | 2026-12-10 | The Social Feed Gallery plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'caption (Instagram Gr |
| CVE-2026-110727 | 7.5 | 2026-12-10 | The JAY Login & Register plugin for WordPress is vulnerable to Privilege Escalation in all versions up to, and including |
| CVE-2026-115809 | 7.2 | 2026-12-10 | The LuckyWP Table of Contents plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment' parame |
| CVE-2026-116625 | 9.8 | 2026-12-10 | The LocateAndFilter plugin for WordPress is vulnerable to Remote Code Execution in all versions up to, and including, 1. |
| CVE-2026-121718 | 7.5 | 2026-12-10 | The Shibboleth plugin for WordPress is vulnerable to Authentication Bypass by Alternate Channel in all versions up to, a |
| CVE-2026-121719 | 8.1 | 2026-12-10 | The Shibboleth plugin for WordPress is vulnerable to Authentication Bypass via HTTP Header Spoofing in versions up to, a |
| CVE-2026-123826 | 7.2 | 2026-12-10 | The fancyBox 3 for WordPress plugin for WordPress is vulnerable to Stored DOM-Based Cross-Site Scripting via the 'img[al |
| CVE-2026-125057 | 7.5 | 2026-12-10 | The Material Dashboard plugin for WordPress is vulnerable to Directory Traversal in all versions up to, and including, 1 |
| CVE-2026-125310 | 8.1 | 2026-12-10 | The CFDB Form Notifier plugin for WordPress is vulnerable to arbitrary file deletion due to insufficient file path valid |
| CVE-2026-130009 | 7.5 | 2026-12-10 | The QRcdr – Frontend Generator for Custom and Dynamic QR Codes plugin for WordPress is vulnerable to Directory Traversal |
| CVE-2026-130636 | 9.8 | 2026-12-10 | The Infocob CRM Forms plugin for WordPress is vulnerable to Arbitrary File Upload in all versions up to, and including,  |
| CVE-2026-136585 | 7.2 | 2026-12-10 | The Page Title Splitter plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'author' parameter in  |
| CVE-2026-136609 | 7.2 | 2026-12-10 | The Culqi plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'data.client.name (also data.client. |
| CVE-2026-137278 | 8.8 | 2026-12-10 | The Ultimate Classified Listings – Classifieds, Directory & Marketplace plugin for WordPress is vulnerable to Privilege  |
| CVE-2026-146568 | 7.5 | 2026-12-10 | A flaw was found in Envoy when built with OpenSSL. The network external authorization filter can be configured to send a |
| CVE-2026-149254 | 7.6 | 2026-12-10 | DSpace before 8.5, 9.4, and 10.1 allows a submitter to trigger directory traversal (for write operations) via traversal  |
| CVE-2026-87934 | 7.2 | 2026-12-10 | The WP Ghost (Hide My WP Ghost) – Security & Firewall plugin for WordPress is vulnerable to Server-Side Request Forgery  |
| CVE-2026-119100 | 7.2 | 2026-12-10 | The Custom WooCommerce Checkout Fields Editor plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the  |
| CVE-2026-128114 | 7.2 | 2026-12-10 | The Media Cloud for Bunny CDN, Amazon S3, Cloudflare R2, Google Cloud Storage, DigitalOcean and more plugin for WordPres |
| CVE-2026-131691 | 7.2 | 2026-12-10 | The Email Encoder – Protect Email Addresses and Phone Numbers plugin for WordPress is vulnerable to Stored Cross-Site Sc |
| CVE-2026-149061 | 7.5 | 2026-12-10 | The BuddyPress plugin for WordPress is vulnerable to PHP Object Injection in all versions up to, and including, 14.5.2 v |
| CVE-2026-129842 | 9.8 | 2026-12-10 | Improper neutralization of special elements used in an SQL command ('SQL injection') vulnerability in Signum Teknoloji T |
| CVE-2026-141195 | 7.5 | 2026-12-10 | The viewer inserts the file name from server file-transfer packets into a
local path without any check. A hostile or com |
| CVE-2026-141196 | 7.6 | 2026-12-10 | The viewer sends the user's standing PulseAudio cookie to
the server, also with sound disabled, and tunnels server bytes |
| CVE-2026-146709 | 7.5 | 2026-12-10 | A flaw was found in librelp. An attacker on the network can bypass peer authentication to inject forged log entries or i |
| CVE-2026-94302 | 9.8 | 2026-12-10 | The device processes HTTP query parameters that write configuration variables before performing authentication and reque |
| CVE-2026-94303 | 9.8 | 2026-12-10 | The firmware update process checks a device-model identifier and an unkeyed MD5 checksum but does not verify a vendor si |
| CVE-2026-137800 | 8.1 | 2026-12-10 | An unauthenticated remote attacker in a man-in-the-middle position is able to read and modify OPC UA PubSub communicatio |
| CVE-2026-144044 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in annastaa annasta W |
| CVE-2026-144065 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Saiful Islam Produ |
| CVE-2026-144113 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Mamunur Rashid Sho |
| CVE-2026-144156 | 8.8 | 2026-12-10 | Cross-Site Request Forgery (CSRF) vulnerability in Arraytics WP Event Solution wp-event-solution allows Cross Site Reque |
| CVE-2026-147166 | 7.5 | 2026-12-10 | In lwIP, tcp_receive() (src/core/tcp_in.c) queues an out-of-order TCP segment on the ooseq queue without trimming it to  |
| CVE-2026-104685 | 8.4 | 2026-12-10 | Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability in TÜBİTAK BİLGEM Yazılım T |
| CVE-2026-109192 | 7.2 | 2026-12-10 | The Ninja Forms Views – Display & Edit Ninja Forms Submissions on your site frontend plugin for WordPress is vulnerable  |
| CVE-2026-117689 | 7.5 | 2026-12-10 | The Autopay plugin for WordPress is vulnerable to Insecure Direct Object Reference in all versions up to, and including, |
| CVE-2026-120041 | 7.5 | 2026-12-10 | The Tiered Pricing Table for WooCommerce plugin for WordPress is vulnerable to Local File Inclusion in all versions up t |
| CVE-2026-120680 | 7.2 | 2026-12-10 | The WP Travel – Ultimate Travel Booking System, Tour Management Engine plugin for WordPress is vulnerable to Stored Cros |
| CVE-2026-121791 | 7.2 | 2026-12-10 | The Range Slider Addon for Gravity Forms plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'inpu |
| CVE-2026-133366 | 7.2 | 2026-12-10 | The Custom Payment Gateways for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'a |
| CVE-2026-136480 | 7.2 | 2026-12-10 | The Vertical News Scroller plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment' parameter |
| CVE-2026-136527 | 7.2 | 2026-12-10 | The Full Width Slider – Responsive Hero, Banner & Image Slider plugin for WordPress is vulnerable to Stored Cross-Site S |
| CVE-2026-136879 | 7.2 | 2026-12-10 | The POS Entegratör – Gurmehub Ödeme Eklentisi plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the  |
| CVE-2026-136886 | 7.2 | 2026-12-10 | The PayPal Brasil para WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'wc-bcdc-br |
| CVE-2026-139941 | 7.2 | 2026-12-10 | The WebP Express plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'alt_text' parameter in all v |
| CVE-2026-149363 | 8.8 | 2026-12-10 | The Privileged Access Management System developed by Dimerco Data System has a Remote Code Execution vulnerability. When |
| CVE-2026-149364 | 8.8 | 2026-12-10 | The Privileged Access Management System developed by Dimerco Data System has a Use of Hard-coded Cryptographic Key vulne |
| CVE-2026-15347 | 7.5 | 2026-12-10 | The Easy Upload Files During Checkout plugin for WordPress is vulnerable to generic SQL Injection via the 'eufdc' parame |
| CVE-2026-92250 | 7.2 | 2026-12-10 | The WPtouch – Make your WordPress Website Mobile-Friendly plugin for WordPress is vulnerable to Stored Cross-Site Script |
| CVE-2026-130807 | 9.8 | 2026-12-10 | Use after free in mod_ssl in Apache Software Foundation Apache HTTP Server 2.4.17 through 2.4.71 on all platforms allows |
| CVE-2026-133856 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WPVibes Elementor  |
| CVE-2026-136000 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in MetaSlider Respons |
| CVE-2026-136088 | 7.5 | 2026-12-10 | Missing Authorization vulnerability in ThemeGrill User Registration user-registration allows Exploiting Incorrectly Conf |
| CVE-2026-136097 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in ThemeGrill User Re |
| CVE-2026-137827 | 9.8 | 2026-12-10 | Missing synchronization in mod_http2 in Apache HTTP Server 2.4.17 through 2.4.71 allows a remote attacker to corrupt hea |
| CVE-2026-137986 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Extend Themes Coli |
| CVE-2026-138141 | 7.5 | 2026-12-10 | Incorrect Privilege Assignment vulnerability in WPMU DEV Defender Security defender-security allows Privilege Escalation |
| CVE-2026-138322 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Magepeople inc. Bo |
| CVE-2026-138464 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in CVP Content Views  |
| CVE-2026-138782 | 7.5 | 2026-12-10 | NULL pointer dereference in mod_http2 in Apache HTTP Server 2.4.47 through 2.4.71 allows an unauthenticated client to ca |
| CVE-2026-141404 | 7.5 | 2026-12-10 | Reachable assertion in mod_http2 in Apache HTTP Server 2.4.55 through 2.4.71 allows an unauthenticated client to cause a |
| CVE-2026-144006 | 7.3 | 2026-12-10 | Authentication Bypass Using an Alternate Path or Channel vulnerability in EventPrime EventPrime eventprime-event-calenda |
| CVE-2026-144017 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in YayCommerce YayExt |
| CVE-2026-144053 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Pixelite Events Ma |
| CVE-2026-144054 | 8.8 | 2026-12-10 | Cross-Site Request Forgery (CSRF) vulnerability in WebAppick CTX Feed webappick-product-feed-for-woocommerce allows Cros |
| CVE-2026-144070 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in POSIMYTH Innovatio |
| CVE-2026-144077 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in CusRev Customer Re |
| CVE-2026-144081 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Elementor Ally poj |
| CVE-2026-144086 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in moomooagency Produ |
| CVE-2026-144110 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Mamunur Rashid Var |
| CVE-2026-144132 | 7.5 | 2026-12-10 | Allocation of Resources Without Limits or Throttling vulnerability in PrecisionWP BackupEase backupease allows HTTP DoS. |
| CVE-2026-144140 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Magepeople inc. Bu |
| CVE-2026-144159 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Dango Web Block Us |
| CVE-2026-144160 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Dango Web Block Us |
| CVE-2026-144162 | 7.1 | 2026-12-10 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in mra13 / Team Tips  |
| CVE-2026-144167 | 8.8 | 2026-12-10 | Cross-Site Request Forgery (CSRF) vulnerability in Kaliforms Kali Forms kali-forms allows Cross Site Request Forgery.Thi |
| CVE-2026-144878 | 9.1 | 2026-12-10 | An authenticated Remote Code Execution (RCE) vulnerability was identified in Administration Console. A user with access  |
| CVE-2026-144879 | 9.6 | 2026-12-10 | A critical Remote Code Execution (RCE) vulnerability was identified in the server-side template rendering mechanism used |
| CVE-2026-80468 | 7.5 | 2026-12-10 | Improper neutralization of special elements used in an SQL command ('SQL injection') vulnerability in Talentsoft Yazılım |
| CVE-2026-142340 | 7.2 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-135497 | 9.8 | 2026-12-10 | Xiaomi Mi Router 3 (R3), Mi Router Pro (R3P), Mi Router HD (R3D), and Mi Router 3C (R3L) contain a path traversal vulner |
| CVE-2026-142341 | 7.2 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-142342 | 7.2 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-142343 | 7.2 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-142344 | 7.2 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-142345 | 7.2 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-142346 | 7.2 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-142347 | 8.1 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-142348 | 7.2 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-142349 | 7.2 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-142350 | 7.2 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-142351 | 7.2 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-142352 | 7.2 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-142353 | 7.2 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-142354 | 7.2 | 2026-12-10 | InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit |
| CVE-2026-142355 | 7.2 | 2026-12-10 | InHand Networks ER805 prior to 2.0.30 contains an OS command injection vulnerability in the IPsec configuration function |
| CVE-2026-142356 | 7.2 | 2026-12-10 | InHand Networks ER805 prior to 2.0.30 contains an OS command injection vulnerability in the Captive Portal deletion func |
| CVE-2026-142357 | 7.2 | 2026-12-10 | InHand Networks ER805 prior to 2.0.30 contains an OS command injection vulnerability in the DDNS configuration function  |
| CVE-2026-142358 | 7.2 | 2026-12-10 | InHand Networks ER805 prior to 2.0.30 contains an OS command injection vulnerability in the L2TP VPN function that allow |
| CVE-2026-142359 | 7.2 | 2026-12-10 | InHand Networks ER805 prior to 2.0.30 contains an OS command injection vulnerability in the PPPoE dial-up function that  |
| CVE-2026-142360 | 7.2 | 2026-12-10 | InHand Networks ER805 prior to 2.0.30 contains an OS command injection vulnerability in the packet capture function that |
| CVE-2026-142361 | 7.2 | 2026-12-10 | InHand Networks ER805 prior to 2.0.30 contains an OS command injection vulnerability in the link quality monitoring func |
| CVE-2026-142362 | 7.2 | 2026-12-10 | InHand Networks ER805 prior to 2.0.30 contains an OS command injection vulnerability in the Captive Portal logo configur |
| CVE-2026-142363 | 7.2 | 2026-12-10 | InHand Networks ER805 prior to 2.0.30 contains an OS command injection vulnerability in the VRRP configuration function  |
| CVE-2026-142364 | 7.2 | 2026-12-10 | InHand Networks ER805 prior to 2.0.30 contains an OS command injection vulnerability in the VXLAN configuration function |
| CVE-2026-142365 | 7.2 | 2026-12-10 | InHand Networks ER805 prior to 2.0.30 contains an OS command injection vulnerability in the static routing function that |
| CVE-2026-142366 | 7.2 | 2026-12-10 | InHand Networks ER805 prior to 2.0.30 contains an OS command injection vulnerability in the IPsec peer configuration fun |
| CVE-2026-142367 | 7.2 | 2026-12-10 | InHand Networks ER805 prior to 2.0.30 contains an OS command injection vulnerability in the QoS configuration function t |
| CVE-2026-142384 | 8.1 | 2026-12-10 | An Out-of-bounds Write vulnerability [CWE-787] vulnerability in Fortinet FortiMail 8.0.0, FortiMail 7.6.0 through 7.6.5, |
| CVE-2026-149307 | 10.0 | 2026-12-10 | A vulnerability was found in D-Link DIR-868L 2.01b05/2.03b01/2.05/2.05WW/2.05b01. This issue affects some unknown proces |
| CVE-2026-149398 | 7.1 | 2026-12-10 | MikoPBX Core before 2026.6.99 contains an absolute path traversal vulnerability in the DELETE /pbxcore/api/v3/files/{id} |
| CVE-2026-149399 | 8.2 | 2026-12-10 | PictShare before 3.8.0 contains a use of less trusted source vulnerability in getUserIP() that trusts client-supplied CF |
| CVE-2026-149404 | 7.1 | 2026-12-10 | Group-Office before 6.8.181, 25.0.116, and 26.0.58 contains an arbitrary file write vulnerability in MessageController:: |
| CVE-2026-149408 | 8.5 | 2026-12-10 | Dockhand through 1.0.58 contains an improper authorization vulnerability that allows non-admin users with settings:edit  |
| CVE-2026-149409 | 8.8 | 2026-12-10 | Dockhand through 1.0.58 contains an authentication bypass vulnerability that allows non-admin users with settings:edit t |
| CVE-2026-149410 | 8.8 | 2026-12-10 | Dockhand through 1.0.58 contains a remote code execution vulnerability that allows users with stacks:view permission to  |
| CVE-2026-149411 | 8.1 | 2026-12-10 | WWBN AVideo from 29.1.0 before 29.10.0 contains an incomplete fix in the Meet plugin's uploadRecordedVideo.json.php endp |
| CVE-2026-149412 | 7.5 | 2026-12-10 | WWBN AVideo before 29.10.0 contains a server-side request forgery vulnerability in isSSRFSafeURL() that fails to block C |
| CVE-2026-149414 | 7.5 | 2026-12-10 | n8n before 2.49.2 and 3.x before 3.4.0 contains a sandbox escape vulnerability in workflow expression evaluation, where  |
| CVE-2026-149415 | 7.4 | 2026-12-10 | n8n before 2.49.0 and 3.x before 3.3.0 contains an improper authorization vulnerability in the Chroma Vector Store node, |
| CVE-2026-149428 | 8.1 | 2026-12-10 | SiYuan before 3.9.0 fails to consistently identify JavaScript query embeds during clipboard sanitization, allowing attac |
| CVE-2026-149431 | 9.6 | 2026-12-10 | SiYuan before 3.9.0 contains a code execution vulnerability that allows web-based attackers to run JavaScript by forging |
| CVE-2026-149437 | 9.6 | 2026-12-10 | SiYuan before 3.9.0 contains a stored cross-site scripting vulnerability that allows attackers to inject markup through  |
| CVE-2026-149438 | 9.6 | 2026-12-10 | SiYuan Desktop before 3.9.0 contains a stored cross-site scripting vulnerability that allows attackers to inject markup  |
| CVE-2026-149443 | 7.5 | 2026-12-10 | NocoDB before 2026.10.2 contains a race condition in registerNewUserIfAllowed that allows unauthenticated attackers to o |
| CVE-2026-149451 | 8.1 | 2026-12-10 | NocoDB before 2026.10.0 does not verify that attachment paths or URLs supplied to data-import preview and import operati |
| CVE-2026-149452 | 7.5 | 2026-12-10 | NocoDB before 2026.10.2 contains an information disclosure vulnerability in the public shared calendar endpoint that all |
| CVE-2026-149456 | 7.2 | 2026-12-10 | NocoDB from 2026.05.1 before 2026.10.2 contains a path traversal vulnerability in validateSqliteFilename.ts that allows  |
| CVE-2026-149459 | 7.5 | 2026-12-10 | NocoDB before 2026.10.2 contains a race condition vulnerability in signup that allows unauthenticated attackers to creat |
| CVE-2026-149460 | 7.5 | 2026-12-10 | NocoDB before 2026.08.0 contains an information disclosure vulnerability that allows anonymous attackers to read hidden  |
| CVE-2026-149461 | 7.5 | 2026-12-10 | NocoDB before 2026.08.0 contains an information disclosure vulnerability that allows unauthenticated attackers to read h |
| CVE-2026-149463 | 7.7 | 2026-12-10 | NocoDB before 2026.10.2 contains an information disclosure vulnerability that allows authenticated users to infer restri |
| CVE-2026-149464 | 7.5 | 2026-12-10 | Grav from 2.0.0 before 2.2.35 and the Grav Flex Objects plugin before 1.4.20 contain an authorization bypass in front-en |
| CVE-2026-149465 | 7.5 | 2026-12-10 | Grav from 2.0.0 before 2.2.35 and the Grav API plugin before 1.1.26 contain an information disclosure vulnerability that |
| CVE-2026-149466 | 9.8 | 2026-12-10 | Grav from 2.0.0 before 2.2.35 contains an authorization bypass vulnerability that allows page editors to overwrite or st |
| CVE-2026-149467 | 7.1 | 2026-12-10 | Grav 2.x before 2.2.35, with the API plugin before 1.1.26, contains a path traversal vulnerability because an unvalidate |
| CVE-2026-149469 | 8.0 | 2026-12-10 | Grav 2.0.0 before 2.2.35 names the temporary folder for pending form uploads after the visitor's raw PHP session id, and |
| CVE-2026-149471 | 7.5 | 2026-12-10 | Grav 2.0.0 before 2.2.35 contains a Twig sandbox bypass vulnerability that allows publishers to read restricted configur |
| CVE-2026-149473 | 8.8 | 2026-12-10 | Admidio before 5.0.19 contains an improper privilege management vulnerability allowing group leaders and contact editors |
| CVE-2026-149480 | 7.5 | 2026-12-10 | markdown-exec from 0.1.0 before 1.14.1 contains a code injection vulnerability in the code_block() helper that wraps out |
| CVE-2026-149483 | 9.8 | 2026-12-10 | Reposilite from 3.0.0 before 3.6.7 contains an authentication bypass vulnerability in LdapAuthenticator.authenticate tha |
| CVE-2026-149491 | 9.0 | 2026-12-10 | OpenRemote core before 1.35.0 contains a stored cross-site scripting vulnerability that allows realm asset writers to in |
| CVE-2026-149492 | 7.1 | 2026-12-10 | Budibase before 4.0.0 contains an incorrect authorization vulnerability that allows workspace-scoped creators to modify  |
| CVE-2026-149497 | 7.5 | 2026-12-10 | SvelteKit from 2.49.0 before 3.4.1 contains a memory exhaustion vulnerability that allows unauthenticated attackers to c |
| CVE-2026-149498 | 7.5 | 2026-12-10 | SvelteKit (@sveltejs/kit) from 2.47.3 before 3.4.1 contains a denial of service vulnerability that allows unauthenticate |
| CVE-2026-149499 | 7.5 | 2026-12-10 | SvelteKit @sveltejs/kit from 3.0.0-next.11 before 3.4.1 contains a denial of service vulnerability that allows remote at |
| CVE-2026-149502 | 7.5 | 2026-12-10 | @sveltejs/kit from 3.0.0-next.25 before 3.4.1 attempts to add a header to responses with immutable headers, such as thos |
| CVE-2026-149505 | 7.5 | 2026-12-10 | SvelteKit @sveltejs/adapter-node from 6.0.0-next.12 before 6.0.6 contains a denial of service vulnerability that allows  |
| CVE-2026-149506 | 7.5 | 2026-12-10 | SvelteKit (@sveltejs/kit) from 2.42.0 before 3.4.1 contains a denial of service vulnerability that allows unauthenticate |
| CVE-2026-149508 | 8.8 | 2026-12-10 | Astral uv 0.1.29 before 0.13.10 extracts ZIP members that use data descriptors to the end of their compressed data, igno |
| CVE-2026-149552 | 7.8 | 2026-12-10 | tmuxinator from 0.10.0 before 3.4.3 contains an OS command injection vulnerability in new_project_with_session in lib/tm |
| CVE-2026-149553 | 7.8 | 2026-12-10 | tmuxinator from 0.10.0 before 3.4.3 contains a template injection vulnerability in new_project_with_session in lib/tmuxi |
| CVE-2026-149554 | 7.8 | 2026-12-10 | Tmuxinator from 0.10.0 before 3.4.3 contains a command injection vulnerability in the tmuxinator new <project> <session> |
| CVE-2026-149555 | 7.8 | 2026-12-10 | tmuxinator from 0.10.0 before 3.4.3 contains a command injection vulnerability in the tmuxinator new command that copies |
| CVE-2026-120652 | 7.0 | 2026-12-10 | An authentication bypass vulnerability was discovered in Lenovo Vantage, Lenovo Commercial Vantage, and Lenovo Baiying t |
| CVE-2026-130895 | 8.8 | 2026-12-10 | A vulnerability was reported in Lenovo Smartdeu PC application, distributed exclusively in the Chinese market, where an  |
| CVE-2026-130896 | 7.1 | 2026-12-10 | A vulnerability was reported in Lenovo Smartdeu PC application, distributed exclusively in the Chinese market, where an  |
| CVE-2026-130897 | 8.8 | 2026-12-10 | A vulnerability was reported in Lenovo Smartdeu PC application, distributed exclusively in the Chinese market, where ins |
| CVE-2026-130898 | 8.8 | 2026-12-10 | A vulnerability was reported in Lenovo Smartedu PC application, distributed exclusively in the Chinese market, where an  |
| CVE-2026-130900 | 8.8 | 2026-12-10 | A vulnerability was reported in Lenovo Emulator Application, distributed exclusively in the Chinese market, where an ins |
| CVE-2026-149308 | 10.0 | 2026-12-10 | A vulnerability was identified in D-Link DIR-868L 2.03b01. The affected element is an unknown function of the file /htdo |
| CVE-2026-149309 | 10.0 | 2026-12-10 | A vulnerability was determined in D-Link DIR-868L 2.03b01. Impacted is the function SetMACFilters2 of the component HNAP |
| CVE-2026-149664 | 7.2 | 2026-12-10 | Akaunting through 3.3.2 contains an authorization bypass vulnerability in app/Http/Controllers/Auth/Users.php that allow |
| CVE-2026-149667 | 9.8 | 2026-12-10 | An Otter Wiki 2.2.0 before 2.27.0 contains an improper link resolution vulnerability in Wiki.upload_attachments that all |
| CVE-2026-149676 | 8.1 | 2026-12-10 | dnsmasq 2.93 contains a signal handler race condition that allows remote attackers to corrupt memory by interleaving PIP |
| CVE-2026-149681 | 7.5 | 2026-12-10 | Transmission 3.00 and 4.0.0 before 4.1.5 contains an out-of-bounds read vulnerability in libtransmission block handling  |
| CVE-2026-149682 | 8.8 | 2026-12-10 | LocalAI 4.2.0 through 5.2.0 contains a server-side template injection vulnerability in the tinygrad backend that renders |
| CVE-2026-149693 | 7.5 | 2026-12-10 | SGLang through 1.0.0 contains an improper input validation vulnerability that allows unauthenticated attackers to crash  |
| CVE-2026-100284 | 9.8 | 2026-12-10 | Multiple OS command injection vulnerabilities in the SNMP management CGI (/cgi-bin/snmp_mgr.cgi) of Western Digital My C |
| CVE-2026-100285 | 7.2 | 2026-12-10 | Multiple OS command injection vulnerabilities in the USB backup page (/web/backups/usb_backup.php) of the Western Digita |
| CVE-2026-126961 | 9.8 | 2026-12-10 | Devman OpenCart Google Marketing Tools Extension product_id_key Deserialization of Untrusted Data Remote Code Execution  |
| CVE-2026-127238 | 9.8 | 2026-12-10 | SolarWinds Web Help Desk was found to be affected by a broken access control vulnerability that may allow an authenticat |
| CVE-2026-127267 | 7.1 | 2026-12-10 | In Progress® Kendo® UI for jQuery versions prior to 2026.4.1111, Editable installs its own unencoded errorTemplate over  |
| CVE-2026-127268 | 7.1 | 2026-12-10 | In Progress® Kendo® UI for jQuery versions prior to 2026.4.1111, the TabStrip, Menu, and PanelBar components interpolate |
| CVE-2026-127269 | 7.1 | 2026-12-10 | In Progress® Kendo® UI for jQuery versions prior to 2026.4.1111, the Form component's _errorTemplate interpolates the va |
| CVE-2026-129519 | 9.3 | 2026-12-10 | An authenticated attacker with access to the /extracted-files endpoint and the required role can exploit an improper NGI |
| CVE-2026-130825 | 7.5 | 2026-12-10 | The Mindray TE5, TE7, and TE7 Max includes a legacy insecure update mechanism. During startup, the TE5, TE7, TE7 Max aut |
| CVE-2026-130827 | 7.3 | 2026-12-10 | The Mindray TE5, TE7, and TE7 Max application has several management accounts which utilize hardcoded credentials as wel |
| CVE-2026-131823 | 8.8 | 2026-12-10 | AOMEI Cyber Backup Hardcoded Cryptographic Key Privilege Escalation Vulnerability. This vulnerability allows remote atta |
| CVE-2026-131824 | 7.5 | 2026-12-10 | AOMEI Cyber Backup AOMEIApiGateway Directory Traversal Information Disclosure Vulnerability. This vulnerability allows r |
| CVE-2026-131826 | 8.6 | 2026-12-10 | AOMEI Cyber Backup username SQL Injection Authentication Bypass Vulnerability. This vulnerability allows remote attacker |
| CVE-2026-131828 | 7.8 | 2026-12-10 | llama.cpp GGUF File Parsing Integer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attac |
| CVE-2026-131832 | 7.8 | 2026-12-10 | llama.cpp GGUF File Parsing GEMMA4A Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability a |
| CVE-2026-131833 | 7.8 | 2026-12-10 | llama.cpp GGUF File Parsing set_swa_pattern Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnera |
| CVE-2026-131834 | 7.8 | 2026-12-10 | llama.cpp Multimodal  GGUF File Parsing Out-Of-Bounds Write Remote Code Execution Vulnerability. This vulnerability allo |
| CVE-2026-131835 | 7.8 | 2026-12-10 | llama.cpp GGUF File Parsing HunyuanVL Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability |
| CVE-2026-131836 | 7.8 | 2026-12-10 | llama.cpp GGUF File Parsing MINICPM-V Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability |
| CVE-2026-131837 | 8.1 | 2026-12-10 | llama.cpp server_context_impl destroy vocab Use-After-Free Remote Code Execution Vulnerability. This vulnerability allow |
| CVE-2026-132172 | 7.4 | 2026-12-10 | In Apache Camel Kamelets, the spring-rabbitmq-source and spring-rabbitmq-sink Kamelets support TLS through the protocol  |
| CVE-2026-133559 | 7.4 | 2026-12-10 | When configured to use a remote NetBox instance, Malcolm fails to validate TLS certificates for certain NetBox API commu |
| CVE-2026-133567 | 7.4 | 2026-12-10 | Malcolm contains an authentication bypass vulnerability affecting multiple NGINX redirect locations. Authentication chec |
| CVE-2026-133966 | 8.1 | 2026-12-10 | The Elessi - WooCommerce AJAX WordPress Theme - RTL support theme for WordPress is vulnerable to Arbitrary File Upload i |
| CVE-2026-133996 | 7.8 | 2026-12-10 | MLflow Statsmodels _load_model Deserialization of Untrusted Data Remote Code Execution Vulnerability. This vulnerability |
| CVE-2026-133997 | 7.8 | 2026-12-10 | MLflow PyFunc Model loader_module Code Injection Remote Code Execution Vulnerability. This vulnerability allows remote a |
| CVE-2026-133998 | 7.8 | 2026-12-10 | MLflow LlamaIndex load_model Code Injection Remote Code Execution Vulnerability. This vulnerability allows remote attack |
| CVE-2026-133999 | 7.8 | 2026-12-10 | MLflow PyFunc _load_context_model_and_signature Code Injection Remote Code Execution Vulnerability. This vulnerability a |
| CVE-2026-134000 | 7.8 | 2026-12-10 | MLflow Spark  _load_spark_connect_model Code Injection Remote Code Execution Vulnerability. This vulnerability allows re |
| CVE-2026-134001 | 7.8 | 2026-12-10 | MLflow TensorFlow keras_module Code Injection Remote Code Execution Vulnerability. This vulnerability allows remote atta |
| CVE-2026-134002 | 7.8 | 2026-12-10 | MLflow TensorFlow keras_module Code Injection Remote Code Execution Vulnerability. This vulnerability allows remote atta |
| CVE-2026-134003 | 7.8 | 2026-12-10 | MLflow XGBoost model_class Code Injection Remote Code Execution Vulnerability. This vulnerability allows remote attacker |
| CVE-2026-134004 | 7.8 | 2026-12-10 | MLflow  PyTorch pickle_module_info Code Injection Remote Code Execution Vulnerability. This vulnerability allows remote  |
| CVE-2026-134008 | 7.8 | 2026-12-10 | GIMP XPM File Parsing Vulnerable Third-Party Component Remote Code Execution Vulnerability. This vulnerability allows re |
| CVE-2026-138265 | 7.2 | 2026-12-10 | Impact
For sites that allow users to supply untrusted user input, malicious use of an internal function (not part of the |
| CVE-2026-138267 | 7.2 | 2026-12-10 | vega-embed is used by host applications to draws graphs defined by end users in Vega/Vega-Lite JSON "specifications"

So |
| CVE-2026-140180 | 8.1 | 2026-12-10 | An authorization bypass vulnerability exists in Malcolm's nginx gateway due to inconsistent URI normalization between th |
| CVE-2026-140264 | 7.5 | 2026-12-10 | A path traversal vulnerability exists in Malcolm’s docker-uid-gid-setup.sh startup script. Improper neutralization of sp |
| CVE-2026-145782 | 7.5 | 2026-12-10 | In server mode pgAdmin 4 gives each user a private storage directory below the storage root, STORAGE_DIR, and the File M |
| CVE-2026-145783 | 9.1 | 2026-12-10 | In server mode, when kerberos is listed in AUTHENTICATION_SOURCES, pgAdmin 4 logs a user in with a Kerberos ticket that  |
| CVE-2026-145785 | 8.8 | 2026-12-10 | In server mode pgAdmin 4 can require a second authentication factor after the password. The decorator that checks the se |
| CVE-2026-145791 | 8.8 | 2026-12-10 | In server mode, pgAdmin restores a plain-format backup file by running psql on it. Since pgAdmin 4 version 9.11 it start |
| CVE-2026-145793 | 8.1 | 2026-12-10 | In server mode, pgAdmin 4 can require a second authentication factor after the password. The page that registers and rem |
| CVE-2026-145795 | 7.1 | 2026-12-10 | The Import/Export Data tool of pgAdmin 4 built a psql \copy command from a query or object names and passed it to psql,  |
| CVE-2026-149763 | 7.5 | 2026-12-10 | Sudo 1.9.8 through 1.9.17p2 contains a NULL pointer dereference vulnerability in sudo_logsrvd that allows unauthenticate |
| CVE-2026-149771 | 9.8 | 2026-12-10 | An authentication bypass vulnerability exists in the bundled Hawtio management console of OpenNMS Meridian and Horizon.  |
| CVE-2026-149782 | 7.2 | 2026-12-10 | APScheduler 3.0.0 through 3.11.3 contains an unsafe deserialization vulnerability that allows attackers to execute code  |
| CVE-2026-149798 | 8.3 | 2026-12-10 | Sharry 1.9.0 through 1.17.0 contains an authorization bypass vulnerability that allows authenticated attackers to modify |
| CVE-2026-149799 | 7.5 | 2026-12-10 | XX-Net through 5.16.7 contains a path traversal vulnerability in the do_GET() handler of web_control.py that allows unau |
| CVE-2026-149801 | 7.8 | 2026-12-10 | TUXEDO Control Center 2.1.8 before 3.0.10 contains an OS command injection vulnerability in the root tccd daemon that al |
| CVE-2026-149811 | 8.8 | 2026-12-10 | A privilege escalation vulnerability exists in multiple versions of OpenNMS Meridian and Horizon that lets a low-privile |
| CVE-2026-19772 | 7.8 | 2026-12-10 | Linux Mint Xreader PDF File Parsing Type Confusion Remote Code Execution Vulnerability. This vulnerability allows remote |
| CVE-2026-28333 | 9.9 | 2026-12-10 | SolarWinds Web Help Desk was found to be affected by a remote code execution vulnerability when an injected malicious pa |
| CVE-2026-28334 | 9.1 | 2026-12-10 | SolarWinds Web Help Desk was found to be affected by a remote code execution vulnerability when an injected malicious pa |
| CVE-2026-55868 | 9.1 | 2026-12-10 | Secure Reliable Transport (SRT) is an open source protocol and technology stack for reliable, secure, low-latency video  |
| CVE-2026-55869 | 9.1 | 2026-12-10 | Secure Reliable Transport (SRT) is an open source protocol and technology stack for reliable, secure, low-latency video  |
| CVE-2026-63007 | 8.1 | 2026-12-10 | Uyuni is an open-source systems management and configuration platform. Prior to 4.3.92-0, 5.1.28-0, and 5.2.19-0, the pu |
| CVE-2026-63009 | 7.1 | 2026-12-10 | Uyuni is an open-source systems management and configuration platform. Prior to 4.3.92-0, 5.1.28-0, and 5.2.19-0, the PO |
| CVE-2026-63631 | 9.9 | 2026-12-10 | Kubeflow Model Registry provides a central interface for indexing and managing machine learning models, versions, and ar |
| CVE-2026-67532 | 8.1 | 2026-12-10 | FrontMCP is a TypeScript-first framework for the Model Context Protocol. Prior to 1.5.4, verifyTransparentToken() in lib |
| CVE-2026-71860 | 8.4 | 2026-12-10 | Kubeflow Model Registry provides a central interface for indexing and managing machine learning models, versions, and ar |
| CVE-2026-84300 | 7.5 | 2026-12-10 | FreeUnit is a community LTS fork of the Unit application server. Prior to 1.36.0, WebSocket frame handling in src/nxt_un |
| CVE-2026-84466 | 7.5 | 2026-12-10 | Sync-in Desktop is a full-featured application for file synchronization and server access. Prior to 2.2.0, the server di |
| CVE-2026-84467 | 7.3 | 2026-12-10 | Sync-in Desktop is a full-featured application for file synchronization and server access. Prior to 2.2.0, Sync-in Deskt |
| CVE-2026-84988 | 7.5 | 2026-12-10 | mqvpn is a multipath VPN using MASQUE and Multipath QUIC. Prior to 0.12.1, an unauthenticated remote client can send a Q |
| CVE-2026-85710 | 7.4 | 2026-12-10 | middleware-if-unless invokes Connect-style middleware when if or unless routing criteria match. In 1.6.0, fastHashEndpoi |
| CVE-2026-85998 | 7.5 | 2026-12-10 | sdns is a high-performance recursive DNS resolver with DNSSEC support. Prior to 1.7.3, a validating resolver does not is |
| CVE-2026-86004 | 9.6 | 2026-12-10 | ILDIS is an Indonesian Law Documentation Information System for managing legal documents. Prior to 4.17.1, the create, u |
| CVE-2026-86007 | 7.5 | 2026-12-10 | ILDIS is an Indonesian Law Documentation Information System for managing legal documents. From 4.0.0 until 4.2.0, Dokume |
| CVE-2026-86998 | 7.6 | 2026-12-10 | PasteGuard is a privacy proxy that masks personal data and secrets before forwarding requests to AI providers. Prior to  |
| CVE-2026-87002 | 7.0 | 2026-12-10 | Note Toolbar is an Obsidian plugin that adds customizable, context-aware toolbars to notes. Prior to 1.34.13, Note Toolb |
| CVE-2026-87007 | 7.5 | 2026-12-10 | fastCRW is a fast, lightweight Rust web scraper, crawler, and search API with an MCP server for AI agents. Prior to 0.30 |
| CVE-2026-92201 | 8.8 | 2026-12-10 | NetBSD Kernel Lua Out-Of-Bounds Write Local Privilege Escalation Vulnerability. This vulnerability allows local attacker |
| CVE-2026-96796 | 8.8 | 2026-12-10 | Horilla is an HR and CRM software. From 1.2.1 until 1.6.1, a payroll-capable user can store raw Python in FilingStatus.p |
| CVE-2026-97393 | 7.5 | 2026-12-10 | Horilla is an HR and CRM software. From 1.3.1 until 1.6.0, the media-serving view in base/views.py joins an attacker-con |
| CVE-2026-105519 | 8.1 | 2026-12-10 | Improper resolution of path equivalence in Microsoft Internet Information Services allows an unauthorized attacker to ex |
| CVE-2026-149819 | 8.1 | 2026-12-10 | An authentication bypass vulnerability exists in multiple versions of OpenNMS Meridian and Horizon when Kerberos LDAP lo |
| CVE-2026-149830 | 7.8 | 2026-12-10 | Kima before 6.4.3 contains an uncontrolled search path element vulnerability in KimaResults.load() that allows attackers |
| CVE-2026-149831 | 7.8 | 2026-12-10 | PyMeasure 0.8.0 through 0.16.0 contains an eval injection vulnerability in SequenceHandler.eval_string() that allows att |
| CVE-2026-149832 | 7.8 | 2026-12-10 | RouteE-Powertrain 1.2.0 before 2.1.0 contains an unsafe deserialization vulnerability in NGBoostEstimator.from_bytes() t |
| CVE-2026-149833 | 7.5 | 2026-12-10 | gptme before 0.39.0 contains an incomplete disallowed input check in the shell tool's auto-approval hook that lets attac |
| CVE-2026-149834 | 7.8 | 2026-12-10 | LibreYOLO through 1.8.0 contains an unsafe deserialization vulnerability in per-family model classes such as LibreUNet a |
| CVE-2026-149835 | 7.8 | 2026-12-10 | ScopeFoundry through 2.4.0 contains a code injection vulnerability in generate_loaders() that writes unescaped HDF5 data |
| CVE-2026-149836 | 7.8 | 2026-12-10 | DSI through 1.2.8 contains an eval injection vulnerability in Sqlite.find_cell() that allows attackers to execute Python |
| CVE-2026-149837 | 7.8 | 2026-12-10 | pynapple 0.3.5 through 0.11.4 contains an unsafe deserialization vulnerability in its NPZ loader that unpickles object a |
| CVE-2026-149838 | 7.8 | 2026-12-10 | CellProfiler through 4.2.9 contains an eval injection vulnerability in Joiner.parse() that allows attackers to execute c |
| CVE-2026-149839 | 7.8 | 2026-12-10 | OCELOT through 26.6.1 contains a code injection vulnerability in read_lattice_elegant() in ocelot/adaptors/elegant2ocelo |
| CVE-2026-149840 | 7.8 | 2026-12-10 | OCELOT through 26.6.1 contains a code injection vulnerability in the MAD-X lattice importer that allows attackers to exe |
| CVE-2026-149841 | 8.1 | 2026-12-10 | Postiz accepted a mobile sign-in credential on web pages outside the handoff it was meant for. Some authenticated reques |
| CVE-2026-149843 | 7.4 | 2026-12-10 | Postiz did not reliably invalidate earlier session tokens when a password changed through account recovery. The fix reje |
| CVE-2026-39913 | 7.5 | 2026-12-10 | IRAD Inteli RIS contains a missing authentication vulnerability in its web portal that allows unauthenticated remote att |
| CVE-2026-71431 | 7.2 | 2026-12-10 | SamWaf is a lightweight, open-source web application firewall. Prior to 1.3.21-beta.8, the authenticated SQL query API a |
| CVE-2026-85273 | 7.7 | 2026-12-10 | Braintrust is a JavaScript tracing and evaluation library. From 0.4.0 until 3.23.1, Claude Agent SDK instrumentation add |
| CVE-2026-85276 | 7.7 | 2026-12-10 | Braintrust is a platform and SDK for tracing, evaluating, and improving AI applications. From 0.2.0 until 0.28.0, Braint |
| CVE-2026-92264 | 7.5 | 2026-12-10 | Lutece Blobstore is a filesystem-backed blob storage plugin for Lutece applications. Prior to 2.1.3, the unauthenticated |
| CVE-2026-92696 | 8.2 | 2026-12-10 | HAProxy OpenManager is a web-based platform for centrally managing and monitoring HAProxy environments. Prior to 1.8.10, |
| CVE-2026-93415 | 9.9 | 2026-12-10 | HAProxy OpenManager is a web-based platform for centrally managing and monitoring HAProxy environments. Prior to 1.8.10, |
| CVE-2026-149870 | 7.4 | 2026-12-10 | Postiz did not invalidate earlier reset links after a successful password reset. The fix gives new reset links a 20-minu |
| CVE-2026-139933 | 9.1 | 2026-12-10 | Improper verification of cryptographic signature in Microsoft Teams SDK allows an unauthorized attacker to perform spoof |
| CVE-2026-147819 | 8.1 | 2026-12-10 | Zerogic SMS Forwarder for Android prior to 10.09.24 contains a missing authentication vulnerability in the PC Sync featu |
| CVE-2026-149920 | 9.8 | 2026-12-10 | If you have a Craft site with a public GraphQL endpoint that allows anonymous queries, you should update immediately.


 |
| CVE-2026-149921 | 9.1 | 2026-12-10 | The MongoDB Python Driver's GridFS file API does not validate the type of a caller-supplied file name before using it to |
| CVE-2026-149993 | 8.1 | 2026-12-10 | Postiz has a public endpoint that streams a video from a URL, used when picking a frame of a video in the media settings |
| CVE-2026-79612 | 7.1 | 2026-12-10 | Postiz limited only the invoice list of an organization's billing to its administrators. The other billing actions, such |
| CVE-2026-85729 | 7.5 | 2026-12-10 | TinyWeb is a web server for Windows written in Delphi. Prior to 2.05, TinyWeb's TSocket.Destroy method decrements the gl |
| CVE-2026-96779 | 9.8 | 2026-12-10 | NewClaw is a local-first cognitive assistant with persistent semantic memory, native tool calling, provider fallback, an |
| CVE-2026-149952 | 7.5 | 2026-12-11 | Pangolin 1.19.3 before 1.27.2 contains a missing authorization vulnerability in the /rdp, /ssh and /vnc browser gateway  |
| CVE-2026-149954 | 7.1 | 2026-12-11 | smolvm before 1.36.0 contains a link following vulnerability in safe_unpack_skipping() that allows attackers to escape t |
| CVE-2026-149956 | 7.5 | 2026-12-11 | aiortc before 1.17.0 contains an infinite loop vulnerability in decode_params() that allows remote WebRTC peers to exhau |
| CVE-2026-149957 | 7.5 | 2026-12-11 | VoidAuth 1.18.1 before 1.19.2 contains an infinite loop vulnerability in its optional LDAP server where readLength() dec |
| CVE-2026-149959 | 8.3 | 2026-12-11 | Kite before 0.19.0 contains a cross-site WebSocket hijacking vulnerability because the shared upgrader in pkg/wsutil/wsu |
| CVE-2026-149967 | 9.6 | 2026-12-11 | Pangolin before 1.27.0 contains an incorrect authorization vulnerability in createTarget() and updateTarget() that fails |
| CVE-2026-149978 | 7.5 | 2026-12-11 | Bastillion before 6.0.5 contains an insufficient session expiration vulnerability in the /admin/terms.ws terminal WebSoc |
| CVE-2026-149986 | 7.5 | 2026-12-11 | Mailu before 2024.06.74 contains an incorrect authorization vulnerability in its Nginx configuration that allows unauthe |
| CVE-2026-149991 | 9.1 | 2026-12-11 | Ocelot through 25.0.3 contains an incorrect comparison vulnerability in IPSecurityPolicy.Security that allows unauthenti |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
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
| CVE-2026-139934 | Microsoft / Azure API Management (APIM) | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-80325 | Ping Identity / PingIDM | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-80326 | Ping Identity / PingIDM | 2026-12-04 | 2026-12-07 | Unknown |

---

*Total entries in CISA KEV catalog: 1825*