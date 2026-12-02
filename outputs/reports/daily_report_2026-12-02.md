# Vulnerability Intelligence Report

**Date:** 2026-12-02  
**Generated:** 2026-12-02T05:24:38Z  

---

## Executive Summary

Our environment faces significant exposure across 184 high-severity vulnerabilities, including critical privilege escalation flaws in widely used WordPress plugins and PDF editing software. A CVSS 9.8-rated account takeover vulnerability in WP Remote Users Sync demands immediate attention. Additionally, 15 new CISA Known Exploited Vulnerabilities were added in the past week, covering actively exploited flaws in TYPO3, GeoServer, and Drupal. While none of our monitored CVEs currently match the KEV catalog, the volume and severity of new disclosures indicate a rapidly evolving threat surface requiring urgent prioritization and remediation.

---

## Risk Narrative

Threat actors are actively exploiting vulnerabilities in widely deployed platforms including Drupal, GeoServer, and TYPO3, as confirmed by CISA's KEV additions this week. The presence of a CVSS 9.8 privilege escalation flaw and multiple account takeover vulnerabilities in popular WordPress plugins significantly elevates the risk of unauthorized access and data breaches. Cryptographic weaknesses in Foxit PDF tools further expose sensitive documents to interception. The breadth of affected technologies — spanning CMS platforms, retail systems, IoT devices, and developer tools — indicates that attackers have broad opportunity. Without swift remediation, the organization risks business disruption, regulatory liability, and reputational harm.

---

## Prioritized Action Items

