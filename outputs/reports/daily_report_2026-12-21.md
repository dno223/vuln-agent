# Vulnerability Intelligence Report

**Date:** 2026-12-21  
**Generated:** 2026-12-21T17:35:26Z  

---

## Executive Summary

Our environment faces significant exposure across 302 high-severity vulnerabilities, with 37 newly added CISA Known Exploited Vulnerabilities (KEVs) confirmed as actively exploited in the wild. Critical findings include a CVSS 9.8 remote code execution flaw in IBM TRIRIGA, authentication bypass issues in WordPress plugins, and arbitrary file read/write vulnerabilities in IBM Sterling and TRIRIGA platforms. Actively exploited KEVs in Acronis Backup and Mitel MiCollab/MiVoice products demand immediate attention. While no monitored CVEs currently overlap with the KEV catalog, the breadth of high-severity findings represents substantial risk to business continuity, data integrity, and regulatory compliance.

---

## Risk Narrative

The current threat landscape reflects a convergence of enterprise platform vulnerabilities and actively exploited third-party software. The CVSS 9.8 IBM TRIRIGA remote code execution flaw poses the highest immediate risk, potentially enabling full system compromise without authentication. IBM Sterling B2B Integrator and File Gateway vulnerabilities threaten sensitive business data and partner integrations. Simultaneously, 37 new KEV additions—spanning Acronis Backup and Mitel communications platforms—confirm active threat actor exploitation, increasing the probability of ransomware deployment or operational disruption. WordPress plugin vulnerabilities expand the attack surface across web-facing properties. Collectively, these findings elevate the risk of data breach, regulatory penalties, and reputational harm if unaddressed promptly.

---

## Prioritized Action Items

