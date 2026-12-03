# Vulnerability Intelligence Report

**Date:** 2026-12-03  
**Generated:** 2026-12-03T09:49:51Z  

---

## Executive Summary

Our environment faces significant exposure from 267 high-severity vulnerabilities, predominantly affecting WordPress plugins used in e-commerce and form management. Critical issues include SQL injection, stored cross-site scripting (XSS), local file inclusion, and arbitrary file deletion flaws. Additionally, five vulnerabilities were added to CISA's Known Exploited Vulnerabilities (KEV) catalog this week, targeting TYPO3 CMS, Rejetto HTTP File Server, GeoServer, and Drupal Core—all actively exploited in the wild. While no monitored CVEs currently overlap with the KEV catalog, the volume and severity of unpatched vulnerabilities represent substantial risk to customer data, platform integrity, and regulatory compliance.

---

## Risk Narrative

The current threat landscape reflects a sharp increase in exploitation of widely-deployed CMS plugins and open-source web platforms. Attackers are actively leveraging stored XSS, SQL injection, and file inclusion vulnerabilities to steal data, escalate privileges, and establish persistent footholds. The five CISA KEV additions this week—spanning TYPO3, Drupal, GeoServer, and Rejetto HFS—confirm adversaries are targeting common enterprise infrastructure. For businesses relying on WooCommerce and WordPress ecosystems, unpatched plugins create direct pathways to customer data theft, payment fraud, and regulatory penalties under GDPR and PCI-DSS. Prolonged exposure elevates the likelihood of ransomware deployment or supply chain compromise.

---

## Prioritized Action Items