1. Immediately patch or disable the WP Remote Users Sync plugin (CVE-2026-124997, CVSS 9.8) to eliminate the critical account takeover risk.
2. Assess and remediate all CISA KEV entries added this week, prioritizing TYPO3, GeoServer, and Drupal deployments for emergency patching.
3. Update Foxit PDF Editor and Reader to address path hijacking and cryptographic weakness vulnerabilities (CVE-2026-130473, CVE-2026-130470).
4. Audit and update all vulnerable WordPress plugins, including Hippoo WooCommerce and Simple Download Monitor, to their latest secure versions.
5. Establish a continuous KEV monitoring process to ensure any future overlap between internal assets and actively exploited vulnerabilities triggers immediate escalation.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-124997 | 9.8 | 2026-12-01 | The WP Remote Users Sync plugin for WordPress is vulnerable to Privilege Escalation via Account Takeover in versions up  |
| CVE-2026-130037 | 7.5 | 2026-12-01 | The Hippoo Mobile App for WooCommerce plugin for WordPress is vulnerable to Privilege Escalation via Account Takeover in |
| CVE-2026-131579 | 7.5 | 2026-12-01 | The Hippoo Mobile App for WooCommerce plugin for WordPress is vulnerable to Missing Authorization via the `wc-hippoo/v1/ |
| CVE-2026-135625 | 7.5 | 2026-12-01 | The Simple Download Monitor plugin for WordPress is vulnerable to Path Traversal in all versions up to, and including, 4 |
| CVE-2026-140448 | 8.0 | 2026-12-01 | Improper path matching in Snowflake CLI & Snowflake CLI labs versions prior to 3.33.0 caused the snow stage execute and  |
| CVE-2026-130470 | 7.7 | 2026-12-01 | A cryptographic weakness exists in Foxit PDF Editor/Reader’s AES-256 file encryption implementation. Encryption keys are |
| CVE-2026-130473 | 7.8 | 2026-12-01 | A path hijacking vulnerability exists in the Foxit PDF Editor/Reader’s startup process because it invokes a system utili |
| CVE-2026-135621 | 7.2 | 2026-12-01 | The WP Express Checkout plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'wpec_data' (and 'data |
| CVE-2026-140128 | 7.3 | 2026-12-01 | A flaw has been found in Baison E3 Omni-Channel Retail Platform up to 2.5.1. Affected is an unknown function of the comp |
| CVE-2026-140129 | 7.5 | 2026-12-01 | A vulnerability was detected in Tenda CP3 31.1.9.91. The impacted element is an unknown function of the component RTSP S |
| CVE-2026-95792 | 8.1 | 2026-12-01 | A potential security vulnerability identified with HPE IceWall MFA products could be exploited allow improper authentica |
| CVE-2026-125615 | 9.8 | 2026-12-01 | Movable Type contains an OS command injection vulnerability. Arbitrary OS commands may be executed by sending a speciall |
| CVE-2026-140133 | 7.3 | 2026-12-01 | A vulnerability was determined in mcp-use up to 1.7.1. Affected by this vulnerability is the function _build_namespace o |
| CVE-2026-140255 | 7.3 | 2026-12-01 | A vulnerability has been found in code-projects POS Pharmacy System 1.0. The impacted element is an unknown function of  |
| CVE-2026-104616 | 7.7 | 2026-12-01 | Missing authentication when copying Secrets and ConfigMaps listed in a Bundle's downstreamResources could be used by loc |
| CVE-2026-118964 | 8.1 | 2026-12-01 | An unauthenticated remote attacker could bypass the need of knowing the username by passing * character as username and  |
| CVE-2026-129107 | 9.8 | 2026-12-01 | An unauthenticated remote attacker can obtain hard-coded credentials from exported device data and leverage them to gain |
| CVE-2026-140256 | 7.3 | 2026-12-01 | A vulnerability was found in Pharmacy POS Pharmacy System 1.0. This affects the function pq of the file main/deletecusto |
| CVE-2026-140257 | 7.3 | 2026-12-01 | A vulnerability was determined in Campcodes Online Hotel Reservation System 1.0. This impacts an unknown function of the |
| CVE-2026-134135 | 8.8 | 2026-12-01 | Deserialization of untrusted data vulnerability in Apache TinkerPop: gremlin-server, creating the potential for authenti |
| CVE-2026-140262 | 7.3 | 2026-12-01 | A weakness has been identified in ngzxing IntellectKindergarten_Managamenet_System up to e01c2d383d08e78a4b96a923d6e7952 |
| CVE-2026-140263 | 10.0 | 2026-12-01 | A security vulnerability has been detected in TOTOLINK X6000R 9.4.0cu.1640_B20260528. This affects the function sub_4151 |
| CVE-2026-141091 | 9.3 | 2026-12-01 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in GiveWP Seamless Do |
| CVE-2026-74249 | 7.5 | 2026-12-01 | Allocation of resources without limits or throttling vulnerability in Apache TinkerPop, which could be utilized in a DoS |
| CVE-2026-107132 | 7.2 | 2026-12-01 | A command injection vulnerability exists in the device's SFTP functionality. Under certain conditions, a user with Servi |
| CVE-2026-107133 | 7.2 | 2026-12-01 | A command injection vulnerability exists in the device's firmware update upload handler where commands embedded into the |
| CVE-2026-140577 | 7.3 | 2026-12-01 | A vulnerability was identified in Anurag-cod4fun Voting-System up to 40d49f5728c5936dd5bef9c91ba76a0c67b395f6. This vuln |
| CVE-2026-140578 | 7.3 | 2026-12-01 | A security flaw has been discovered in Anurag-cod4fun Voting-System up to 40d49f5728c5936dd5bef9c91ba76a0c67b395f6. This |
| CVE-2026-140880 | 8.8 | 2026-12-01 | The fix for CVE-2026-91012, released in Apache Karaf 4.4.12, restricts the file a new configuration is written to so tha |
| CVE-2026-141173 | 8.1 | 2026-12-01 | A command injection vulnerability exists in the device's snapshot processing mechanism. Under specific runtime condition |
| CVE-2026-59110 | 8.8 | 2026-12-01 | The built-in FTP auto-update feature in WinLats 3.04 (winlats.exe) by SIA Assako Smart retrieves a replacement archive ( |
| CVE-2026-81075 | 7.1 | 2026-12-01 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains a Server-Side Request Forgery (SSR |
| CVE-2026-81077 | 7.7 | 2026-12-01 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Incorrect Authorization vulnera |
| CVE-2026-81079 | 8.4 | 2026-12-01 | Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Neutralization of CRLF |
| CVE-2026-108043 | 8.1 | 2026-12-01 | An unauthenticated remote attacker who controls the server responses (e.g. through a man-in-the-middle position or a com |
| CVE-2026-108044 | 9.8 | 2026-12-01 | An unauthenticated remote attacker can use the routing service of the VPN client, which runs with elevated privileges, t |
| CVE-2026-108045 | 7.8 | 2026-12-01 | An authenticated local attacker with low privileges can use the routing service of the legacy VPN client, which runs wit |
| CVE-2026-140585 | 7.3 | 2026-12-01 | A weakness has been identified in Anurag-cod4fun Voting-System up to 40d49f5728c5936dd5bef9c91ba76a0c67b395f6. Impacted  |
| CVE-2026-100961 | 7.8 | 2026-12-01 | NVIDIA NVTabular contains a vulnerability where a remote attacker could cause deserialization of untrusted data. A succe |
| CVE-2026-140587 | 7.3 | 2026-12-01 | A vulnerability was detected in SourceCodester Drug Recommendation System 1.0. The impacted element is an unknown functi |
| CVE-2026-88911 | 7.8 | 2026-12-01 | A maliciously crafted F3D file containing a malformed Softimage PIC decal texture, when opened in the Autodesk Fusion de |
| CVE-2026-88913 | 7.8 | 2026-12-01 | A maliciously crafted F3D file, when opened in the Autodesk Fusion desktop application and processed during B-rep geomet |
| CVE-2026-135490 | 7.2 | 2026-12-01 | XenForo before 2.3.14 contains a stored SQL injection vulnerability in the trending-content weights option that allows a |
| CVE-2026-140348 | 9.1 | 2026-12-01 | PraisonAI before 0.3.155 contains an authentication bypass vulnerability that allows unauthenticated attackers to access |
| CVE-2026-140365 | 8.1 | 2026-12-01 | ARTEX 0.4.0 before 0.5.1 lacks rate limiting, lockout, or backoff on POST /api/auth/login and accepts 8-character admin  |
| CVE-2026-140383 | 7.2 | 2026-12-01 | phpMyFAQ from 4.2.0-alpha before 4.2.0-RC.2 contains an authentication bypass vulnerability in PasswordResetTokenService |
| CVE-2026-140385 | 7.4 | 2026-12-01 | phpMyFAQ from 4.1.7 before 4.1.12 contains an authentication bypass vulnerability that allows attackers holding a prior  |
| CVE-2026-140388 | 7.7 | 2026-12-01 | phpMyFAQ before 4.1.12 contains a stored cross-site scripting vulnerability that allows delegated admins with the CONFIG |
| CVE-2026-140389 | 7.5 | 2026-12-01 | phpMyFAQ 4.1.11 does not invalidate a user's previously issued pmf-remember-me cookie when the password is changed via s |
| CVE-2026-140395 | 7.5 | 2026-12-01 | Hugo from 0.56.0 before 0.170.0 contains a path traversal vulnerability that allows malicious themes or modules to read  |
| CVE-2026-140406 | 8.1 | 2026-12-01 | Ghost from 1.0.0-alpha.8 before 6.76.0 contains a brute-force protection bypass that lets unauthenticated attackers exce |
| CVE-2026-140407 | 8.1 | 2026-12-01 | ZITADEL 4.0.0 before 4.20.3 contains an authentication bypass vulnerability in the hosted Login V1 UI that allows authen |
| CVE-2026-140409 | 7.4 | 2026-12-01 | ZITADEL from 4.0.0 before 4.20.3 contains a missing authentication vulnerability in Login V2 that allows unauthenticated |
| CVE-2026-140412 | 7.4 | 2026-12-01 | ZITADEL 4.0.0 before 4.20.3 completes OIDC and SAML authorization requests without requiring a login client holding sess |
| CVE-2026-140413 | 7.1 | 2026-12-01 | ZITADEL from 4.0.0 before 4.20.3 contains an authentication bypass vulnerability that allows attackers with a known user |
| CVE-2026-140422 | 8.1 | 2026-12-01 | ARTEX 0.4.0 before 0.5.0 contains an authentication bypass vulnerability that allows unauthenticated remote attackers to |
| CVE-2026-141281 | 8.5 | 2026-12-01 | When publishing to WordPress, Postiz sends the post to the site's REST API with the user name and application password s |
| CVE-2026-141283 | 8.1 | 2026-12-01 | When a person signs up with a social provider, Postiz redeems the authorization code with its own client credentials and |
| CVE-2026-141291 | 8.2 | 2026-12-01 | When a sign-in or registration request failed, Postiz sent the error message back as the response body with the default  |
| CVE-2026-141294 | 7.6 | 2026-12-01 | Postiz sanitizes post content when it is saved and again when the public preview page renders it, keeping only an allowl |
| CVE-2026-104015 | 7.5 | 2026-12-01 | In jackson-dataformat-avro, decodeBytes() in both the default native decoder (JacksonAvroParserImpl) and the Apache-deco |
| CVE-2026-104017 | 7.5 | 2026-12-01 | In jackson-dataformat-protobuf, ProtobufParser._finishBytes() allocates a byte[] from the attacker-controlled length pre |
| CVE-2026-135485 | 7.8 | 2026-12-01 | Comodo Internet Security through 13.0.0.8190 with Cleaning Essentials or Kill Switch installed contains a local privileg |
| CVE-2026-140424 | 7.5 | 2026-12-01 | markdownify-mcp before 1.2.0 contains a path traversal vulnerability in isWithinDirectory() that allows attackers to byp |
| CVE-2026-140425 | 7.0 | 2026-12-01 | Hermes Agent 0.16.0 before 0.22.7 contains a permissive CORS and WebSocket origin check that lets other local-port pages |
| CVE-2026-140427 | 7.1 | 2026-12-01 | Durable Workflow 2.0.0-alpha.1 before 2.46.1 contains a missing authorization vulnerability that allows worker API calle |
| CVE-2026-141311 | 7.1 | 2026-12-01 | Zr.Admin.NET before 4.0.0 contains a path traversal vulnerability that allows any authenticated user to write files outs |
| CVE-2026-141324 | 7.6 | 2026-12-01 | Taskosaur before 0.1.3 contains a missing authorization vulnerability in ProjectInboxController that allows any register |
| CVE-2026-141327 | 8.3 | 2026-12-01 | AgileConfig before 1.13.4 contains a broken access control vulnerability in PermissionCheckAttribute that allows non-adm |
| CVE-2026-141328 | 7.5 | 2026-12-01 | MeepleStats before commit 17b84d0 contains a missing authentication vulnerability that allows unauthenticated attackers  |
| CVE-2026-141330 | 8.1 | 2026-12-01 | oPodSync through 0.6.0 contains a session fixation vulnerability that allows unauthenticated attackers to hijack session |
| CVE-2026-141338 | 7.8 | 2026-12-01 | inStrain before 1.12.1 contains an OS command injection vulnerability that allows attackers to execute commands by embed |
| CVE-2026-141339 | 7.8 | 2026-12-01 | Teriks dgenerate 6.0.0 development builds before commit b64fe08 contain an unsafe deserialization vulnerability in load_ |
| CVE-2026-141340 | 7.0 | 2026-12-01 | dRep before 4.0.5 contains an OS command injection vulnerability that allows attackers to execute commands by supplying  |
| CVE-2026-141341 | 7.8 | 2026-12-01 | Coconut through 3.3.0 contains an untrusted search path vulnerability in its Jupyter kernelspec that allows attackers to |
| CVE-2026-141342 | 8.8 | 2026-12-01 | HoloViz Lumen through 1.4.0 contains a remote code execution vulnerability that allows dashboard viewers or Lumen AI cha |
| CVE-2026-141343 | 7.8 | 2026-12-01 | DLOmix 0.2.8 before 0.4.1 contains an unsafe deserialization vulnerability that allows attackers to execute code by supp |
| CVE-2026-120667 | 7.5 | 2026-12-01 | Issue summary: An application that parses a maliciously crafted DER CRL,
certificate or CSR from a buffer larger than 4  |
| CVE-2026-123780 | 7.5 | 2026-12-01 | Issue summary: A peer that can make an OpenSSL TLS or DTLS server process
repeated ClientHellos on the same connection,  |
| CVE-2026-15268 | 7.8 | 2026-12-01 | A flaw was found in libvirt. An unprivileged local user with access to a read-only socket can execute arbitrary commands |
| CVE-2026-85464 | 7.6 | 2026-12-01 | A flaw was found in quay-operator. During an upgrade path, the Clair Postgres database is configured with hardcoded 'pos |
| CVE-2026-141382 | 8.1 | 2026-12-01 | Exim before 4.100.3 allows attackers to send SMTP traffic that triggers a heap out-of-bounds write in expansion code run |
| CVE-2026-16010 | 8.0 | 2026-12-01 | Improper neutralization of input during web page generation ('cross-site scripting') vulnerability in ABB Ability™ Edgen |
| CVE-2026-16011 | 8.0 | 2026-12-01 | Insertion of sensitive information into sent data vulnerability in ABB Ability™ Edgenius Gateway, ABB Ability™ Edgenius  |
| CVE-2026-16012 | 7.1 | 2026-12-01 | Client-Side Enforcement of Server-Side Security vulnerability in ABB Ability™ Edgenius Gateway and ABB Ability™ Edgenius |
| CVE-2026-18377 | 9.8 | 2026-12-01 | Authentication Bypass Using an Alternate Path or Channel vulnerability in ABB Ability™ Edgenius Gateway and ABB Ability™ |
| CVE-2026-125130 | 9.1 | 2026-12-01 | An unauthenticated attacker could delete stored objects from a read-only storage area and insert different objects in th |
| CVE-2026-128050 | 9.8 | 2026-12-01 | If a new instance of Mirth Connect, Open Integration Engine, or BridgeLink is installed but remains default admin passwo |
| CVE-2026-137285 | 10.0 | 2026-12-01 | Hard-coded credentials in HPE Networking Central On-Premises (COP) could allow an unauthenticated attacker with network  |
| CVE-2026-137286 | 10.0 | 2026-12-01 | A vulnerability exists due to the use of hard-coded credentials in HPE Networking Central On-Premises (COP). Successful  |
| CVE-2026-137287 | 9.9 | 2026-12-01 | A privilege escalation vulnerability exists in the API layer of HPE Networking Central On-Premises (COP). Successful exp |
| CVE-2026-137288 | 9.9 | 2026-12-01 | Command injection vulnerabilities exist in the affected components of HPE Networking Central On-Premises (COP). Successf |
| CVE-2026-137289 | 9.8 | 2026-12-01 | Insecure deserialization vulnerabilities in an API endpoint of HPE Networking Central On-Premises (COP) allow an unauthe |
| CVE-2026-137290 | 9.6 | 2026-12-01 | A server-side request forgery (SSRF) vulnerability exists in the API of HPE Networking Central On-Premises (COP). Succes |
| CVE-2026-137291 | 9.3 | 2026-12-01 | An authentication bypass in the API of HPE Networking Central On-Premises (COP) allows an unauthenticated remote attacke |
| CVE-2026-137292 | 9.3 | 2026-12-01 | A cross-site request forgery (CSRF) vulnerability in the web-based management interface of HPE Networking Central On-Pre |
| CVE-2026-137293 | 9.3 | 2026-12-01 | An authentication bypass vulnerability exists in the API of HPE Networking Central On-Premises (COP). Successful exploit |
| CVE-2026-137294 | 9.1 | 2026-12-01 | Hard-coded credentials exist in On-Premises deployments of HPE Networking Central On-Premises (COP). Successful exploita |
| CVE-2026-137295 | 9.1 | 2026-12-01 | Broken authentication controls in the affected interface of HPE Networking Central On-Premises (COP) could allow an unau |
| CVE-2026-137296 | 9.0 | 2026-12-01 | An authentication bypass vulnerability exists in the API of HPE Networking Central On-Premises (COP). Successful exploit |
| CVE-2026-137297 | 8.3 | 2026-12-01 | Command injection vulnerabilities in the API endpoint of HPE Networking Central On-Premises (COP) could allow a remote l |
| CVE-2026-137298 | 7.7 | 2026-12-01 | An authenticated prototype pollution vulnerability exists in the API of HPE Networking Central On-Premises (COP). Succes |
| CVE-2026-137299 | 7.5 | 2026-12-01 | A query string injection vulnerability exists in the API of HPE Networking Central On-Premises (COP). Successful exploit |
| CVE-2026-137300 | 7.3 | 2026-12-01 | An authentication bypass vulnerability exists in the session handling mechanism of HPE Networking Central On-Premises (C |
| CVE-2026-137301 | 7.3 | 2026-12-01 | A vulnerability in the web-based management interface of HPE Networking Central On-Premises (COP) could allow a low-priv |
| CVE-2026-137302 | 7.1 | 2026-12-01 | A cross-site request forgery (CSRF) vulnerability exists in the web interface of HPE Networking Central On-Premises (COP |
| CVE-2026-137303 | 7.1 | 2026-12-01 | A path traversal vulnerability exists in the API of HPE Networking Central On-Premises (COP). Successful exploitation co |
| CVE-2026-137304 | 7.1 | 2026-12-01 | A cross-site request forgery (CSRF) vulnerability exists in the web-based management interface of HPE Networking Central |
| CVE-2026-137931 | 7.8 | 2026-12-01 | Incomplete comparison in the MCP server consent check in Language Servers for AWS 1.65.0 before 1.78.0 might allow an ac |
| CVE-2026-137932 | 7.8 | 2026-12-01 | Use of an incorrect operator in the MCP server consent check in Language Servers for AWS 1.65.0 before 1.71.0 might allo |
| CVE-2026-137933 | 7.8 | 2026-12-01 | Improper neutralization of special elements used in an OS command in the code review tool in Language Servers for AWS be |
| CVE-2026-137935 | 7.8 | 2026-12-01 | Improper link resolution in the workspace boundary check in Language Servers for AWS 1.69.0 through 1.73.0 might allow c |
| CVE-2026-28592 | 8.4 | 2026-12-01 | In checkGrantUriPermissionUnlocked of UriGrantsManagerService.java, there is a possible permission bypass due to a confu |
| CVE-2026-28601 | 8.4 | 2026-12-01 | In Notification, there is a possible permission bypass due to a logic error in the code. This could lead to local escala |
| CVE-2026-28629 | 8.4 | 2026-12-01 | In BluetoothPairingReceiver of AndroidManifest.xml, there is a possible permission bypass due to a missing permission ch |
| CVE-2026-28646 | 8.4 | 2026-12-01 | In setDeveloperVerificationResult of PackageInstallerService.java, there is a possible permission bypass due to a logic  |
| CVE-2026-28670 | 8.4 | 2026-12-01 | In multiple locations, there is a possible permission bypass due to a confused deputy. This could lead to local escalati |
| CVE-2026-45530 | 8.4 | 2026-12-01 | In ParseManifest of apex_manifest.cpp, there is a possible permission bypass due to improper input validation. This coul |
| CVE-2026-49928 | 8.8 | 2026-12-01 | In multiple locations, there is a possible out-of-bounds write due to an integer overflow. This could lead to remote (pr |
| CVE-2026-49929 | 9.8 | 2026-12-01 | In hostapd_process_ml_assoc_req of ieee802_11_eht.c, there is a possible out-of-bounds write due to an incorrect bounds  |
| CVE-2026-49936 | 7.5 | 2026-12-01 | In MtcLocationObject::GetLocationFromMessage of MtcLocationObject.cpp, there is a possible denial of service due to a lo |
| CVE-2026-55267 | 8.4 | 2026-12-01 | In multiple functions of PhoneInterfaceManager.java, there is a possible permission bypass due to a missing permission c |
| CVE-2026-55291 | 8.4 | 2026-12-01 | In multiple locations, there is a possible permission bypass due to a confused deputy. This could lead to local escalati |
| CVE-2026-55293 | 8.4 | 2026-12-01 | In onDataPathRequest of WifiAwareDataPathStateManager.java, there is a possible permission bypass due to a missing permi |
| CVE-2026-55296 | 8.4 | 2026-12-01 | In prepare_app_cache_dir of utils.cpp, there is a possible permission bypass due to a confused deputy. This could lead t |
| CVE-2026-58818 | 7.8 | 2026-12-01 | In multiple locations, there is a possible permission bypass due to a confused deputy. This could lead to local escalati |
| CVE-2026-58819 | 7.8 | 2026-12-01 | In call of ArchivesProvider.java, there is a possible permission bypass due to a confused deputy. This could lead to loc |
| CVE-2026-58830 | 8.4 | 2026-12-01 | In multiple locations, there is a possible out-of-bounds write due to a missing bounds check. This could lead to local e |
| CVE-2026-58831 | 9.8 | 2026-12-01 | In multiple locations, there is a possible use-after-free due to a logic error in the code. This could lead to remote es |
| CVE-2026-58849 | 8.4 | 2026-12-01 | In addOrUpdatePasspointConfiguration of WifiServiceImpl.java, there is a possible permission bypass due to a missing per |
| CVE-2026-58850 | 8.4 | 2026-12-01 | In processCompletedInputFrame of HeicCompositeStream.cpp, there is a possible out-of-bounds write due to a missing bound |
| CVE-2026-58852 | 8.4 | 2026-12-01 | In addOverlayWindowLocked of DreamOverlayService.java, there is a possible permission bypass due to a missing permission |
| CVE-2026-58858 | 8.4 | 2026-12-01 | In sendInner of PendingIntentRecord.java, there is a possible permission bypass due to a confused deputy. This could lea |
| CVE-2026-58864 | 7.8 | 2026-12-01 | In multiple locations, there is a possible permission bypass due to a missing permission check. This could lead to local |
| CVE-2026-58887 | 8.4 | 2026-12-01 | In DataLeakPrevention of DataLeakPrevention.java, there is a possible permission bypass due to a logic error in the code |
| CVE-2026-58888 | 9.8 | 2026-12-01 | In wpa_bss_update of bss.c, there is a possible use-after-free due to a logic error in the code. This could lead to remo |
| CVE-2026-58889 | 8.4 | 2026-12-01 | In sae_pk_set_password of sae_pk.c, there is a possible out-of-bounds write due to a missing bounds check. This could le |
| CVE-2026-58890 | 7.5 | 2026-12-01 | In ptksa_cache_expire of ptksa_cache.c, there is a possible use-after-free due to a logic error in the code. This could  |
| CVE-2026-58896 | 9.8 | 2026-12-01 | In multiprecision_fast_mod_P256 of p_256_multprecision.cc, there is a possible permission bypass due to a logic error in |
| CVE-2026-58897 | 9.8 | 2026-12-01 | In multiple locations, there is a possible permission bypass due to a logic error in the code. This could lead to remote |
| CVE-2026-58931 | 8.4 | 2026-12-01 | In updateInternal of MmsProvider.java, there is a possible permission bypass due to a confused deputy. This could lead t |
| CVE-2026-58932 | 8.4 | 2026-12-01 | In multiple functions of WifiServiceImpl.java, there is a possible permission bypass due to a confused deputy. This coul |
| CVE-2026-58939 | 8.4 | 2026-12-01 | In multiple locations, there is a possible use-after-free due to a logic error in the code. This could lead to local esc |
| CVE-2026-58940 | 8.4 | 2026-12-01 | In multiple locations, there is a possible out-of-bounds write due to a missing bounds check. This could lead to local e |
| CVE-2026-58947 | 8.4 | 2026-12-01 | In updateAdnRecordsInEfByIndex of IccPhoneBookInterfaceManager.java, there is a possible permission bypass due to improp |
| CVE-2026-58948 | 8.4 | 2026-12-01 | In getAdnRecordsInEf of IccPhoneBookInterfaceManager.java, there is a possible permission bypass due to improper input v |
| CVE-2026-58950 | 8.1 | 2026-12-01 | In multiple locations, there is a possible permission bypass due to a race condition. This could lead to local escalatio |
| CVE-2026-58952 | 7.5 | 2026-12-01 | In onDownloadComplete of CarrierKeyDownloadManager.java, there is a possible denial of service due to an uncaught except |
| CVE-2026-58981 | 8.1 | 2026-12-01 | In multiple locations, there is a possible permission bypass due to a race condition. This could lead to remote escalati |
| CVE-2026-58982 | 9.8 | 2026-12-01 | In isEapOnlySafeMethod of EapSessionConfig.java, there is a possible permission bypass due to a logic error in the code. |
| CVE-2026-58983 | 9.8 | 2026-12-01 | In isEapOnlySafeMethod of EapSessionConfig.java, there is a possible permission bypass due to a logic error in the code. |
| CVE-2026-139907 | 7.5 | 2026-12-01 | An uncontrolled resource consumption vulnerability was identified in the Filebeat http_endpoint input component. When HM |
| CVE-2026-58999 | 8.4 | 2026-12-01 | In multiple locations, there is a possible permission bypass due to a confused deputy. This could lead to local escalati |
| CVE-2026-59024 | 9.8 | 2026-12-01 | In impeg2d_dec_i_mb_params of impeg2d_i_pic.c, there is a possible out-of-bounds write due to a logic error in the code. |
| CVE-2026-59025 | 8.4 | 2026-12-01 | In multiple functions of ConnectionServiceWrapper.java, there is a possible permission bypass due to a confused deputy.  |
| CVE-2026-59026 | 8.4 | 2026-12-01 | In multiple locations, there is a possible permission bypass due to a logic error in the code. This could lead to local  |
| CVE-2026-59030 | 7.4 | 2026-12-01 | In multiple functions of HostEmulationManager.java, there is a possible permission bypass due to a race condition. This  |
| CVE-2026-59033 | 8.1 | 2026-12-01 | In multiple locations, there is a possible use-after-free due to a race condition. This could lead to remote escalation  |
| CVE-2026-59036 | 8.4 | 2026-12-01 | In postNotification of ServiceRecord.java, there is a possible permission bypass due to a confused deputy. This could le |
| CVE-2026-59037 | 8.4 | 2026-12-01 | In onCallRedirectionComplete of CallsManager.java, there is a possible permission bypass due to a logic error in the cod |
| CVE-2026-59038 | 8.4 | 2026-12-01 | In setCompoundButtonChecked of RemoteViews.java, there is a possible permission bypass due to a logic error in the code. |
| CVE-2026-59039 | 8.1 | 2026-12-01 | In IP Multimedia Subsystem, there is a possible memory corruption due to a race condition. This could lead to remote cod |
| CVE-2026-59040 | 8.4 | 2026-12-01 | In multiple functions of RemoteViews.java, there is a possible permission bypass due to a logic error in the code. This  |
| CVE-2026-59041 | 8.4 | 2026-12-01 | In setRequestedApplicationGrammaticalGender of GrammaticalInflectionService.java, there is a possible permission bypass  |
| CVE-2026-118062 | 7.3 | 2026-12-01 | A relative path traversal vulnerability was identified in Kibana. A low-privileged attacker with permissions to manage F |
| CVE-2026-118499 | 7.3 | 2026-12-01 | A relative path traversal vulnerability was identified in Kibana's Fleet output management functionality. An attacker wi |
| CVE-2026-141590 | 8.1 | 2026-12-02 | LimeSurvey 6.16.0 before 7.10.0 contains an authorization bypass vulnerability in the participant table restore function |
| CVE-2026-141591 | 8.6 | 2026-12-02 | mcp-fetch-server 1.1.0 before 1.2.0 contains a server-side request forgery vulnerability in validateUrl and validateReso |
| CVE-2026-141592 | 7.8 | 2026-12-02 | Kangas before 2.4.12 contains an eval injection vulnerability that allows attackers to execute Python code by embedding  |
| CVE-2026-141593 | 7.8 | 2026-12-02 | HENDRICS 6.0 through 8.5.1 contains an eval injection vulnerability in read_from_netcdf() in hendrics/io.py that passes  |
| CVE-2026-141594 | 7.8 | 2026-12-02 | kafe2 through 2.11.0 contains an unsafe deserialization vulnerability in YamlReaderMixin that allows attackers to execut |
| CVE-2026-141595 | 7.5 | 2026-12-02 | libexpat through 2.11.0 contains a denial of service vulnerability in storeAtts() in lib/xmlparse.c that scans valueless |
| CVE-2026-141599 | 8.3 | 2026-12-02 | Trigger.dev 4.5.1 before 4.8.10 contains an improper authorization vulnerability in the /resources/taskruns/:runParam/de |
| CVE-2026-141600 | 7.2 | 2026-12-02 | CyberPanel 2.4.2 before 3.0.12 contains an OS command injection vulnerability in the AI Scanner worker file API in aiSca |
| CVE-2026-116526 | 7.2 | 2026-12-02 | The Open Links In New Tab plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment_content (hr |
| CVE-2026-119067 | 8.8 | 2026-12-02 | The Uploadcare File Uploader and Adaptive Delivery plugin for WordPress is vulnerable to Arbitrary File Upload in versio |
| CVE-2026-120118 | 7.2 | 2026-12-02 | The Email Tracker plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'message / subject' paramete |
| CVE-2026-120569 | 7.4 | 2026-12-02 | The Immersive Shopping and Videos plugin for WordPress is vulnerable to Authentication Bypass in versions 1.15 through 1 |
| CVE-2026-136546 | 7.2 | 2026-12-02 | The WP-HTML-Compression plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'url (comment_author_u |
| CVE-2026-111319 | 7.2 | 2026-12-02 | The AForms — Form Builder for Price Calculator & Cost Estimation plugin for WordPress is vulnerable to Stored Cross-Site |
| CVE-2026-130319 | 8.8 | 2026-12-02 | Velociraptor users usually need various permissions to call VQL plugins on the server from VQL notebooks. However severa |
| CVE-2026-131841 | 7.5 | 2026-12-02 | The Blog Floating Button plugin for WordPress is vulnerable to time-based SQL Injection via the 'data (array keys)' para |
| CVE-2026-135643 | 7.5 | 2026-12-02 | The Video Gallery – Vimeo and YouTube Gallery plugin for WordPress is vulnerable to time-based SQL Injection via the 'HT |
| CVE-2026-136486 | 7.2 | 2026-12-02 | The Widgetize Pages Light plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'sbm_title' paramete |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-125160 | TYPO3 / TYPO3 CMS | 2026-11-30 | 2026-12-14 | Unknown |
| CVE-2026-61500 | Rejetto / HTTP File Server (HFS) | 2026-11-30 | 2026-12-03 | Unknown |
| CVE-2026-120705 | OSGeo / GeoServer | 2026-11-27 | 2026-11-30 | Unknown |
| CVE-2026-129243 | OSGeo / GeoServer | 2026-11-27 | 2026-11-30 | Unknown |
| CVE-2026-136716 | Drupal / Core | 2026-11-27 | 2026-11-30 | Unknown |
| CVE-2026-103406 | Hewlett Packard Enterprise (HPE) / Juniper Session Smart Conductor and Session Smart Router | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2026-133469 | Vates / Xen Orchestra | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2025-41450 | Danfoss / AK-SM 800A Series | 2026-11-25 | 2026-12-09 | Unknown |
| CVE-2023-25914 | Danfoss / AK-SM 800A Series | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2023-25915 | Danfoss / AK-SM 800A Series | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2026-133324 | Mitel / MiCollab | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2026-133275 | Mitel / MiCollab | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2026-133311 | Mitel / MiCollab | 2026-11-25 | 2026-12-09 | Unknown |
| CVE-2026-133303 | Mitel / MiCollab | 2026-11-25 | 2026-11-28 | Unknown |
| CVE-2026-133323 | Mitel / MiCollab | 2026-11-25 | 2026-11-28 | Unknown |

---

*Total entries in CISA KEV catalog: 1810*