1. Immediately patch IBM TRIRIGA Application Platform (CVE-2026-108370, CVSS 9.8) to eliminate the remote unauthenticated code execution risk.
2. Apply emergency patches or mitigations for all Acronis Backup and Mitel MiCollab/MiVoice KEV entries, as these are confirmed actively exploited.
3. Patch IBM TRIRIGA (CVE-2026-107374, CVE-2026-108369) and IBM Sterling B2B Integrator/File Gateway to remediate file access and authentication vulnerabilities.
4. Update all affected WordPress plugins—including miniOrange OTP, WP Time Capsule, and Contact Form 7 Upload—to their latest versions to close authentication and file upload flaws.
5. Conduct a full audit of monitored CVE coverage against the CISA KEV catalog to ensure detection gaps are identified and remediated within 30 days.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-100742 | 8.1 | 2026-12-20 | The miniOrange OTP Login, Verification and SMS Notifications WordPress plugin before 5.5.8 does not require any password |
| CVE-2026-102575 | 8.7 | 2026-12-20 | IBM Sterling B2B Integrator 6.2.1.0 through 6.2.1.3 and 6.2.2.0 through 6.2.2.2, and IBM Sterling File Gateway 6.2.1.0 t |
| CVE-2026-105393 | 7.1 | 2026-12-20 | The Asset CleanUp: Page Speed Booster WordPress plugin before 1.4.0.7 does not escape a user-supplied asset handle befor |
| CVE-2026-105462 | 7.2 | 2026-12-20 | IBM Sterling File Gateway 6.2.1.0 through 6.2.1.2_1 and 6.2.2.0 through 6.2.2.2, and IBM Sterling B2B Integrator 6.2.1.0 |
| CVE-2026-107236 | 8.1 | 2026-12-20 | The Backup and Staging by WP Time Capsule WordPress plugin before 1.22.30 does not prevent unauthenticated access to a r |
| CVE-2026-107374 | 8.8 | 2026-12-20 | IBM TRIRIGA Application Platform 5.0.0 through 5.0.10 could allow a remote authenticated attacker to read and write arbi |
| CVE-2026-107499 | 7.5 | 2026-12-20 | The Drag and Drop Multiple File Upload for Contact Form 7 WordPress plugin before 1.4.2 does not adequately restrict the |
| CVE-2026-108369 | 7.5 | 2026-12-20 | IBM TRIRIGA Application Platform 5.0.0 through 5.0.10 could allow a remote attacker to obtain sensitive information due  |
| CVE-2026-108370 | 9.8 | 2026-12-20 | IBM TRIRIGA Application Platform 5.0.0 through 5.0.10 could allow a remote unauthenticated attacker to execute arbitrary |
| CVE-2026-110027 | 7.1 | 2026-12-20 | The Testimonial Slider WordPress plugin before 1.3.4 does not validate a nonce when importing its settings and does not  |
| CVE-2026-112220 | 7.5 | 2026-12-20 | The Elementor Agent Ready Website Builder WordPress plugin before 4.4.1 does not properly sanitize attacker-controlled d |
| CVE-2026-112229 | 7.1 | 2026-12-20 | The Popup Builder  WordPress plugin before 4.4.7 does not escape a user-supplied value before reflecting it into an HTML |
| CVE-2026-112245 | 7.1 | 2026-12-20 | The All-in-One WP Migration and Backup WordPress plugin before 7.114 does not properly handle serialized data during its |
| CVE-2026-112246 | 7.1 | 2026-12-20 | The All-in-One WP Migration and Backup WordPress plugin before 7.114 does not properly handle serialized data during its |
| CVE-2026-114411 | 7.5 | 2026-12-20 | The ShortPixel Image Optimizer  WordPress plugin before 6.6.2 does not properly escape values when rewriting page output |
| CVE-2026-114428 | 8.1 | 2026-12-20 | The InstaWP Connect  WordPress plugin before 0.1.0.89 does not perform an authorization check before serving its bundled |
| CVE-2026-115234 | 9.8 | 2026-12-20 | The User Forms WordPress plugin before 1.3 does not properly restrict which account data can be set during its unauthent |
| CVE-2026-115238 | 9.8 | 2026-12-20 | The WP Roster WordPress plugin before 2.35 does not perform any authentication, capability, or ownership check in a func |
| CVE-2026-115239 | 8.2 | 2026-12-20 | The WP Roster WordPress plugin before 2.35 does not perform capability, nonce, or ownership checks on one of its member- |
| CVE-2026-115258 | 10.0 | 2026-12-20 | The Chat AI with Dispatcher WordPress plugin before 2.3 does not properly validate a user-supplied file path before dele |
| CVE-2026-115344 | 7.5 | 2026-12-20 | The JetBackup  WordPress plugin before 3.1.25.1.5 does not prevent serialized input from being decoded into live HTML du |
| CVE-2026-116024 | 7.1 | 2026-12-20 | StorageGRID (formerly StorageGRID Webscale) versions 11.9 and higher are susceptible to a vulnerability which when succe |
| CVE-2026-116498 | 7.5 | 2026-12-20 | The Popup Builder  WordPress plugin before 4.4.8 does not properly sanitize and escape a popup shortcode attribute befor |
| CVE-2026-118130 | 8.1 | 2026-12-20 | The Gravity Forms plugin for WordPress is vulnerable to Arbitrary File Upload in all versions up to, and including, 3.2. |
| CVE-2026-121487 | 7.1 | 2026-12-20 | The Ninja Job Board WordPress plugin before 2.0.0 does not have CSRF checks in its administrative actions, which could a |
| CVE-2026-121488 | 8.8 | 2026-12-20 | The Ninja Job Board WordPress plugin before 2.0.0 does not validate that file names submitted with an application belong |
| CVE-2026-121490 | 8.8 | 2026-12-20 | The Ninja Job Board WordPress plugin before 2.0.0 does not sanitise and escape job application field values before stori |
| CVE-2026-121634 | 7.5 | 2026-12-20 | The Send PDF for Contact Form 7 WordPress plugin before 1.0.3.12 does not sanitise a value submitted with Contact Form 7 |
| CVE-2026-121859 | 7.5 | 2026-12-20 | The Event Tickets with Ticket Scanner WordPress plugin before 3.5.0 does not sanitise and escape per-ticket attendee det |
| CVE-2026-121867 | 7.5 | 2026-12-20 | The GIGA Slider WordPress plugin before 1.0.1 does not check authorization on, sanitise, or escape the video slide thumb |
| CVE-2026-123048 | 8.8 | 2026-12-20 | The Webcake  WordPress plugin before 1.3 does not properly restrict access to one of its page-management endpoints, rely |
| CVE-2026-124640 | 8.1 | 2026-12-20 | The Backup and Staging by WP Time Capsule WordPress plugin before 1.22.30 does not escape the database connection detail |
| CVE-2026-125928 | 7.1 | 2026-12-20 | A flaw was found in the legacy v1 API of Red Hat Quay. Image identifiers supplied in a request body are resolved to a ma |
| CVE-2026-125929 | 7.3 | 2026-12-20 | A flaw was found in the upstream proxy of Red Hat Quay. When proxy cache is enabled, the proxy forwards the browsing use |
| CVE-2026-125930 | 8.1 | 2026-12-20 | A flaw was found in the legacy v1 API of Red Hat Quay. A signed grant issued by the v1 API carries the full rights of th |
| CVE-2026-125931 | 8.1 | 2026-12-20 | A flaw was found in Red Hat Quay. The OAuth application authorization endpoint does not compare the scope requested for  |
| CVE-2026-125962 | 7.3 | 2026-12-20 | A flaw was found in the OAuth consent page of Red Hat Quay. Application names are rendered into a page that bootstraps A |
| CVE-2026-127001 | 8.6 | 2026-12-20 | The Court Reservation  WordPress plugin before 1.12.5 does not properly sanitize and escape a parameter before using it  |
| CVE-2026-127049 | 8.6 | 2026-12-20 | The Library Viewer WordPress plugin before 3.3.2 does not prevent path traversal in its front-end file viewer, allowing  |
| CVE-2026-127465 | 9.8 | 2026-12-20 | Vulnerability in the OpenGrok product of Oracle Open Source Projects.   The supported version that is affected is 1.15.0 |
| CVE-2026-127503 | 7.5 | 2026-12-20 | Vulnerability in the OpenGrok product of Oracle Open Source Projects.  Supported versions that are affected are 1.3.9 -  |
| CVE-2026-127586 | 8.8 | 2026-12-20 | Vulnerability in the Oracle OCI CLI product of Oracle Open Source Projects.   The supported version that is affected is  |
| CVE-2026-128900 | 9.8 | 2026-12-20 | The Photo & Video Reviews for WooCommerce — PVR Media Reviews WordPress plugin before 1.3.8 does not properly validate t |
| CVE-2026-129439 | 8.1 | 2026-12-20 | The WP SAML Auth WordPress plugin before 2.3.5 does not ensure the signature validated on a SAML response covers the ele |
| CVE-2026-132076 | 7.2 | 2026-12-20 | The JetHost Total Care  WordPress plugin before 2.5.2 does not properly sanitise and escape some of its settings before  |
| CVE-2026-135447 | 7.5 | 2026-12-20 | The AJAX Auth  WordPress plugin before 4.6.2 does not limit, throttle or invalidate failed attempts at its emailed two-f |
| CVE-2026-135448 | 7.5 | 2026-12-20 | The AJAX Auth  WordPress plugin before 4.6.2 does not require the pending second factor to be completed before letting t |
| CVE-2026-136709 | 7.2 | 2026-12-20 | The Ajax Load More  WordPress plugin before 8.0.3 does not restrict the saving of repeater templates, which are written  |
| CVE-2026-144019 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Jonas Donation Pla |
| CVE-2026-144120 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in tychesoftwares Pro |
| CVE-2026-147316 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Media WP Rocket |
| CVE-2026-148735 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Tribulant Software |
| CVE-2026-150035 | 9.9 | 2026-12-20 | A security issue was discovered in Cluster API Provider Azure (CAPZ) where AzureClusterIdentity.spec.allowedNamespaces w |
| CVE-2026-150378 | 7.4 | 2026-12-20 | WsgiDAV is a generic and extendable WebDAV server based on WSGI. In versions up to and including 4.3.5, share routing se |
| CVE-2026-150628 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in HitPay Payment Sol |
| CVE-2026-150906 | 8.8 | 2026-12-20 | Cross-Site Request Forgery (CSRF) vulnerability in Vidish Category Discount Woocommerce woo-product-category-discount al |
| CVE-2026-150926 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WPTasty Business D |
| CVE-2026-150972 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Saeed MC Woocommer |
| CVE-2026-152126 | 7.5 | 2026-12-20 | Ryot is a self-hosted personal tracking application. In versions up to and including 10.5.0, the GraphQL operations pres |
| CVE-2026-152127 | 8.8 | 2026-12-20 | Wallos is an open-source, self-hostable personal subscription tracker. Prior to 5.8.2, enabling OIDC and the “Disable pa |
| CVE-2026-152128 | 8.1 | 2026-12-20 | django-helpdesk is a Django application for managing help desk tickets. In versions up to and including 2.4.0, when per- |
| CVE-2026-152347 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Tribulant Software |
| CVE-2026-152352 | 8.8 | 2026-12-20 | Cross-Site Request Forgery (CSRF) vulnerability in WPCreatix Media Sweep – WordPress Media Cleaner media-sweep allows Cr |
| CVE-2026-152363 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Graphene Digital P |
| CVE-2026-152368 | 8.8 | 2026-12-20 | Cross-Site Request Forgery (CSRF) vulnerability in Sajid Javed Easy Social Feed easy-facebook-likebox allows Cross Site  |
| CVE-2026-152377 | 8.8 | 2026-12-20 | Cross-Site Request Forgery (CSRF) vulnerability in WPCreatix VidShop vidshop-for-woocommerce allows Cross Site Request F |
| CVE-2026-152378 | 8.8 | 2026-12-20 | Cross-Site Request Forgery (CSRF) vulnerability in WPManageNinja Fluent Connect &#8211; Connect ThriveCart with your Wor |
| CVE-2026-152395 | 8.8 | 2026-12-20 | Cross-Site Request Forgery (CSRF) vulnerability in ThemeGrill Magazine Blocks magazine-blocks allows Cross Site Request  |
| CVE-2026-152399 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in ThemeGrill BlockAr |
| CVE-2026-152407 | 9.3 | 2026-12-20 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in 8theme.com XStore  |
| CVE-2026-152426 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in bPlugins Lottie Pl |
| CVE-2026-152427 | 8.8 | 2026-12-20 | Cross-Site Request Forgery (CSRF) vulnerability in WPManageNinja Best Payments Plugin for WP wp-payment-form allows Cros |
| CVE-2026-152428 | 8.8 | 2026-12-20 | Cross-Site Request Forgery (CSRF) vulnerability in MailerPress Team MailerPress mailerpress allows Cross Site Request Fo |
| CVE-2026-152429 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Liquid Web, LLC Or |
| CVE-2026-152430 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in mihdan Mihdan: No  |
| CVE-2026-152454 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in 10Web Form Maker b |
| CVE-2026-152457 | 8.8 | 2026-12-20 | Deserialization of Untrusted Data vulnerability in WebberZone WZ Followed Posts - Display what visitors are reading wher |
| CVE-2026-152460 | 7.1 | 2026-12-20 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Jeff Starr User Su |
| CVE-2026-152464 | 8.8 | 2026-12-20 | Cross-Site Request Forgery (CSRF) vulnerability in Iqonic Design KiviCare kivicare-clinic-management-system allows Cross |
| CVE-2026-152498 | 8.5 | 2026-12-20 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in PublishPress Publi |
| CVE-2026-153059 | 9.6 | 2026-12-20 | A security issue was discovered in Cluster API Provider Azure (CAPZ) versions 1.18.0 and later where setting AzureCluste |
| CVE-2026-153060 | 9.9 | 2026-12-20 | A security issue was discovered in Cluster API Provider Azure (CAPZ) where the namespace field of AzureClusterIdentity.s |
| CVE-2026-153061 | 8.5 | 2026-12-20 | Two flaws were discovered in Cluster API Provider Azure (CAPZ) versions 1.19.0 and later affecting AzureClusterIdentity  |
| CVE-2026-155382 | 9.8 | 2026-12-20 | Tapflow is a self-hosted platform for streaming iOS and Android simulators. In versions up to and including 0.26.1, the  |
| CVE-2026-155384 | 7.5 | 2026-12-20 | Tapflow is a self-hosted platform for streaming iOS and Android simulators. In versions before 0.27.1, the relay accepts |
| CVE-2026-155441 | 9.9 | 2026-12-20 | In MIT krb5 (aka Kerberos 5) 1.22.4, an authenticated attacker can cause kadmind to free an invalid pointer during a pas |
| CVE-2026-155513 | 8.8 | 2026-12-20 | Local privilege escalation due to missing authorization. The following products are affected: Acronis Backup plugin for  |
| CVE-2026-155718 | 8.0 | 2026-12-20 | A vulnerability in HPE Integrated Lights-Out 7 (iLO 7)
Firmware Update Manager (FUM) may allow an authenticated privileg |
| CVE-2026-155756 | 9.8 | 2026-12-20 | A condition in the R1Soft Server Backup and Continuity Backup Manager agent authentication process involving predictable |
| CVE-2026-155963 | 7.3 | 2026-12-20 | A vulnerability was identified in DataLinkDC dinky up to 1.2.5. This issue affects the function onOpen of the file SqlGa |
| CVE-2026-155966 | 9.1 | 2026-12-20 | A security vulnerability has been detected in DrayTek Vigor2960 up to 1.5.1.6. The impacted element is the function set_ |
| CVE-2026-155967 | 9.1 | 2026-12-20 | A vulnerability was detected in DrayTek Vigor2960 1.5.1.6. This affects the function delete_map_profile of the file main |
| CVE-2026-155968 | 9.1 | 2026-12-20 | A flaw has been found in DrayTek Vigor2960 1.5.1.6. This impacts the function delete_wlan_profile of the file mainfuncti |
| CVE-2026-155969 | 9.9 | 2026-12-20 | A vulnerability has been found in DrayTek Vigor2960 1.5.1.6. Affected is the function setSWMOption of the file /cgi-bin/ |
| CVE-2026-155970 | 9.9 | 2026-12-20 | A vulnerability was found in MitraStar GPT-2741GNAC ES_g8.10_110WVI0b47. Affected by this vulnerability is an unknown fu |
| CVE-2026-155971 | 7.5 | 2026-12-20 | A vulnerability was determined in EIPStackGroup OpENer 2.1.0/2.2.0/2.2.1/2.3. Affected by this issue is the function Clo |
| CVE-2026-155979 | 7.3 | 2026-12-20 | A vulnerability was found in open-hand hzero up to 1.5.6. This impacts the function renderView of the file hzero-service |
| CVE-2026-155980 | 10.0 | 2026-12-20 | A vulnerability was determined in TRENDnet TEW-921DAP 2.13B02/2.18B03. Affected is the function handle_request of the fi |
| CVE-2026-155981 | 10.0 | 2026-12-20 | A vulnerability was identified in TRENDnet TEW-921DAP up to 2.13B02. Affected by this vulnerability is the function down |
| CVE-2026-155982 | 7.3 | 2026-12-20 | A security flaw has been discovered in TRENDnet TEW-921DAP 2.13B02/2.18B03. Affected by this issue is the function do_pu |
| CVE-2026-155983 | 10.0 | 2026-12-20 | A weakness has been identified in TRENDnet TEW-921DAP up to 2.18B03. This affects the function cloud_user_list_add of th |
| CVE-2026-155984 | 10.0 | 2026-12-20 | A security vulnerability has been detected in TRENDnet TEW-921DAP 2.18B03. This vulnerability affects unknown code of th |
| CVE-2026-155985 | 7.3 | 2026-12-20 | A vulnerability was detected in Siping Jiuzhou Yitong Technology CmsEasy 7.7.7/7.7.8.0. This issue affects the function  |
| CVE-2026-155988 | 9.9 | 2026-12-20 | A vulnerability was determined in Linksys MR6350 1.1.3.216612/1.1.3.216943. This affects an unknown function of the file |
| CVE-2026-155989 | 10.0 | 2026-12-20 | A vulnerability was identified in Linksys MR6350 1.1.3.216612/1.1.3.216943. This impacts an unknown function of the file |
| CVE-2026-155990 | 9.1 | 2026-12-20 | A security flaw has been discovered in Linksys MR6350 1.1.3.216943. Affected is the function BTRequestGetSmartConnectSta |
| CVE-2026-155991 | 10.0 | 2026-12-20 | A weakness has been identified in Linksys MR6350 up to 1.1.3.216943. Affected by this vulnerability is the function veri |
| CVE-2026-155992 | 7.3 | 2026-12-20 | A security vulnerability has been detected in Linksys MR6350 1.1.3.216943. Affected by this issue is some unknown functi |
| CVE-2026-155993 | 7.3 | 2026-12-20 | A vulnerability was detected in ExpressLRS ExpressLRS-Configurator up to 1.8.3. This affects the function build of the f |
| CVE-2026-155996 | 7.3 | 2026-12-20 | A vulnerability was found in ExpressLRS ExpressLRS-Configurator 1.8.3. Impacted is the function connectToSerialDevice of |
| CVE-2026-156004 | 8.8 | 2026-12-20 | PinePods before 0.9.3 contains an improper authentication vulnerability in the OIDC login callback in rust-api/src/handl |
| CVE-2026-156006 | 7.5 | 2026-12-20 | openGraphScraper through 6.14.1 contains an allocation of resources without limits vulnerability in requestAndResultsFor |
| CVE-2026-156008 | 8.8 | 2026-12-20 | Dolibarr ERP CRM through 24.0.4 contains a code injection vulnerability in the updatesource and updatecontent actions of |
| CVE-2026-156009 | 8.1 | 2026-12-20 | Dolibarr ERP CRM through 24.0.4 contains a missing authorization vulnerability in htdocs/dav/fileserver.php that lets in |
| CVE-2026-156010 | 7.2 | 2026-12-20 | Daptin before 0.13.76 contains an SQL injection vulnerability in the world remove_column action that allows administrati |
| CVE-2026-156015 | 9.1 | 2026-12-20 | Wallos before 5.11.3 contains an information disclosure vulnerability that allows unauthenticated attackers to download  |
| CVE-2026-156016 | 8.8 | 2026-12-20 | rConfig Core 8.0.0 before 8.3.6 contains a missing authorization vulnerability in the PATCH /api/settings/email/{id} end |
| CVE-2026-156017 | 8.8 | 2026-12-20 | rConfig Core 8.2.4 before 8.3.6 contains a CRLF injection vulnerability in the PUT /api/settings/timezone/{id} endpoint  |
| CVE-2026-156018 | 8.8 | 2026-12-20 | rConfig Core 8.0.0 before 8.3.6 and Pro 8.0.0 before 8.5.1 contain a password reset poisoning vulnerability because Forg |
| CVE-2026-156020 | 8.3 | 2026-12-20 | Birkly CMS before 0.0.3 contains an incorrect authorization vulnerability in the MCP cms_admin_action tool that lets rea |
| CVE-2026-156022 | 7.6 | 2026-12-20 | Mission Control before 2.4.1 contains an authorization bypass vulnerability that allows operator-scoped agent API keys t |
| CVE-2026-156024 | 7.5 | 2026-12-20 | svgpath before 2.7.3 contains a regular expression denial of service vulnerability in the CMD_SPLIT_RE pattern of lib/tr |
| CVE-2026-156025 | 7.2 | 2026-12-20 | Portabase 1.33.0 before 1.38.0 contains a privilege escalation vulnerability in the enforceRoleHierarchy() guard that ch |
| CVE-2026-156026 | 7.7 | 2026-12-20 | Portabase before 1.38.0 contains an information disclosure vulnerability in createAgentAction that allows authenticated  |
| CVE-2026-156038 | 8.2 | 2026-12-20 | The TSMF dynamic virtual channel in the FreeRDP client before 3.34.0 has a use-after-free because tsmf_on_close stops on |
| CVE-2026-156043 | 9.3 | 2026-12-20 | AVideo before 29.11.0 contains a cross-site scripting vulnerability where socket-callback escaping sanitizers fail to ha |
| CVE-2026-156044 | 9.3 | 2026-12-20 | AVideo before 29.11.0 contains a cross-site scripting vulnerability where anonymous socket clients relay forged socketLi |
| CVE-2026-156054 | 8.7 | 2026-12-20 | WWBN AVideo before 29.11.0 contains a stored cross-site scripting vulnerability in the Live plugin restream-logs admin v |
| CVE-2026-156059 | 7.5 | 2026-12-20 | Parse Server from 9.12.0-alpha.9 before 9.12.0-alpha.10 contains an inefficient algorithmic complexity flaw in query con |
| CVE-2026-156062 | 7.5 | 2026-12-20 | Craft CMS from 5.0.0 before 5.12.0 contains an improper authorization vulnerability that allows unauthenticated attacker |
| CVE-2026-156078 | 7.1 | 2026-12-20 | SiYuan before 3.9.0 contains a stored cross-site scripting vulnerability that allows attackers to inject HTML by embeddi |
| CVE-2026-156079 | 8.8 | 2026-12-20 | SiYuan before 3.9.0 contains a stored cross-site scripting vulnerability that allows attackers to inject HTML by embeddi |
| CVE-2026-156080 | 8.6 | 2026-12-20 | SiYuan before 3.9.0 contains a stored cross-site scripting vulnerability that allows attackers to inject HTML through nu |
| CVE-2026-156091 | 7.5 | 2026-12-20 | Grav API plugin before 1.1.31 contains a privilege escalation vulnerability that allows non-super-admin user managers to |
| CVE-2026-156092 | 8.0 | 2026-12-20 | OpenRemote or-dashboard-builder before 1.35.1, as used in OpenRemote Manager, renders the dashboard screenPresets displa |
| CVE-2026-156094 | 8.1 | 2026-12-20 | JupyterLab 3.0.0 before 4.6.7 and 4.7.0 pre-releases before 4.7.0rc0, and Jupyter Notebook 7.0.0 before 7.6.6, contain a |
| CVE-2026-156098 | 8.1 | 2026-12-20 | JupyterLab 4.0.0a25 before 4.6.7 and 4.7.0a0 before 4.7.0b3, and Jupyter Notebook 7.0.0 before 7.6.6 and 7.7.0a0 before  |
| CVE-2026-156100 | 8.1 | 2026-12-20 | The Settings Editor import in JupyterLab 4.4.0 before 4.6.7 and 4.7.0 pre-releases before 4.7.0rc0, and in Notebook 7.4. |
| CVE-2026-156101 | 8.1 | 2026-12-20 | JupyterLab 4.5.7 before 4.6.7 and 4.7.0a0 before 4.7.0rc0, as bundled in Notebook 7, skips the "Run Command?" prompt for |
| CVE-2026-156102 | 8.1 | 2026-12-20 | JupyterLab 0.25.0 before 4.6.7 and 4.7.0a0 before 4.7.0rc0, and Jupyter Notebook 7.0.0 before 7.6.6 and 7.7.0a0 before 7 |
| CVE-2026-156103 | 8.1 | 2026-12-20 | JupyterLab 0.24.0 before 4.6.7 and 4.7.0a0 before 4.7.0rc0, and Jupyter Notebook 7.0.0 before 7.6.6 and 7.7.0a0 before 7 |
| CVE-2026-156109 | 8.3 | 2026-12-20 | OpenTofu before 1.12.13 and 1.13.0 before 1.13.11 does not enforce the configured bastion_host_key in its SSH communicat |
| CVE-2026-156111 | 8.1 | 2026-12-20 | http4k-format-fory from 6.58.0.0 before 6.65.0.0-ee contains an insecure deserialization vulnerability because its stand |
| CVE-2026-156112 | 9.3 | 2026-12-20 | ToolJet before 4.0.6-LTS contains a server-side request forgery denylist bypass in validateUrlForSSRF that allows attack |
| CVE-2026-156125 | 9.8 | 2026-12-20 | Grokability Snipe-IT before 8.8.1 contains an authentication bypass vulnerability in LoginController::loginViaRemoteUser |
| CVE-2026-156127 | 7.6 | 2026-12-20 | Snipe-IT before 8.8.1 contains an unrestricted file upload vulnerability that allows authenticated users with asset-audi |
| CVE-2026-156138 | 7.6 | 2026-12-20 | Snipe-IT before 8.8.1 contains a race condition vulnerability in POST /api/v1/imports that allows authenticated users wi |
| CVE-2026-156144 | 8.7 | 2026-12-20 | Snipe-IT before 8.8.1 contains a CSS sanitizer bypass vulnerability in show_custom_css() that allows authenticated super |
| CVE-2026-156161 | 8.1 | 2026-12-20 | Coder before 2.29.30, 2.30.0 before 2.34.22, 2.35.0 before 2.37.15, 2.38.0 before 2.38.11, and 2.39.0 before 2.39.5 cont |
| CVE-2026-156171 | 7.5 | 2026-12-20 | Wasmtime before 36.0.24, 37.0.0 before 48.0.11, 49.0.0 before 50.0.4, and 51.0.0 before 51.0.1 has a fuel accounting fla |
| CVE-2026-156175 | 7.5 | 2026-12-20 | Wasmtime before 36.0.24, 37.0.0 before 48.0.11, 49.0.0 before 50.0.4, and 51.0.0 before 51.0.1 lacks Spectre bounds-chec |
| CVE-2026-156181 | 8.8 | 2026-12-20 | BerriAI LiteLLM 1.87.0 before 1.108.25, 1.109.0 before 1.112.2, and 1.113.0.dev1 before 1.113.0rc2 contains a server-sid |
| CVE-2026-156190 | 10.0 | 2026-12-20 | A vulnerability was determined in Symetrix Edge Audio DSP 1.26. This affects an unknown part of the component arc_mix_cg |
| CVE-2026-156191 | 10.0 | 2026-12-20 | A vulnerability was identified in Symetrix Edge Audio DSP 1.26. This vulnerability affects the function IsUserAuthentica |
| CVE-2026-156192 | 10.0 | 2026-12-20 | A security flaw has been discovered in Symetrix Edge Audio DSP 1.26. This issue affects the function IsUserAuthenticated |
| CVE-2026-18088 | 9.3 | 2026-12-20 | IBM Financial Transaction Manager (FTM) 4.0.6.0 - 4.0.6.0 iFix6, 4.0.7.0, 4.0.8.0, 4.0.9.0, 4.0.10.0, and 4.0.11.0 - 4.0 |
| CVE-2026-85461 | 7.5 | 2026-12-20 | A flaw was found in quay-builder where a registration JSON Web Token (JWT), used for authenticating the builder, is logg |
| CVE-2026-85462 | 8.7 | 2026-12-20 | A flaw was found in quay-operator. When the operator is installed in AllNamespaces mode, its permissions are elevated to |
| CVE-2026-85463 | 7.6 | 2026-12-20 | A flaw was found in the quay-operator. A low-privileged user, by creating a QuayRegistry, can manipulate the operator to |
| CVE-2026-85470 | 7.1 | 2026-12-20 | A flaw was found in quay/quay-builder-qemu. The entrypoint script incorrectly enables shell xtrace (`set -x`), which cau |
| CVE-2026-85472 | 8.6 | 2026-12-20 | A flaw was found in Quay. The proxy-cache client and repository mirror worker do not properly validate the WWW-Authentic |
| CVE-2026-85754 | 7.5 | 2026-12-20 | Appcircle Cache Pull downloads cache from Appcircle and extracts files and folders to source locations. Prior to version |
| CVE-2026-85755 | 7.5 | 2026-12-20 | Appcircle Cache Pull downloads cache from Appcircle and extracts files and folders to source locations. Prior to version |
| CVE-2026-86036 | 10.0 | 2026-12-20 | WeeChat (Wee Enhanced Environment for Chat) is a free chat client. In versions 4.3.0 through 4.9.3, WeeChat's relay pass |
| CVE-2026-91974 | 9.8 | 2026-12-20 | xoa-updater before 0.53.0, the Xen Orchestra Appliance update service, lacks authentication on the /api/updater WebSocke |
| CVE-2026-91975 | 8.8 | 2026-12-20 | xoa-updater before 0.53.0 in Xen Orchestra Appliance uses the vm-data/system-account-xoa-password XenStore entry to set  |
| CVE-2026-91976 | 8.1 | 2026-12-20 | Xen Orchestra xo-server-auth-ldap before 0.10.14 contains an authentication bypass vulnerability that allows remote atta |
| CVE-2026-94553 | 7.5 | 2026-12-20 | nfdump is a suite of tools for collecting, processing, and analyzing NetFlow, IPFIX, and sFlow data from network devices |
| CVE-2026-95681 | 7.7 | 2026-12-20 | IBM Sterling B2B Integrator 6.2.1.0 through 6.2.1.3 and 6.2.2.0 through 6.2.2.2, and IBM Sterling File Gateway 6.2.1.0 t |
| CVE-2026-144471 | 9.1 | 2026-12-21 | dcm4che through 5.35.2 contains a path traversal vulnerability in the StoreSCP tool (org.dcm4che3.tool.storescp.StoreSCP |
| CVE-2026-149145 | 8.7 | 2026-12-21 | Velociraptor allows a child org's administrator to impersonate any user in their own org. This allows the child org admi |
| CVE-2026-156142 | 7.5 | 2026-12-21 | Laminar before 0.3.5 contains an incorrect authorization vulnerability that allows unauthenticated attackers to run clie |
| CVE-2026-156183 | 7.5 | 2026-12-21 | pypdf through 7.4.2 contains an allocation without limits vulnerability that allows attackers to exhaust memory by cachi |
| CVE-2026-156184 | 7.5 | 2026-12-21 | Unstract before 0.207.0 uses a default INTERNAL_SERVICE_API_KEY that allows unauthenticated attackers to bypass authenti |
| CVE-2026-156189 | 7.5 | 2026-12-21 | ComfyUI-Manager 2.48.1 before 3.43.2 and 4.0 before 4.4.2 contains a missing authentication vulnerability in share_3rdpa |
| CVE-2026-156193 | 7.5 | 2026-12-21 | A weakness has been identified in Symetrix Edge Audio DSP 1.79. Impacted is the function IsUserAuthenticated of the comp |
| CVE-2026-156196 | 10.0 | 2026-12-21 | A security vulnerability has been detected in TOTOLINK A720R 4.1.5cu.532_B20210610. The affected element is the function |
| CVE-2026-156197 | 9.9 | 2026-12-21 | A vulnerability was detected in TOTOLINK N600R 4.3.0cu.7866_B20220506. The impacted element is the function setDiagnosis |
| CVE-2026-156203 | 7.5 | 2026-12-21 | A flaw has been found in jorisvink kore up to 4.3.0. The affected element is the function worker_unlock of the file src/ |
| CVE-2026-156211 | 10.0 | 2026-12-21 | A vulnerability has been found in TOTOLINK X5000R 9.1.0cu.2350_B20230313/9.1.0cu.2415_B20250515. Affected by this vulner |
| CVE-2026-156212 | 10.0 | 2026-12-21 | A vulnerability was found in TOTOLINK A7100RU up to 7.4cu.2313_B20191024. Affected by this issue is the function setDiag |
| CVE-2026-156215 | 9.9 | 2026-12-21 | A security flaw has been discovered in D-Link DIR-1260 up to 4.5.2. This issue affects the function action_ping/action_t |
| CVE-2026-156216 | 9.9 | 2026-12-21 | A weakness has been identified in D-Link DAP-2310 1.00_o772. Impacted is the function ExeShell of the file /sbin/atp of  |
| CVE-2026-156218 | 9.9 | 2026-12-21 | A vulnerability was detected in Linksys WRT320N 1.0.05.002. The impacted element is the function get_merge_ipaddr of the |
| CVE-2026-156219 | 9.1 | 2026-12-21 | A flaw has been found in Linksys WRT320N 1.0.05.002. This affects the function validate_forward_single of the file apply |
| CVE-2026-156221 | 7.3 | 2026-12-21 | A vulnerability was found in code-projects Shoes Store In PHP 1.0. Affected is the function getInfoById of the file stor |
| CVE-2026-156222 | 7.3 | 2026-12-21 | A security flaw has been discovered in rishirajsinghjhelumi Restaurant-Management-Ordering-System up to 807a43068225b963 |
| CVE-2026-156223 | 7.3 | 2026-12-21 | A weakness has been identified in rishirajsinghjhelumi Restaurant-Management-Ordering-System up to 807a43068225b963758c5 |
| CVE-2026-156225 | 8.4 | 2026-12-21 | A vulnerability was detected in Edimax BR-6208AC up to 1.03. Impacted is the function formPPPoESetup of the file /www/fo |
| CVE-2026-156226 | 10.0 | 2026-12-21 | A flaw has been found in Netis NC63 3.0.0.3327. The affected element is the function FUN_00402f84 of the file netis.cgi. |
| CVE-2026-156232 | 9.8 | 2026-12-21 | A weakness has been identified in TOTOLINK A3700R 6322. Affected by this issue is the function UploadCustomModule of the |
| CVE-2026-156235 | 7.3 | 2026-12-21 | A flaw has been found in Seiko Epson L6490 up to 20261121. This issue affects some unknown processing of the component W |
| CVE-2026-156238 | 9.6 | 2026-12-21 | A vulnerability was found in Linksys Velop LN1100 1.0.9.216616. The affected element is the function Ol_SetSmartConnectS |
| CVE-2026-156239 | 9.1 | 2026-12-21 | A vulnerability was determined in Linksys Velop LN1100 1.0.9.216616. The impacted element is the function BTRequestGetSm |
| CVE-2026-156240 | 9.1 | 2026-12-21 | A vulnerability was identified in Linksys Velop LN1100 1.0.9.216616. This affects the function BTRequestStartSmartConnec |
| CVE-2026-156241 | 9.1 | 2026-12-21 | A security flaw has been discovered in Linksys Velop LN1100 1.0.9.216616. This impacts the function BTRequestGetSmartCon |
| CVE-2026-156242 | 7.3 | 2026-12-21 | A weakness has been identified in GPAC up to 26.07.0. Affected is the function gf_m2ts_decode_ait of the file media_tool |
| CVE-2026-156244 | 7.5 | 2026-12-21 | A vulnerability was detected in TRENDnet TEW-921DAP 2.18B03. Affected by this issue is some unknown functionality of the |
| CVE-2026-156245 | 10.0 | 2026-12-21 | A flaw has been found in TRENDnet TEW-921DAP 2.13B02/2.18B03. This affects an unknown part of the file /www/cgi/ssi of t |
| CVE-2026-156291 | 7.1 | 2026-12-21 | Webclaw 0.4.0 before 0.7.4 contains a permissive cross-origin policy vulnerability in webclaw-server that allows any ori |
| CVE-2026-156298 | 8.6 | 2026-12-21 | Maxun 0.0.28 before 0.1.1 contains a missing authentication vulnerability in browser/server.ts that exposes an unauthent |
| CVE-2026-156301 | 9.8 | 2026-12-21 | HeadlessX before 2.2.0 contains a default credentials vulnerability where its Docker Compose stack exposes PostgreSQL an |
| CVE-2026-156302 | 8.7 | 2026-12-21 | Securo 0.15.0 before 0.19.0 contains a stored cross-site scripting vulnerability because _validate_file in attachment_se |
| CVE-2026-156309 | 7.5 | 2026-12-21 | OPC UA .NET Standard Stack before 1.5.378.210 contains an allocation of resources without limits vulnerability in Sessio |
| CVE-2026-156310 | 8.8 | 2026-12-21 | Hyvor Blogs before 2.0.32 contains a server-side template injection vulnerability that allows authenticated users with P |
| CVE-2026-156316 | 9.8 | 2026-12-21 | Floci 1.5.10 before 2.7.0 contains an improper privilege management vulnerability in CodeBuild emulation that allows una |
| CVE-2026-156317 | 9.8 | 2026-12-21 | Floci 1.5.8 before 2.7.0 contains an external control of file path vulnerability in Lambda hot-reload that allows unauth |
| CVE-2026-156319 | 7.8 | 2026-12-21 | Overwolf for Windows before 0.314.1.1 contains an insufficient verification of data authenticity vulnerability in the Ov |
| CVE-2026-156320 | 7.5 | 2026-12-21 | Portkey AI Gateway 1.8.3 through 1.15.2 contains a missing authentication vulnerability that allows unauthenticated atta |
| CVE-2026-156325 | 8.8 | 2026-12-21 | Hashview through 0.8.2 contains an OS command injection vulnerability that allows authenticated non-administrative users |
| CVE-2026-156392 | 7.0 | 2026-12-21 | FFmpeg 4.2 through 9.1 contains a use-after-free vulnerability in libavfilter/vf_nlmeans_opencl.c, where the CL_RELEASE_ |
| CVE-2026-156398 | 7.0 | 2026-12-21 | FFmpeg 4.3 through 9.1 contains a free of an uninitialized pointer vulnerability in libavfilter/vf_deshake_opencl.c, whe |
| CVE-2026-156401 | 7.0 | 2026-12-21 | FFmpeg 5.1 through 9.1 contains a stack buffer overflow vulnerability in cudachromakey_process_internal() in libavfilter |
| CVE-2026-156402 | 7.0 | 2026-12-21 | FFmpeg 5.1 through 9.1 contains a heap buffer overflow vulnerability in audio_frame() in libavfilter/src_avsynctest.c th |
| CVE-2026-156404 | 7.0 | 2026-12-21 | FFmpeg 5.1 through 9.1 contains a heap buffer overflow vulnerability in config_input() in libavfilter/vf_siti.c that siz |
| CVE-2026-156405 | 7.0 | 2026-12-21 | FFmpeg through 9.1 contains a heap buffer overflow vulnerability in init_segment() in libavfilter/af_afir.c that allocat |
| CVE-2026-156408 | 7.0 | 2026-12-21 | FFmpeg 4.1 through 9.1 contains a heap buffer overflow vulnerability in config_props() in libavfilter/vf_lensfun.c that  |
| CVE-2026-156410 | 7.0 | 2026-12-21 | FFmpeg 5.0 through 9.1 contains a heap buffer overflow vulnerability in filter_frame() in libavfilter/af_asoftclip.c tha |
| CVE-2026-156414 | 7.8 | 2026-12-21 | FFmpeg 5.0 through 9.1 contains a heap out-of-bounds read and write vulnerability in compute_min_row() and compute_max_r |
| CVE-2026-156416 | 7.0 | 2026-12-21 | FFmpeg 5.1 through 9.1 contains a heap out-of-bounds write vulnerability in blurdetect_config_input() in libavfilter/vf_ |
| CVE-2026-156417 | 7.0 | 2026-12-21 | FFmpeg 8.0 through 9.1 contains a heap buffer overflow vulnerability in filter_frame() in libavfilter/af_whisper.c that  |
| CVE-2026-111104 | 7.3 | 2026-12-21 | Unauthenticated path traversal in the Centreon AWIE module allows a remote attacker to read and write files on the serve |
| CVE-2026-111799 | 8.8 | 2026-12-21 | External Control of System or Configuration Setting in the multi-stage query (MSQ) task engine in Apache Druid 37.0.0 th |
| CVE-2026-126043 | 8.8 | 2026-12-21 | SQL injection allowing an authenticated low-privileged user to read the Centreon databases through a blind boolean oracl |
| CVE-2026-127022 | 8.8 | 2026-12-21 | SQL injection allowing an authenticated user to read and modify the Centreon databases |
| CVE-2026-128843 | 8.8 | 2026-12-21 | Stored SQL injection in Centreon Web custom view widget preferences lets an authenticated user with low privileges read  |
| CVE-2026-128844 | 8.8 | 2026-12-21 | Stored SQL injection in the Centreon Web Host Monitoring widget export lets an authenticated user with low privileges re |
| CVE-2026-129145 | 8.1 | 2026-12-21 | SQL injection allowing an unauthenticated attacker who controls a synchronized LDAP group name to execute arbitrary data |
| CVE-2026-134176 | 9.8 | 2026-12-21 | Improper Neutralization of Special Elements used in an Expression Language Statement ('Expression Language Injection') v |
| CVE-2026-134184 | 7.5 | 2026-12-21 | Improper Restriction of XML External Entity Reference vulnerability in Apache Roller 5.1.2 through 6.1.7. The OpenID log |
| CVE-2026-134186 | 7.5 | 2026-12-21 | Inefficient Regular Expression Complexity vulnerability in Apache Roller 5.1.2 through 6.1.7. Comments were checked agai |
| CVE-2026-134187 | 7.4 | 2026-12-21 | Improper Authentication vulnerability in Apache Roller 5.1.2 through 6.1.7. For users who log in through LDAP, Roller st |
| CVE-2026-134626 | 7.5 | 2026-12-21 | Improper Neutralization of Special Elements used in an Expression Language Statement ('Expression Language Injection') v |
| CVE-2026-134743 | 7.5 | 2026-12-21 | Inefficient Regular Expression Complexity vulnerability in Apache Roller 6.1.6 through 6.1.7. When HTML comments were en |
| CVE-2026-135064 | 7.2 | 2026-12-21 | Improper isolation or compartmentalization, Improper neutralization of special elements used in an expression language s |
| CVE-2026-137900 | 7.2 | 2026-12-21 | Improper isolation or compartmentalization vulnerability in Apache Syncope.



The Groovy sandbox used for user-provided |
| CVE-2026-138302 | 8.8 | 2026-12-21 | Improperly controlled modification of object attributes in Apache Roller allows any registered user to change another us |
| CVE-2026-138454 | 8.5 | 2026-12-21 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Pods Framework Pod |
| CVE-2026-148288 | 8.2 | 2026-12-21 | iperf3 before the fix for JSON parameter parsing validates some peer-controlled numeric values as 64-bit integers and th |
| CVE-2026-149407 | 7.2 | 2026-12-21 | Improper isolation or compartmentalization vulnerability in Apache Syncope.

Apache Syncope includes the ConnId CMD conn |
| CVE-2026-150902 | 8.5 | 2026-12-21 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in GeneratePress Gene |
| CVE-2026-152231 | 9.6 | 2026-12-21 | Improper neutralization of special elements used in an expression language statement ('expression language injection') v |
| CVE-2026-152300 | 8.0 | 2026-12-21 | Cross-Site Request Forgery (CSRF) vulnerability in GeneratePress GenerateBlocks generateblocks allows Cross Site Request |
| CVE-2026-152665 | 7.3 | 2026-12-21 | Cross-Site request forgery (CSRF) vulnerability in Apache Syncope.



The OIDCC4UI extension does not verify the OAuth/O |
| CVE-2026-156250 | 7.3 | 2026-12-21 | A vulnerability was found in LobeHub LobeChat up to 1.143.3. This issue affects the function checkAuth of the file src/a |
| CVE-2026-156256 | 10.0 | 2026-12-21 | A vulnerability was detected in Linksys Velop LN1100 1.0.9.216616/1.0.1.213146/1.0.8.216033. Affected is the function su |
| CVE-2026-156281 | 10.0 | 2026-12-21 | A weakness has been identified in TOTOLINK CA3000X-PoE 9.4.0cu.905. This affects an unknown function of the file /usr/sb |
| CVE-2026-156338 | 9.1 | 2026-12-21 | A vulnerability has been found in TOTOLINK A950RG 4.1.2cu.5268_B20221104. This affects the function setPortForwardRules  |
| CVE-2026-156341 | 7.3 | 2026-12-21 | A vulnerability was identified in woider ArticleCMS up to 2b548eecb82e7e902aea445e377c204a9a36dba2. Affected by this vul |
| CVE-2026-156347 | 9.6 | 2026-12-21 | A vulnerability has been found in TOTOLINK A950RG 4.1.2cu.5268_B20221104. The affected element is the function parse_upg |
| CVE-2026-156350 | 7.3 | 2026-12-21 | A vulnerability was identified in TOTOLINK X6000R 9.4.0cu.1360_B20241207. The impacted element is the function getCrpcCo |
| CVE-2026-156441 | 9.1 | 2026-12-21 | Quantum CatDV Server before 10.8.1 does not properly restrict creation of user accounts. A remote attacker can create an |
| CVE-2026-156442 | 7.7 | 2026-12-21 | Quantum CatDV Server before 10.8.1 allows authenticated users to degrade confidentiality and integrity via the network,  |
| CVE-2026-156529 | 7.1 | 2026-12-21 | OpenPanel before 3.38.1 contains an authorization bypass in the enforceAccess tRPC middleware because SuperJSON deserial |
| CVE-2026-156530 | 9.9 | 2026-12-21 | OpenPanel before 3.38.0 contains a sandbox escape vulnerability in the webhook JavaScript template validator that allows |
| CVE-2026-156532 | 9.0 | 2026-12-21 | OpenPanel before 3.16.2 decodes images fetched from caller-supplied URLs in its unauthenticated /misc/og and /misc/favic |
| CVE-2026-156533 | 7.5 | 2026-12-21 | FastAPI Guard (fastapi-guard) 8.1.0 before 8.1.2 contains an uncontrolled resource allocation vulnerability in PureASGIS |
| CVE-2026-156535 | 7.5 | 2026-12-21 | OpenPanel before 3.0.0 contains an authentication bypass in password-protected public share links because the tRPC share |
| CVE-2026-156537 | 9.1 | 2026-12-21 | Guard Core before 3.13.0 contains an authentication bypass vulnerability in the require_auth and api_key_auth decorators |
| CVE-2026-156548 | 8.8 | 2026-12-21 | Nginx UI before 2.9.0 contains a missing authorization vulnerability in the cluster node proxy middleware that allows au |
| CVE-2026-156551 | 7.5 | 2026-12-21 | Excelize 2.11.1 contains a NULL pointer dereference vulnerability in File.GetShapes that allows attackers to crash appli |
| CVE-2026-156554 | 9.8 | 2026-12-21 | Daptin before 0.13.85 contains an authentication bypass vulnerability that allows unauthenticated attackers to impersona |
| CVE-2026-156555 | 8.1 | 2026-12-21 | WGDashboard before 4.3.5 contains a race condition in the auth_req hook that stores API key validation in process-wide D |
| CVE-2026-156558 | 7.1 | 2026-12-21 | TailRemote 2.0.0 before 2.3.0 on Linux contains a missing authentication vulnerability in the loopback control API that  |
| CVE-2026-156561 | 8.8 | 2026-12-21 | EnvKit before 1.0.13 contains an untrusted control sphere vulnerability that allows attackers to execute commands by sup |
| CVE-2026-156565 | 8.2 | 2026-12-21 | GCopy before 3.1.1 contains a stored cross-site scripting vulnerability in the clipboard API that allows unauthenticated |
| CVE-2026-156568 | 8.6 | 2026-12-21 | Automattic node-canvas 4.0.0-rc1 through 4.0.0-rc5 contains a heap-based buffer overflow in the Context2d UTF-16 text bu |
| CVE-2026-156569 | 9.8 | 2026-12-21 | Webmin through 2.680 contains an authentication bypass vulnerability in miniserv's full PAM conversation login that allo |
| CVE-2026-156570 | 9.8 | 2026-12-21 | gpt4free through 9.2.8 contains a missing authentication vulnerability in the POST /mcp JSON-RPC endpoint that allows un |
| CVE-2026-156571 | 7.1 | 2026-12-21 | TeamCP before commit aeb3df9 contains an authorization bypass vulnerability in handleStreamableHttp that allows authenti |
| CVE-2026-156574 | 7.6 | 2026-12-21 | Flowise through 3.1.4 contains a missing authorization vulnerability in the NVIDIA NIM router that allows low-privileged |
| CVE-2026-156577 | 9.8 | 2026-12-21 | Alerta 8.6.0 before 9.1.1 contains a missing authorization vulnerability in the permission decorator that lets unauthent |
| CVE-2026-156578 | 7.5 | 2026-12-21 | css-select 6.0.0 through 7.0.0 contains an inefficient algorithmic complexity vulnerability in descendant combinator mat |
| CVE-2026-19236 | 8.8 | 2026-12-21 | Improper neutralization of special elements used in an SQL command ('SQL injection') vulnerability in Mysoft Dijital Dön |
| CVE-2026-2353 | 7.2 | 2026-12-21 | A flaw was found in the Red Hat Openshift AI (RHOAI). Operators are deployed with overly permissive cluster-wide Role-Ba |
| CVE-2026-85465 | 7.4 | 2026-12-21 | A flaw was found in quay-bridge-operator. The operator unconditionally disables Transport Layer Security (TLS) certifica |
| CVE-2026-111773 | 7.8 | 2026-12-21 | An insecure permissions vulnerability in Apex One (on-premise) could allow a local attacker to write files to a SYSTEM-t |
| CVE-2026-111774 | 7.8 | 2026-12-21 | An DLL search order hijacking vulnerability in Apex One (on-premise) could allow a local attacker to execute arbitrary c |
| CVE-2026-111775 | 7.8 | 2026-12-21 | An OPIC interface access vulnerability in Apex One (on-premise) could allow a local attacker to trigger SYSTEM-level pro |
| CVE-2026-111777 | 7.8 | 2026-12-21 | An uncontrolled search path element in Apex One (on-premise) could allow a local attacker to escalate privileges on affe |
| CVE-2026-111778 | 7.8 | 2026-12-21 | A COM hijacking vulnerability Apex One/SEP agent could allow a local attacker to escalate privileges on affected install |
| CVE-2026-111779 | 7.8 | 2026-12-21 | An origin validation vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges on affe |
| CVE-2026-111780 | 7.8 | 2026-12-21 | An origin validation vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges on affe |
| CVE-2026-111781 | 7.8 | 2026-12-21 | An origin validation vulnerability in the Apex One agent could allow a local attacker to escalate privileges on affected |
| CVE-2026-111782 | 7.8 | 2026-12-21 | A stack-based buffer overflow vulnerability in the Apex One agent could allow a local attacker to escalate privileges on |
| CVE-2026-111783 | 7.8 | 2026-12-21 | A heap-based buffer overflow vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges |
| CVE-2026-111784 | 7.8 | 2026-12-21 | A null pointer deference vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges on  |
| CVE-2026-111785 | 7.8 | 2026-12-21 | A heap-based buffer overflow vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges |
| CVE-2026-111786 | 7.8 | 2026-12-21 | An out-of-bounds read vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges on aff |
| CVE-2026-111787 | 7.8 | 2026-12-21 | A server type confusion vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges on a |
| CVE-2026-111788 | 7.8 | 2026-12-21 | A server type confusion vulnerability in the Apex One/SEP agent could allow a local attacker to escalate privileges on a |
| CVE-2026-111789 | 7.8 | 2026-12-21 | An origin validation vulnerability in the Apex One agent could allow a local attacker to escalate privileges on affected |
| CVE-2026-111790 | 7.8 | 2026-12-21 | An origin validation vulnerability in the Apex One agent could allow a local attacker to escalate privileges on affected |
| CVE-2026-147596 | 7.5 | 2026-12-21 | A default credential vulnerability in TrendAI Vision One Service Gateway could allow an attacker to gain privileged acce |
| CVE-2026-147597 | 7.5 | 2026-12-21 | A vulnerability in TrendAI Vision One Service Gateway involving a shared, pre-installed support access key could allow a |
| CVE-2026-156669 | 8.2 | 2026-12-21 | mount() registers a catch-all route. When aot is false, the dynamic handler answers a mounted route through an early ret |
| CVE-2026-156670 | 7.5 | 2026-12-21 | In Elysia instantiated with aot:false, request and response validation decides failure by comparing the validator result |
| CVE-2026-156671 | 8.8 | 2026-12-21 | Cursor renders Git commit metadata (author name, author email and commit message) into Markdown hovers for the blame, ti |
| CVE-2026-75067 | 7.2 | 2026-12-21 | MMGIS before 5.5.5 contains an improper privilege management vulnerability in the POST /api/accounts/generateResetPasswo |
| CVE-2026-75073 | 7.1 | 2026-12-21 | MMGIS through 5.5.5 contains an authorization bypass vulnerability in the POST /api/draw/merge endpoint, which checks th |
| CVE-2026-144859 | 7.8 | 2026-12-21 | PDF24 Creator for Windows improperly renders PDF bookmark titles as HTML in the Toolbox feature "Edit PDF bookmarks". Op |
| CVE-2026-144860 | 7.8 | 2026-12-21 | PDF24 Creator for Windows improperly renders data from imported JSON invoice files as HTML in the Toolbox feature "Creat |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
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
| CVE-2026-142119 | ONLYOFFICE / Workspace | 2026-12-15 | 2026-12-18 | Unknown |
| CVE-2026-123903 | Broadcom / VMware vCenter Server | 2026-12-15 | 2026-12-18 | Unknown |

---

*Total entries in CISA KEV catalog: 1861*