1. Immediately audit and patch or disable all vulnerable WordPress plugins identified in this report, prioritizing CVE-2026-133401 (SQL Injection, CVSS 7.5) and CVE-2026-137274 (Local File Inclusion, CVSS 7.5).
2. Identify and immediately remediate any instances of TYPO3, Rejetto HFS, GeoServer, and Drupal Core in your environment, as all five newly added CISA KEV entries indicate active exploitation.
3. Apply the available patch for Dell Secure Connect Gateway Virtual Edition (CVE-2026-81116) to address the injection vulnerability in all instances running versions prior to 5.36.00.16.
4. Implement web application firewall (WAF) rules to detect and block XSS and SQL injection attempt patterns targeting the identified vulnerable plugin parameters as an interim mitigation.
5. Establish a continuous vulnerability monitoring process to ensure newly added CISA KEV entries are cross-referenced against your asset inventory within 24 hours of publication.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-119231 | 9.1 | 2026-12-02 | The 3D Print Pricing Calculator plugin for WordPress is vulnerable to limited file deletion due to insufficient file pat |
| CVE-2026-121793 | 7.2 | 2026-12-02 | The Colissimo shipping methods for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the |
| CVE-2026-133401 | 7.5 | 2026-12-02 | The Bit integrations – Form Integration, Webhook, Spreadsheets, CRM, LMS & Email Automation plugin for WordPress is vuln |
| CVE-2026-136599 | 7.2 | 2026-12-02 | The CubeWP Framework plugin for WordPress is vulnerable to Stored DOM-Based Cross-Site Scripting via the 'mt_keywords[]' |
| CVE-2026-136900 | 7.2 | 2026-12-02 | The EU Withdrawal and Legal Guarantee Compliance plugin for WordPress is vulnerable to Stored Cross-Site Scripting via t |
| CVE-2026-136901 | 7.2 | 2026-12-02 | The PiWeb Cancel order / Refund request for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scriptin |
| CVE-2026-137042 | 7.2 | 2026-12-02 | The EU Withdrawal Button for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'cust |
| CVE-2026-137141 | 7.2 | 2026-12-02 | The Database for Contact Form 7, WPforms, Elementor forms plugin for WordPress is vulnerable to Stored Cross-Site Script |
| CVE-2026-137274 | 7.5 | 2026-12-02 | The Product Table & List Builder for WooCommerce plugin for WordPress is vulnerable to Local File Inclusion in all versi |
| CVE-2026-81116 | 7.1 | 2026-12-02 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Neutralization of Spec |
| CVE-2026-81117 | 7.1 | 2026-12-02 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains a Selection of Less-Secure Algorit |
| CVE-2026-81118 | 8.4 | 2026-12-02 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Incorrect Authorization vulnera |
| CVE-2026-125666 | 8.1 | 2026-12-02 | Zohocorp ManageEngine ADManager Plus version below 8050 was affected by a missing authorization vulnerability in the AD  |
| CVE-2026-125670 | 8.8 | 2026-12-02 | Zohocorp ManageEngine ADManager Plus version below 8050 was affected by an authorization bypass vulnerability in the Mob |
| CVE-2026-125682 | 8.8 | 2026-12-02 | Zohocorp ManageEngine ADManager Plus version below 8043 was affected by an authenticated PowerShell command injection vu |
| CVE-2026-125684 | 8.8 | 2026-12-02 | Zohocorp ManageEngine ADManager Plus version below 8043 was affected by authenticated XML External Entity (XXE) injectio |
| CVE-2026-125692 | 8.5 | 2026-12-02 | Zohocorp ManageEngine ADManager Plus version below 8043 was affected by a privilege escalation vulnerability that allowe |
| CVE-2026-125693 | 8.0 | 2026-12-02 | Zohocorp ManageEngine ADManager Plus version below 8050 was affected by high-privilege arbitrary code execution vulnerab |
| CVE-2026-125737 | 7.5 | 2026-12-02 | Zohocorp ManageEngine ADManager Plus version below 8043 was affected by a authorization vulnerability in the Custom Func |
| CVE-2026-142005 | 9.8 | 2026-12-02 | Wren:AM up to and including 15.3.0 deserializes the jato.clientSession request parameter of the legacy JATO user interfa |
| CVE-2026-18764 | 8.2 | 2026-12-02 | Zohocorp ManageEngine ADManager Plus version below 8042 was affected by an authenticated command injection vulnerability |
| CVE-2026-109389 | 7.5 | 2026-12-02 | The NextMove Lite - Thank You Page for WooCommerce plugin for WordPress is vulnerable to Insecure Direct Object Referenc |
| CVE-2026-118234 | 7.2 | 2026-12-02 | The Tangible: Loops & Logic plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'data[data][<field |
| CVE-2026-120476 | 7.2 | 2026-12-02 | The Tangible: Loops & Logic plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'data[page]' param |
| CVE-2026-125301 | 7.5 | 2026-12-02 | The WPFront User Role Editor plugin for WordPress is vulnerable to Privilege Escalation via Administrator Account Takeov |
| CVE-2026-126044 | 7.5 | 2026-12-02 | The Woostify Pro plugin for WordPress is vulnerable to blind SQL Injection via the 'keyword' parameter in all versions u |
| CVE-2026-126756 | 9.8 | 2026-12-02 | The Listdom: AI-powered Business Directory with Classifieds Ads Listings plugin for WordPress is vulnerable to Deseriali |
| CVE-2026-127920 | 7.2 | 2026-12-02 | The Flexible Checkout Fields for WooCommerce – WooCommerce Checkout Manager plugin for WordPress is vulnerable to Stored |
| CVE-2026-130325 | 7.2 | 2026-12-02 | The WPML Multilingual & Multicurrency for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting  |
| CVE-2026-131591 | 7.2 | 2026-12-02 | The No External Links plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment' parameter in a |
| CVE-2026-131805 | 7.2 | 2026-12-02 | The Link Library plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'link_description' parameter  |
| CVE-2026-133365 | 7.2 | 2026-12-02 | The WCMultiShipping — Mondial Relay, Inpost & Chronopost for WooCommerce plugin for WordPress is vulnerable to Stored Cr |
| CVE-2026-133368 | 7.2 | 2026-12-02 | The Swatchly – Product Variation Swatches for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Script |
| CVE-2026-133411 | 7.2 | 2026-12-02 | The SupportCandy – Helpdesk, Support Ticket System & AI Chatbot plugin for WordPress is vulnerable to Stored Cross-Site  |
| CVE-2026-135273 | 7.5 | 2026-12-02 | The WP Directory Kit plugin for WordPress is vulnerable to SQL Injection via the 'post_id' parameter of the 'map_infowin |
| CVE-2026-136586 | 7.2 | 2026-12-02 | The Tilopay plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'description' parameter in all ver |
| CVE-2026-136594 | 7.2 | 2026-12-02 | The Quick PayPal Payments: Payment Button & Form plugin for WordPress is vulnerable to Stored Cross-Site Scripting via t |
| CVE-2026-136598 | 7.2 | 2026-12-02 | The External Links plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment' parameter in all  |
| CVE-2026-136937 | 7.2 | 2026-12-02 | The Transliterator – Multilingual and Multi-script Text Conversion plugin for WordPress is vulnerable to Stored Cross-Si |
| CVE-2026-137004 | 7.2 | 2026-12-02 | The MathML Block plugin for WordPress is vulnerable to Stored DOM-Based Cross-Site Scripting via the 'comment' parameter |
| CVE-2026-142057 | 7.5 | 2026-12-02 | FOG Project before 1.5.10.1870 and 1.6.0-alpha.980 before 1.6.0-beta.2316 contains an insufficiently protected credentia |
| CVE-2026-142062 | 7.1 | 2026-12-02 | FOG Project 1.6.0-alpha.1315 before 1.6.0-beta.2760 contains a path traversal vulnerability in the snapin upload handler |
| CVE-2026-142064 | 7.1 | 2026-12-02 | FOG Project 1.6.0-alpha.980 before 1.6.0-beta.2726 contains a cross-site request forgery vulnerability in FOGPage::delet |
| CVE-2026-142065 | 8.8 | 2026-12-02 | FOG Project before 1.5.10.2149 and 1.6.0-alpha.980 before 1.6.0-beta.2765 contains an OS command injection vulnerability |
| CVE-2026-142067 | 7.6 | 2026-12-02 | FOG Project before 1.5.10.2149 and 1.6.0-alpha.980 before 1.6.0-beta.2737 contains an authorization bypass through user- |
| CVE-2026-142068 | 8.1 | 2026-12-02 | FOG Project 1.6.0-alpha.1328 before 1.6.0-beta.2341 contains a path traversal vulnerability in the filedeletequeue API a |
| CVE-2026-142070 | 8.2 | 2026-12-02 | FOG Project before 1.5.10.2149 and 1.6.0-alpha.980 before 1.6.0-beta.2726 contains a missing authorization vulnerability |
| CVE-2026-142071 | 7.1 | 2026-12-02 | Directus 10.13.0 before 12.1.0 contains an incomplete fix for CVE-2026-35412 where the TUS resumable upload endpoint che |
| CVE-2026-125768 | 7.1 | 2026-12-02 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Complianz Complian |
| CVE-2026-129002 | 7.1 | 2026-12-02 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in iHomefinder, Inc.  |
| CVE-2026-129003 | 7.1 | 2026-12-02 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in iHomefinder, Inc.  |
| CVE-2026-129006 | 7.1 | 2026-12-02 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in iHomefinder, Inc.  |
| CVE-2026-135284 | 8.1 | 2026-12-02 | In JetBrains Kotlin before 2.5.0 path traversal was possible via Kotlin Multiplatform dependency metadata |
| CVE-2026-136043 | 9.8 | 2026-12-02 | Incorrect Privilege Assignment vulnerability in ShopApper Mobile App for WooCommerce mobile-app-for-woocommerce allows P |
| CVE-2026-136110 | 7.1 | 2026-12-02 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Wp Directory Kit W |
| CVE-2026-142091 | 7.8 | 2026-12-02 | GSV-TTS-Lite before 0.4.8 contains an unsafe deserialization vulnerability in gsv_tts/Loader.py that allows attackers to |
| CVE-2026-142092 | 7.8 | 2026-12-02 | lvm_read before 2.0 contains an unsafe deserialization vulnerability in read() that allows attackers to execute code by  |
| CVE-2026-142095 | 7.5 | 2026-12-02 | Swoole before 6.1.14 and 6.2.x before 6.2.7 contains a memory leak in the HTTP/2 header callback that copies each repeat |
| CVE-2026-142096 | 9.1 | 2026-12-02 | Swoole before 6.1.14 and 6.2.x before 6.2.7 contains an out-of-bounds read in php_swoole_redis_server_onReceive() that t |
| CVE-2026-142097 | 9.1 | 2026-12-02 | Swoole before 6.1.14 and 6.2.x before 6.2.7 contains an out-of-bounds read in onAccept() of swoole_http_server_coro.cc t |
| CVE-2026-142098 | 8.8 | 2026-12-02 | Datenstrom Yellow 0.8.6 before 1.0.7 contains a CRLF injection vulnerability in the edit extension account action that a |
| CVE-2026-103154 | 7.7 | 2026-12-02 | HCL BigFix Service Management is affected by a Server-Side Request Forgery (SSRF) vulnerability in the api parameter of  |
| CVE-2026-104695 | 9.8 | 2026-12-02 | Improper neutralization of special elements used in an SQL command ('SQL injection') vulnerability in 3K Yazılım ve Bili |
| CVE-2026-124827 | 8.8 | 2026-12-02 | An issue was discovered in Django 6.1 before 6.1.4, 6.0 before 6.0.11, and 5.2 before 5.2.20.
`django.contrib.gis.db.mod |
| CVE-2026-132092 | 9.8 | 2026-12-02 | An issue was discovered in Django 6.1 before 6.1.4, 6.0 before 6.0.11, and 5.2 before 5.2.20.
The `range` and `in` looku |
| CVE-2026-103920 | 7.6 | 2026-12-02 | Filament Curator is a media picker plugin for Filament panels. Prior to versions 3.7.10, 4.1.3, and 5.1.3, the media pic |
| CVE-2026-109416 | 7.2 | 2026-12-02 | Advantech WISE-6610 firmware before 1.2.6 contains an OS command injection vulnerability in the 802.1X Authenticator set |
| CVE-2026-109420 | 7.2 | 2026-12-02 | Advantech WISE-6610 firmware before 1.2.6 contains an OS command injection vulnerability in the MQTT certificate deletio |
| CVE-2026-13637 | 8.5 | 2026-12-02 | A stack-based buffer overflow vulnerability in Secure SignIn Service package in DSM before 1.1.7-0455 allows remote auth |
| CVE-2026-141093 | 7.5 | 2026-12-02 | In Eclipse BaSyx Go Components versions 1.0.12 to 1.1.5, the simplification of AASQL conditions resolves the operand of  |
| CVE-2026-142150 | 8.1 | 2026-12-02 | CodeIgniter4 before 4.7.6 contains an SQL injection vulnerability in Query::matchNamedBinds(), which substitutes named : |
| CVE-2026-142153 | 7.5 | 2026-12-02 | CodeIgniter4 before 4.7.5 contains a code injection vulnerability because view data is extracted into the same scope as  |
| CVE-2026-142154 | 8.8 | 2026-12-02 | CodeIgniter4 before 4.7.5 contains a code injection vulnerability that allows less-trusted template editors to execute P |
| CVE-2026-142155 | 9.8 | 2026-12-02 | CodeIgniter4 before 4.7.5 has an upload validation bypass: the is_image and mime_in rules accept filenames whose trailin |
| CVE-2026-69178 | 9.1 | 2026-12-02 | TastyIgniter is an open-source online ordering, table reservation, and restaurant management system. Prior to version 4. |
| CVE-2026-69179 | 9.1 | 2026-12-02 | TastyIgniter is an open-source online ordering, table reservation, and restaurant management system. Prior to version 4. |
| CVE-2026-69180 | 8.6 | 2026-12-02 | TastyIgniter is an open-source online ordering, table reservation, and restaurant management system. From version 4.0.0  |
| CVE-2026-69181 | 7.6 | 2026-12-02 | TastyIgniter is an open-source online ordering, table reservation, and restaurant management system. Prior to version 4. |
| CVE-2026-77612 | 9.1 | 2026-12-02 | TastyIgniter is an open-source online ordering, table reservation, and restaurant management system. From version 4.0.0  |
| CVE-2026-85253 | 8.8 | 2026-12-02 | This vulnerability impacts all versions of IdentityIQ and allows an unauthenticated attacker to access protected applica |
| CVE-2026-93356 | 8.8 | 2026-12-02 | Advantech WISE-6610 firmware before 1.2.6 contains an OS command injection vulnerability in several web management pages |
| CVE-2026-93359 | 7.2 | 2026-12-02 | Advantech WISE-6610 firmware before 1.2.6 contains an OS command injection vulnerability in the OpenVPN settings that al |
| CVE-2026-93361 | 8.8 | 2026-12-02 | Advantech WISE-6610 firmware before 1.2.6 contains an OS command injection vulnerability in the Wi-Fi Site Survey page t |
| CVE-2026-94371 | 7.5 | 2026-12-02 | Missing Authorization vulnerability in Augmency Teknoloji Sanayi Anonim Şirketi ARA-Backend Component and Augmency Tekno |
| CVE-2026-142136 | 8.1 | 2026-12-02 | A flaw was found in the Keycloak Operator, which is used to manage Keycloak instances on Kubernetes and OpenShift. The i |
| CVE-2026-61657 | 7.5 | 2026-12-02 | Zserio is a framework for serializing structured data with a compact and efficient way with low overhead. The fix for GH |
| CVE-2026-137328 | 7.5 | 2026-12-02 | vBulletin before 6.2.2 Patch Level 1, 6.2.3 Patch Level 1 and 6.2.4 Patch Level 1 contains a missing authorization vulne |
| CVE-2026-137330 | 9.8 | 2026-12-02 | vBulletin before 6.2.2 Patch Level 1, 6.2.3 Patch Level 1 and 6.2.4 Patch Level 1 contains a PHP object injection vulner |
| CVE-2026-142181 | 8.6 | 2026-12-02 | Dgraph 25.4.0 through 25.5.1 contains an information disclosure vulnerability that allows unauthenticated remote attacke |
| CVE-2026-142183 | 7.5 | 2026-12-02 | fflate through 0.8.3 contains a denial of service vulnerability in unzipSync and unzip that allows attackers to cause ex |
| CVE-2026-142184 | 7.5 | 2026-12-02 | Formidable through 3.5.4 contains an inefficient regular expression vulnerability in IncomingForm._getFileName that allo |
| CVE-2026-142190 | 7.5 | 2026-12-02 | Knex through 3.3.0 contains an sql injection vulnerability that allows attackers to inject SQL into DDL statements by su |
| CVE-2026-142191 | 7.5 | 2026-12-02 | Knex through 3.3.0 contains an sql injection vulnerability in the MSSQL dialect that allows attackers to inject T-SQL vi |
| CVE-2026-142192 | 7.5 | 2026-12-02 | Knex through 3.3.0 contains an sql injection vulnerability in the Oracle dialect refreshMaterializedView() that allows a |
| CVE-2026-142194 | 7.5 | 2026-12-02 | Latte through 3.1.10 contains a sandbox bypass vulnerability that allows template authors to call arbitrary PHP function |
| CVE-2026-142196 | 7.0 | 2026-12-02 | PyTorch Lightning through 2.6.6 contains an insecure deserialization vulnerability in FSDPStrategy.load_checkpoint that  |
| CVE-2026-142198 | 7.5 | 2026-12-02 | NCalc before 7.6.0 contains an uncontrolled recursion vulnerability that allows attackers to crash the host process by s |
| CVE-2026-142202 | 8.3 | 2026-12-02 | PHPOffice PHPWord through 1.4.0 contains a path traversal vulnerability in Element\Image::getImageString() and Writer\Ab |
| CVE-2026-142205 | 7.8 | 2026-12-02 | PocketSphinx through 5.1.1 contains heap buffer overflow vulnerabilities in its acoustic model, language model and featu |
| CVE-2026-142206 | 7.5 | 2026-12-02 | PyPika through 0.51.1 contains an sql injection vulnerability that allows attackers to inject SQL through unescaped patt |
| CVE-2026-142209 | 8.1 | 2026-12-02 | sabre/dav through 4.7.1 contains a path traversal vulnerability in Sabre\DAV\FS\Directory that allows remote clients to  |
| CVE-2026-142212 | 7.5 | 2026-12-02 | YamlDotNet through 18.1.0 contains an uncontrolled recursion vulnerability in YamlSequenceNode and YamlMappingNode GetHa |
| CVE-2026-142216 | 7.5 | 2026-12-02 | gemini-mcp-tool through 1.1.8 contains an argument injection vulnerability in executeGeminiCLI() that allows attackers c |
| CVE-2026-142226 | 7.5 | 2026-12-02 | DeepSeek Harness experimental inspector through 0.2.3-alpha.3 contains a remote code execution vulnerability that allows |
| CVE-2026-142239 | 7.4 | 2026-12-02 | SimpleSAMLphp SAML2 library before 5.0.14, 6.1.11, 6.2.9, 6.3.5, and 7.0.0-rc6 contains a signature verification bypass  |
| CVE-2026-142241 | 7.5 | 2026-12-02 | Mljar Mercury from 3.0.1 before 3.2.12 contains a missing authentication vulnerability in MercuryContentsHandler that al |
| CVE-2026-142243 | 8.1 | 2026-12-02 | Ncarlier webhookd from 1.21.0 before 1.22.1 contains a path traversal vulnerability in ResolveScript() that allows remot |
| CVE-2026-142245 | 7.4 | 2026-12-02 | kin-openapi through 0.153.0 contains an authentication bypass vulnerability that allows unauthenticated attackers to ski |
| CVE-2026-142246 | 7.7 | 2026-12-02 | KEDA through 2.21.1 contains a nil pointer dereference vulnerability in decryptClientKey in pkg/util/tls_config.go that  |
| CVE-2026-142253 | 7.5 | 2026-12-02 | InvoiceShelf through 2.4.8 contains a remote code execution vulnerability that allows network-positioned attackers to in |
| CVE-2026-142254 | 7.4 | 2026-12-02 | LimeSurvey through 7.12.1+261125 contains an improper expiration check in Authentication::newPassword() that allows unau |
| CVE-2026-142271 | 7.5 | 2026-12-02 | Claroline through 15.0.15 contains an unrestricted file upload vulnerability that allows authenticated quiz editors to w |
| CVE-2026-142275 | 8.1 | 2026-12-02 | Filestash before commit a634722 contains an open redirect vulnerability in the MCP OAuth flow that allows remote attacke |
| CVE-2026-142278 | 8.8 | 2026-12-02 | Papermerge Core 3.6.0a5 through 3.6.0a16 contains a privilege escalation vulnerability that allows authenticated users t |
| CVE-2026-142295 | 7.5 | 2026-12-02 | Mathesar 0.7.0 through 0.12.0 contains an unauthenticated memory exhaustion vulnerability because _get_publicly_shared_f |
| CVE-2026-142296 | 8.1 | 2026-12-02 | Zoraxy through 3.3.5 contains an open redirect token leakage vulnerability in the ZorxAuth SSO gateway handleAuthPage ha |
| CVE-2026-142300 | 7.3 | 2026-12-02 | PairDrop through 1.11.3 contains a prototype pollution vulnerability in the server/ws-server.js signaling server that al |
| CVE-2026-142307 | 7.1 | 2026-12-02 | Graylog through 7.2.3 contains a missing authorization vulnerability that allows any authenticated user to stop, start,  |
| CVE-2026-142319 | 8.1 | 2026-12-02 | Palmr through 3.3.2-beta contains a missing authentication vulnerability in the adminPreValidation hook that allows unau |
| CVE-2026-142320 | 7.7 | 2026-12-02 | Palmr through 3.3.2-beta contains a missing authentication vulnerability in the s3StorageRoutes plugin that allows unaut |
| CVE-2026-142327 | 7.4 | 2026-12-02 | Artalk through 2.10.1 contains an authentication bypass vulnerability that allows remote attackers to take over administ |
| CVE-2026-142333 | 7.1 | 2026-12-02 | Palmr through 3.3.2-beta contains an authorization bypass vulnerability that allows authenticated low-privileged users t |
| CVE-2026-142487 | 9.8 | 2026-12-02 | Joinly 0.3.2 before 0.5.4 contains an unsafe reflection vulnerability in the MCP server that allows unauthenticated netw |
| CVE-2026-142488 | 9.1 | 2026-12-02 | Weborf before 1.8 contains a missing authentication and path traversal vulnerability in the WebDAV copy_move() function  |
| CVE-2026-142489 | 9.8 | 2026-12-02 | Weborf before 1.8 contains a CRLF injection vulnerability in auth_check_request() in auth.c that allows unauthenticated  |
| CVE-2026-142490 | 7.8 | 2026-12-02 | Bagpipes through 1.4.1 contains an eval injection vulnerability in bagpipes/fitting/fit.py and posterior.py that allows  |
| CVE-2026-142491 | 7.8 | 2026-12-02 | eole through 0.6.8 contains an eval injection vulnerability in pydantic configuration validators that allows attackers t |
| CVE-2026-142492 | 7.8 | 2026-12-02 | FCEUX through 2.8.0 contains a heap buffer overflow vulnerability in ApplyIPS() in src/file.cpp that allows attackers to |
| CVE-2026-142502 | 7.1 | 2026-12-02 | libheif 1.16.0 before 1.23.6 contains an out-of-bounds read vulnerability in Op_Any_RGB_to_YCbCr_420_Sharp::convert_colo |
| CVE-2026-76811 | 7.5 | 2026-12-02 | CKAN MCP Server is a tool for querying CKAN open data portals. Prior to version 0.4.110, the sparql_query tool does not  |
| CVE-2026-76812 | 9.3 | 2026-12-02 | CKAN MCP Server is a tool for querying CKAN open data portals. Prior to version 0.4.110, on the project's shipped HTTP d |
| CVE-2026-76813 | 7.5 | 2026-12-02 | CKAN MCP Server is a tool for querying CKAN open data portals. Prior to version 0.4.111, makeCkanRequest fetches upstrea |
| CVE-2026-141547 | 7.0 | 2026-12-02 | PDM is a Python package and dependency manager. From 2.27.0 until 2.29.8, a repository-controlled pdm.toml can override  |
| CVE-2026-142029 | 7.3 | 2026-12-02 | A vulnerability was found in TCL UnionTV R609. Impacted is an unknown function of the file /vendor/etc/tbrowser2/config/ |
| CVE-2026-142440 | 7.5 | 2026-12-02 | A flaw was found in netty-codec-dns. A remote attacker could exploit this vulnerability by sending specially crafted Dom |
| CVE-2026-142443 | 7.5 | 2026-12-02 | A flaw was found in netty-codec-http. A remote, unauthenticated attacker could cause a Denial of Service (DoS) by exhaus |
| CVE-2026-142444 | 7.5 | 2026-12-02 | A flaw was found in Netty's delimiter-based frame decoder. An unauthenticated remote attacker could exploit this vulnera |
| CVE-2026-142445 | 7.5 | 2026-12-02 | A flaw was found in the XmlFrameDecoder component of netty-codec-xml. An unauthenticated remote attacker can exploit thi |
| CVE-2026-142450 | 7.5 | 2026-12-02 | A flaw was found in Netty's HTTP/2 codec (netty-codec-http2). An unauthenticated remote attacker could exploit this vuln |
| CVE-2026-142456 | 8.2 | 2026-12-02 | A flaw was found in netty-codec-haproxy. When processing PROXY v2 header messages containing nested Secure Sockets Layer |
| CVE-2026-18543 | 9.3 | 2026-12-02 | GoAnywhere MFT contains a stored cross-site scripting (XSS) vulnerability in the Recent Web User Logins dashboard gadget |
| CVE-2026-5431 | 8.1 | 2026-12-02 | The Honeywell Experion PKS contains an improper path sanitation. An
attacker could potentially exploit this vulnerabilit |
| CVE-2026-5432 | 8.1 | 2026-12-02 | The Honeywell Experion PKS contains an out-of-bounds read. An
attacker could potentially exploit this vulnerability by m |
| CVE-2026-104375 | 7.1 | 2026-12-02 | The Genesys demo page — deployed publicly at `https://ssagov.github.io/genesys/demo/genesys-demo.html` and linked from t |
| CVE-2026-141517 | 7.8 | 2026-12-02 | Improper resolution of path equivalence in the private state protection of Strands Box before 0.2.0 on macOS might allow |
| CVE-2026-142441 | 7.5 | 2026-12-02 | A flaw was found in netty-handler. When processing IP (Internet Protocol) access control rules, the filter improperly de |
| CVE-2026-136612 | 8.8 | 2026-12-02 | A flaw was found in Kiali. The /api/tracing/check endpoint accepts a caller-supplied tracing configuration, including th |
| CVE-2026-137601 | 8.1 | 2026-12-02 | Improper authentication in the external identity provider (Microsoft Entra ID) sign-in flow in Devolutions Server 2026.3 |
| CVE-2026-138114 | 9.1 | 2026-12-02 | Improper authentication in the login feature in Devolutions Server 2026.3.15.0 and earlier allows an unauthenticated att |
| CVE-2026-140045 | 7.5 | 2026-12-02 | Binalyze AIR contains an endpoint that allows an unauthenticated, remote attacker to obtain an authorization token that  |
| CVE-2026-140049 | 7.8 | 2026-12-02 | Binalyze AIR for Windows creates three log files (AIR.Log.txt, AIR.Process.Log.txt, TACTICAL-Legacy.Log.txt) with a NULL |
| CVE-2026-141353 | 10.0 | 2026-12-02 | NASA Trick Simulation Environment prior to version 25.1.0 enables the  "variable server" function by default with no aut |
| CVE-2026-142134 | 7.8 | 2026-12-02 | Uncontrolled search path element in the workflow linting tools in AWS HealthOmics MCP Server (aws-healthomics-mcp-server |
| CVE-2026-142550 | 7.5 | 2026-12-02 | JWTKit is a Swift library for signing and verifying JSON Web Tokens. Prior to 5.8.0, JWTKeyCollection.verify() in Source |
| CVE-2026-142551 | 8.1 | 2026-12-02 | JWTKit is a Swift library for signing and verifying JSON Web Tokens. From 4.0.0 until 5.8.0, JWTSigner.verify() in Sourc |
| CVE-2026-95800 | 8.1 | 2026-12-02 | A vulnerability in the HPE Networking SSE agent for Windows could allow an unauthenticated remote attacker to execute ar |
| CVE-2026-136858 | 9.1 | 2026-12-02 | In JetBrains TeamCity before 2026.3, 2026.2.3, 2026.1.7 authentication bypass during agent registration allowed takeover |
| CVE-2026-142043 | 7.5 | 2026-12-02 | In JetBrains Ktor before 3.6.2, 3.5.3 information disclosure was possible via servlet web resources |
| CVE-2026-142044 | 7.4 | 2026-12-02 | In JetBrains Ktor before 3.6.2, 3.5.3, 3.4.4 authentication bypass was possible in LDAP authentication |
| CVE-2026-142046 | 8.1 | 2026-12-02 | In JetBrains Ktor before 3.6.2 authentication bypass was possible via nested authentication blocks |
| CVE-2026-142592 | 7.5 | 2026-12-02 | Rack is a modular Ruby web server interface. From 3.0.0 until 3.1.24 and 3.2.9, Rack::Multipart::Parser#tag_multipart_en |
| CVE-2026-142596 | 7.5 | 2026-12-02 | Mongoose is a MongoDB object modeling tool designed to work in an asynchronous environment. From 8.5.0 until 8.24.10 and |
| CVE-2026-135265 | 7.5 | 2026-12-02 | HashiCorp Consul Community Edition and Consul Enterprise up to 2.1.0 are vulnerable to a denial of service in the server |
| CVE-2026-142471 | 7.3 | 2026-12-02 | A vulnerability was identified in faysalridoy Orphanage-Management-System. The impacted element is an unknown function o |
| CVE-2026-142472 | 7.3 | 2026-12-02 | A vulnerability was detected in Shenzhen Hugsun Technology OTT OTA Management Platform 2026.11. This impacts an unknown  |
| CVE-2026-142610 | 7.5 | 2026-12-02 | Laravel is a web application framework. Prior to 12.74.0 and 13.44.1, The multiple_of validation rule, and the gt, gte,  |
| CVE-2026-142612 | 7.5 | 2026-12-02 | Laravel is a web application framework. Prior to 13.38.0 and 12.74.0, A specially crafted JSON request of ordinary size  |
| CVE-2026-142473 | 7.3 | 2026-12-03 | A vulnerability has been found in Shenzhen Hugsun Technology HS86Pro14 E1010.667.FE. Affected by this vulnerability is t |
| CVE-2026-142474 | 7.3 | 2026-12-03 | A vulnerability was found in Shenzhen Hugsun Technology HS86Pro14 E1010.667.FE. Affected by this issue is some unknown f |
| CVE-2026-142475 | 9.9 | 2026-12-03 | A vulnerability was determined in Shenzhen Hugsun Technology HS86Pro14 E1010.667.FE. This affects an unknown part of the |
| CVE-2026-142476 | 7.3 | 2026-12-03 | A vulnerability has been found in Webkul Bagisto up to 2.4.10. The impacted element is the function prepareForCart of th |
| CVE-2026-142691 | 8.1 | 2026-12-03 | Dolibarr ERP CRM 8.0.0 through 24.0.4 contains an authentication bypass and path traversal vulnerability in htdocs/dav/f |
| CVE-2026-142692 | 7.5 | 2026-12-03 | pound 4.17 before 4.24 contains an integer underflow vulnerability in the list-valued header parser in src/http.c that a |
| CVE-2026-142693 | 8.6 | 2026-12-03 | walt.id Wallet API v2 before 1.2.1 contains an unauthenticated server-side request forgery vulnerability in the resolve- |
| CVE-2025-15660 | 9.6 | 2026-12-03 | A use of cryptographically weak pseudo-random number generator (PRNG) in the redis of Synology MailPlus Server before 4. |
| CVE-2026-118955 | 8.1 | 2026-12-03 | IBM AIX 7.2, and 7.3 and VIOS 4.1 could allow a remote attacker under certain conditions to execute arbitrary commands d |
| CVE-2026-119106 | 9.8 | 2026-12-03 | IBM AIX 7.2, and 7.3 and VIOS 4.1 could allow a remote attacker to execute arbitrary code due to a heap-based buffer ove |
| CVE-2026-121834 | 7.8 | 2026-12-03 | IBM AIX 7.2, and 7.3 and VIOS 4.1 could allow a local attacker to execute arbitrary commands due to improper neutralizat |
| CVE-2026-121835 | 9.8 | 2026-12-03 | IBM AIX 7.2, and 7.3 and VIOS 4.1 could allow a remote attacker to execute arbitrary commands due to improper neutraliza |
| CVE-2026-126923 | 8.1 | 2026-12-03 | IBM AIX 7.2, and 7.3 and VIOS 4.1 NIM could allow a remote authenticated attacker to bypass security restrictions due to |
| CVE-2026-126924 | 8.8 | 2026-12-03 | IBM AIX 7.2, and 7.3 and VIOS 4.1 NIM could allow an authenticated attacker to execute valid NIM commands against other  |
| CVE-2026-126931 | 7.4 | 2026-12-03 | IBM AIX 7.2, and 7.3 and VIOS 4.1 could allow a local attacker to gain elevated privileges or cause a denial of service  |
| CVE-2026-127176 | 7.8 | 2026-12-03 | IBM PowerVM VIOS 4.1 could allow a local authorized user to escalate their privileges due an uncontrolled search path fl |
| CVE-2026-129270 | 7.8 | 2026-12-03 | IBM Db2 for Linux, UNIX and Windows (including Db2 Connect Server) 11.5.0 through 11.5.9, and 12.1.0 through 12.1.5 coul |
| CVE-2026-131585 | 8.1 | 2026-12-03 | IBM AIX 7.2, and 7.3 and VIOS 4.1 NIM could allow an unauthenticated attacker under certain conditions to impersonate th |
| CVE-2026-138178 | 7.8 | 2026-12-03 | IBM AIX 7.2, and 7.3 and VIOS 4.1 could allow a local attacker to execute arbitrary code due to improper neutralization  |
| CVE-2026-138179 | 7.8 | 2026-12-03 | IBM AIX 7.2, and 7.3 and VIOS 4.1 could allow a local attacker to execute arbitrary code with elevated privileges due to |
| CVE-2026-13136 | 10.0 | 2026-12-03 | An incorrect authorization in the remote service of Synology MailPlus Server before 4.0.1-21663 and 4.0.1-31663 allows r |
| CVE-2026-142524 | 7.3 | 2026-12-03 | A weakness has been identified in Dipali-Patil-11 Orphanage_Management_System_Php. The affected element is an unknown fu |
| CVE-2026-142526 | 7.3 | 2026-12-03 | A flaw has been found in livealvi Car-Rental-Service-Php-Project up to 4748996172b6546e5e6922b40c64538dff04255a. This vu |
| CVE-2026-142780 | 7.5 | 2026-12-03 | Simple Donation For Woo Lite before 1.0.1 contains a business logic vulnerability that allows unauthenticated attackers  |
| CVE-2026-75119 | 9.8 | 2026-12-03 | IBM iDb2 Mirror for i 7.4, 7.5, and 7.6 could allow a remote attacker to execute arbitrary CL commands due to improper a |
| CVE-2026-115549 | 7.5 | 2026-12-03 | IBM Langflow OSS 1.0.0 through 1.13.0 could allow a remote attacker to obtain sensitive information due to improper inpu |
| CVE-2026-115550 | 9.9 | 2026-12-03 | IBM Langflow OSS 1.0.0 through 1.13.0 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-115555 | 9.9 | 2026-12-03 | IBM Langflow OSS 1.0.0 through 1.13.0 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-119355 | 7.5 | 2026-12-03 | IBM Concert 1.0 through 3.0.1.1 could allow a remote attacker to obtain sensitive information due to the use of weak cry |
| CVE-2026-119356 | 9.1 | 2026-12-03 | IBM Concert 1.0 through 3.0.1.1 could allow a remote attacker to bypass security restrictions due to improper verificati |
| CVE-2026-120068 | 8.1 | 2026-12-03 | IBM Langflow OSS 1.0.0 through 1.13.0 could allow an unauthenticated attacker to execute arbitrary code on the server du |
| CVE-2026-120069 | 8.8 | 2026-12-03 | IBM Langflow OSS 1.0.0 through 1.13.0 could allow a remote authenticated attacker to execute arbitrary code due to an AS |
| CVE-2026-120078 | 7.5 | 2026-12-03 | IBM Langflow OSS 1.0.0 through 1.13.0 could allow a remote authenticated attacker to execute arbitrary code due to an au |
| CVE-2026-120601 | 8.8 | 2026-12-03 | IBM Langflow OSS 1.0.0 through 1.13.0 could allow an authenticated user to execute arbitrary commands with elevated priv |
| CVE-2026-122088 | 8.8 | 2026-12-03 | IBM Langflow OSS 1.0.0 through 1.13.0 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-127065 | 8.8 | 2026-12-03 | IBM Langflow OSS 1.0.0 through 1.13.0 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-127067 | 8.8 | 2026-12-03 | IBM Langflow OSS 1.0.0 through 1.13.0 could allow a remote authenticated attacker to obtain sensitive information, tampe |
| CVE-2026-128867 | 8.8 | 2026-12-03 | IBM Langflow OSS 1.0.0 through 1.13.0 Model Context Protocol (MCP) tool-call interface is intended to let authenticated  |
| CVE-2026-128876 | 8.8 | 2026-12-03 | IBM Langflow OSS 1.0.0 through 1.13.0 Model Context Protocol (MCP) tool-listing interface is intended to advertise saved |
| CVE-2026-128877 | 8.5 | 2026-12-03 | IBM Langflow OSS 1.0.0 through 1.13.0 agentic MCP endpoint uses an internal client to send requests to the server's own  |
| CVE-2026-125618 | 9.8 | 2026-12-03 | IBM Aspera HTTP Gateway 1.4.1 through 2.3.5 could allow an unauthenticated user to execute arbitrary commands with eleva |
| CVE-2026-133442 | 8.8 | 2026-12-03 | Hibernate ORM 7.0.0.Beta2 through 7.2.25.Final, 7.3.0.CR1 through 7.4.16.Final, and 8.0.0.Alpha1 through 8.0.0.CR1 is vu |
| CVE-2026-84107 | 7.1 | 2026-12-03 | IBM Guardium Data Protection 12.2 could allow a local attacker to obtain sensitive information due to cleartext storage  |
| CVE-2026-85027 | 8.8 | 2026-12-03 | IBM InfoSphere Information Server 11.7.0.0 through 11.7.1.6 could allow a remote authenticated attacker to execute arbit |
| CVE-2026-86854 | 8.1 | 2026-12-03 | IBM Process Mining 2.0.0 through 2.2.1 Interim Fix 001 allows authenticated users to execute arbitrary Python code, incl |
| CVE-2026-133950 | 7.5 | 2026-12-03 | The LearnPress – WordPress LMS Plugin for Create and Sell Online Courses plugin for WordPress is vulnerable to PHP Objec |
| CVE-2026-142695 | 7.3 | 2026-12-03 | A vulnerability was found in Textpattern CMS up to 4.9.1. Affected is the function doTxpValidate of the file textpattern |
| CVE-2026-142696 | 7.3 | 2026-12-03 | A vulnerability was determined in Textpattern CMS up to 4.9.1. Affected by this vulnerability is the function file_downl |
| CVE-2026-128098 | 7.2 | 2026-12-03 | The AcyMailing – An Ultimate Newsletter Plugin and Marketing Automation Solution for WordPress plugin for WordPress is v |
| CVE-2026-132623 | 7.2 | 2026-12-03 | The WP Hotel Booking plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'thimpress_hotel_booking_ |
| CVE-2026-137138 | 7.2 | 2026-12-03 | The AutomatorWP – No-Code Workflow Automation, Integration & Webhooks Plugin, now with AI plugin for WordPress is vulner |
| CVE-2026-13660 | 9.6 | 2026-12-03 | A missing authorization vulnerability in Central Management System package in DSM before 3.2.0-1257 allows remote authen |
| CVE-2026-141455 | 9.8 | 2026-12-03 | The WP Event Aggregator: Import Eventbrite events, Meetup events, social events and any iCal Events into Event Calendar  |
| CVE-2026-16549 | 8.8 | 2026-12-03 | A missing authorization vulnerability in Central Management System package in DSM before 2.1.5-0744, 3.1.2-1025, and 3.2 |
| CVE-2026-18919 | 9.9 | 2026-12-03 | An improper neutralization of special elements used in an SQL command vulnerability in Central Management System package |
| CVE-2026-19214 | 9.9 | 2026-12-03 | An improper neutralization of special elements used in an SQL command vulnerability in Central Management System package |
| CVE-2026-19215 | 9.9 | 2026-12-03 | An improper neutralization of special elements used in an SQL command vulnerability in Central Management System package |
| CVE-2026-19216 | 9.9 | 2026-12-03 | An improper neutralization of special elements used in an SQL command vulnerability in Central Management System package |
| CVE-2026-19689 | 8.7 | 2026-12-03 | An improper limitation of a pathname to a restricted directory vulnerability in Central Management System package in DSM |
| CVE-2026-19690 | 8.2 | 2026-12-03 | An incorrect authorization vulnerability in Central Management System package in DSM before 2.1.5-0744, 3.1.2-1025, and  |
| CVE-2026-142708 | 9.1 | 2026-12-03 | A flaw has been found in TRENDnet TEW-821DAP 1.12B01. The affected element is the function icp_upload_img of the file /i |
| CVE-2026-142709 | 9.1 | 2026-12-03 | A vulnerability has been found in TRENDnet TEW-821DAP 1.12B01. The impacted element is an unknown function of the file / |
| CVE-2026-142710 | 7.5 | 2026-12-03 | A vulnerability was found in TRENDnet TEW-821DAP 1.12B01. This affects the function do_setkey_from_pd of the file /secma |
| CVE-2026-41866 | 8.8 | 2026-12-03 | Symlink entries in a ZIP archive were created by archive.unzip without validating that their targets stayed inside the e |
| CVE-2026-41867 | 8.8 | 2026-12-03 | clean_path() normalized paths before resolving symlinks, which let a symlink survive and bypass the directory boundary c |
| CVE-2026-47796 | 7.2 | 2026-12-03 | network.get_route, network.get_bufsize, and network.mod_bufsize built shell commands by interpolating user-supplied argu |
| CVE-2026-47797 | 7.2 | 2026-12-03 | rpm_lowpkg.diff interpolated the package_path and path parameters directly into a shell command without sanitization. An |
| CVE-2026-47798 | 8.8 | 2026-12-03 | The eauth token directory was created world-listable (mode 0755). Each token file is named with the bearer token value,  |
| CVE-2026-47799 | 7.2 | 2026-12-03 | salt.utils.path.join normalized path components but did not verify that the joined path stayed within the intended root, |
| CVE-2026-47804 | 8.8 | 2026-12-03 | peer_run validated only the minion identity and function name. It did not restrict the arguments passed to the runner, a |
| CVE-2026-47805 | 8.8 | 2026-12-03 | The cache runner functions (store, fetch, list, flush) accepted caller-supplied bank and cachedir parameters with no pat |
| CVE-2026-47806 | 7.5 | 2026-12-03 | The runner_check and wheel_check call sites in the master passed only keyword arguments to the ACL check, so positional- |
| CVE-2026-47808 | 8.1 | 2026-12-03 | wheel.key.gen_keys accepted a caller-supplied keydir with no validation that the resulting path stayed within the master |
| CVE-2026-47810 | 8.8 | 2026-12-03 | The CherryPy REST API reflected the request Origin header in Access-Control-Allow-Origin while also allowing credentials |
| CVE-2026-47811 | 8.8 | 2026-12-03 | The salt-ssh option filter that blocks ProxyCommand used a case-sensitive check, but OpenSSH treats option names case-in |
| CVE-2026-47815 | 8.8 | 2026-12-03 | When SSDP master discovery is enabled, a minion accepted the first responder on the local network as its master without  |
| CVE-2026-47817 | 8.8 | 2026-12-03 | queue.insert_runner did not record who queued a job, and queue.process_runner ran queued jobs without checking the origi |
| CVE-2026-47820 | 7.5 | 2026-12-03 | The Salt TCP transport created a msgpack unpacker with no size limits before any authentication took place. An unauthent |
| CVE-2026-47824 | 8.1 | 2026-12-03 | The auth.del_token runner joined the token directory with a caller-supplied token value without validating that the resu |
| CVE-2026-47854 | 7.8 | 2026-12-03 | ssh.set_auth_key followed symlinks when writing a user's authorized_keys file and then changed ownership of the target.  |
| CVE-2026-47855 | 7.8 | 2026-12-03 | On Windows the minion uses TCP loopback for its local event bus, and any local process could connect and inject events w |
| CVE-2026-59325 | 8.1 | 2026-12-03 | pkg.installed and pkg.install skipped GPG signature verification for packages installed with the sources parameter on RP |
| CVE-2026-59384 | 8.8 | 2026-12-03 | During parallel state execution, the state compiler pickled the __context__ dictionary without validation. Objects with  |
| CVE-2026-60047 | 7.2 | 2026-12-03 | A high privileged remote attacker can perform a code injection in the devices backend CTM proxy parameter leading to cod |
| CVE-2026-60048 | 7.2 | 2026-12-03 | A high privileged remote attacker, that got a shell on the mbCONNECT24/mymbCONNECT24 instance the device is connected to |
| CVE-2026-60051 | 9.8 | 2026-12-03 | An unauthenticated remote attacker can use static login data for the devices MQTT service allowing changing arbitrary de |
| CVE-2026-88253 | 9.8 | 2026-12-03 | Memory Corruption when processing a malformed JPEG image due to a missing bounds check. |
| CVE-2026-88254 | 7.5 | 2026-12-03 | Memory Corruption when processing an H.264 video stream due to an integer overflow. |
| CVE-2026-88768 | 7.1 | 2026-12-03 | Information disclosure and Denial of Service when a local application binds to the exported VsimService interface due to |
| CVE-2026-92350 | 7.5 | 2026-12-03 | Transient DOS when processing a malformed sequence of messages after UE registration due to improper input validation. |
| CVE-2026-92351 | 7.5 | 2026-12-03 | Transient DOS when processing a malformed 5G NR RRC message due to improper input validation. |
| CVE-2026-92352 | 7.5 | 2026-12-03 | Transient DOS when processing a malformed 5G NR RRC setup message due to improper input validation. |
| CVE-2026-92353 | 7.5 | 2026-12-03 | Denial of Service when processing an RRC Reconfiguration message with an oversized NAS container due to improper input v |
| CVE-2026-111586 | 7.5 | 2026-12-03 | Improper limitation of a pathname to a restricted directory in the remote file transfer functionality of TeamViewer Full |
| CVE-2026-118469 | 7.5 | 2026-12-03 | A flaw was found in 389 Directory Server. The Virtual List View (VLV) request control's beforeCount field is not validat |
| CVE-2026-125686 | 7.8 | 2026-12-03 | Improper validation of user-supplied pointers and uninitialized output data in the TeamViewer Audio kernel driver (TV_Au |
| CVE-2026-125687 | 7.0 | 2026-12-03 | Improper access control in the local inter-process communication (IPC) interface of the TeamViewer Service (TeamViewer_S |
| CVE-2026-125688 | 8.8 | 2026-12-03 | An out-of-bounds write in the screen-image decoder of TeamViewer Full Client for Linux prior to version 15.84 allows a r |
| CVE-2026-125689 | 8.8 | 2026-12-03 | An out-of-bounds write vulnerability in TeamViewer Full Client prior to version 15.84 has been identified in the viewer- |
| CVE-2026-92373 | 7.5 | 2026-12-03 | Improper access control in the local inter-process communication (IPC) interface of TeamViewer Remote Management Backup  |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-125160 | TYPO3 / TYPO3 CMS | 2026-11-30 | 2026-12-14 | Unknown |
| CVE-2026-61500 | Rejetto / HTTP File Server (HFS) | 2026-11-30 | 2026-12-03 | Unknown |
| CVE-2026-120705 | OSGeo / GeoServer | 2026-11-27 | 2026-11-30 | Unknown |
| CVE-2026-129243 | OSGeo / GeoServer | 2026-11-27 | 2026-11-30 | Unknown |
| CVE-2026-136716 | Drupal / Core | 2026-11-27 | 2026-11-30 | Unknown |

---

*Total entries in CISA KEV catalog: 1810*