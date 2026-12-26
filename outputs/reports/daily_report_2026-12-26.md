# Vulnerability Intelligence Report

**Date:** 2026-12-26  
**Generated:** 2026-12-26T14:41:05Z  

---

## Executive Summary

Our environment faces significant exposure across 94 high-severity vulnerabilities, including critical flaws in Websoft9, Taskosaur, and Magnitude CLI. Six new CISA Known Exploited Vulnerabilities (KEVs) were added this week affecting Quantum CatDV, Six Apart Movable Type, and ServiceNow AI Platform, indicating active threat actor exploitation in the wild. Key risks include missing authentication, hard-coded credentials, tenant isolation bypass, and permissive CORS policies. Immediate patching and compensating controls are required to prevent unauthorized access, data exfiltration, and cross-tenant compromise.

---

## Risk Narrative

Threat actors are actively exploiting vulnerabilities across enterprise platforms, as evidenced by six new CISA KEV additions in a single week targeting widely deployed products including ServiceNow and Movable Type. The high-severity CVE landscape reveals systemic weaknesses in authentication enforcement, multi-tenant isolation, and input validation. Hard-coded credentials and missing API authentication in Websoft9 represent low-barrier entry points for attackers. Cross-tenant data exposure in Taskosaur poses significant regulatory and reputational risk. Denial-of-service vulnerabilities in strongSwan threaten network availability. Collectively, these issues elevate the probability of data breach, service disruption, and compliance violations if not addressed promptly.

---

## Prioritized Action Items

1. Immediately patch or isolate Websoft9 instances below version 2.4.7 to remediate missing authentication and hard-coded credential vulnerabilities (CVE-2026-160024, CVE-2026-160025) that allow unauthenticated API access.
2. Audit and patch all deployments of Quantum CatDV, Six Apart Movable Type, and ServiceNow AI Platform to address the six newly added CISA KEV entries indicating active exploitation.
3. Update Taskosaur to version 0.1.4 or later to close authorization bypass vulnerabilities allowing authenticated users to access or take over other tenants' data (CVE-2026-160021, CVE-2026-160022).
4. Upgrade strongSwan to version 6.2.0 or later to mitigate denial-of-service vulnerabilities in libpttls and libcharon that could disrupt VPN availability (CVE-2026-132813, CVE-2026-132817).
5. Remediate Magnitude CLI's permissive CORS policy and HexaCluster pg_dbms_job's privilege escalation risk by applying available patches and enforcing least-privilege database job execution policies.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-157196 | 7.1 | 2026-12-25 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Amauri.IO WPMobile |
| CVE-2026-160020 | 8.2 | 2026-12-25 | ai-jail 3.8.0 before 3.10.2 contains a protection mechanism failure in --protect-git-metadata that allows sandboxed proc |
| CVE-2026-160021 | 8.3 | 2026-12-25 | Taskosaur before 0.1.4 contains an authorization bypass vulnerability in JiraSyncService that allows authenticated users |
| CVE-2026-160022 | 7.6 | 2026-12-25 | Taskosaur before 0.1.4 contains an incorrect authorization vulnerability in RolesGuard that allows authenticated users t |
| CVE-2026-160023 | 8.8 | 2026-12-25 | Magnitude CLI before 0.1.4 contains a permissive cross-domain policy vulnerability in isAllowedCorsOrigin() of the ACN l |
| CVE-2026-160024 | 8.8 | 2026-12-25 | Websoft9 before 2.4.7 contains a missing authentication vulnerability in the apphub control-plane API that skips API key |
| CVE-2026-160025 | 8.8 | 2026-12-25 | Websoft9 before 2.4.7 contains a hard-coded credential vulnerability that allows attackers to authenticate to the apphub |
| CVE-2026-160039 | 8.8 | 2026-12-25 | The HexaCluster pg_dbms_job extension 2.x before 2.2 for PostgreSQL executes jobs under an unintended identity because,  |
| CVE-2026-132813 | 7.5 | 2026-12-25 | In strongSwan before 6.2.0, a vulnerability in libpttls related to the handling of PT-TLS messages can result in a denia |
| CVE-2026-132817 | 7.5 | 2026-12-25 | In strongSwan before 6.2.0, a vulnerability in libcharon related to the handling of an INFORMATIONAL request containing  |
| CVE-2026-132820 | 8.2 | 2026-12-25 | In strongSwan before 6.2.0, a vulnerability in libstrongswan related to the parsing of OIDs for X.509 extensions can res |
| CVE-2026-108172 | 9.6 | 2026-12-25 | Docusnap Server 15 before 15.0.528.26302 used an insecure JSON deserialization setting for processing snapshots supplied |
| CVE-2026-144715 | 8.0 | 2026-12-25 | In KDB in MIT krb5 (aka Kerberos 5) before 1.22.4, an attacker can possibly cause KDC or kadmind memory corruption when  |
| CVE-2026-124454 | 8.1 | 2026-12-26 | KDE Okular before 26.08.2 allows JavaScript code execution via a crafted PDF document because of a use-after-free. |
| CVE-2026-150061 | 9.1 | 2026-12-26 | Haivision (Aviwest) Streamhub before 4.4.9 allows remote command execution. Poor neutralization/sanitization of an input |
| CVE-2026-150062 | 9.8 | 2026-12-26 | Aviwest (Haivision) Streamhub before 4.0.0 allows authentication bypass . A hardcoded value can be used to forge a JWT,  |
| CVE-2026-103052 | 9.8 | 2026-12-26 | In RSA Authentication Manager before 8.9 P4, there is an unauthenticated remote code execution chain in the CT-KIP web s |
| CVE-2026-109079 | 7.1 | 2026-12-26 | Samsung Magician 8.1 through 9.0.1 improperly exposes privileged IPC functionality to untrusted web content, which may a |
| CVE-2026-111796 | 8.9 | 2026-12-26 | SPIP 4.4.25 contains an unauthenticated stored (persistent) cross-site scripting (XSS) vulnerability in its forum compon |
| CVE-2026-145748 | 7.4 | 2026-12-26 | In Bravura Security Fabric 12.9 before 12.9.1 build 42857 and 12.10 before 12.10.1 build 43125, signing out of the previ |
| CVE-2026-145749 | 7.2 | 2026-12-26 | In Bravura Security Fabric 12.9 before 12.9.1 build 42857 and 12.10 before 12.10.1 build 43125, the identity service's c |
| CVE-2026-151949 | 7.5 | 2026-12-26 | Veraison Services is a set of attestation verification services based on Veraison components. Prior to 0.0.261000, poten |
| CVE-2026-160082 | 7.4 | 2026-12-26 | jackc pgx 5.0.0 before 5.14.0 contains an improper certificate host validation vulnerability in configTLS() in pgconn/co |
| CVE-2026-160083 | 7.5 | 2026-12-26 | Moyasar Payments before 8.4.4 contains a payment verification bypass in handle_callback() that marks WooCommerce orders  |
| CVE-2026-160085 | 8.3 | 2026-12-26 | Portainer 2.18.4 before 2.45.5 and 3.0.0 before 3.2.0 contains a missing authorization vulnerability in the container re |
| CVE-2026-160086 | 9.1 | 2026-12-26 | authentik before 2026.5.9 and 2026.8.0 before 2026.8.7 contains an authentication bypass vulnerability in the proxy outp |
| CVE-2026-160087 | 8.7 | 2026-12-26 | authentik before 2026.5.9 and 2026.8.0 before 2026.8.7 contains an authentication bypass vulnerability in OAuth2 federat |
| CVE-2026-160088 | 8.1 | 2026-12-26 | Teable before 2026-11-26T23-38-15Z.4093 contains an improper authentication vulnerability in AppleStrategy.readProfile() |
| CVE-2026-160089 | 7.5 | 2026-12-26 | CharLS 1.0 before 2.4.6 contains a heap buffer over-read in jls_codec_factory::create_codec() that selects a single-comp |
| CVE-2026-160090 | 9.1 | 2026-12-26 | OCO-Server before 1.3.0 contains an incorrect authorization vulnerability in CoreLogic::createDeploymentRule() and editD |
| CVE-2026-160093 | 9.1 | 2026-12-26 | OpenSign before 3.3.1 contains a missing authorization vulnerability in the Parse class defaultdata_Otp that allows unau |
| CVE-2026-160094 | 7.5 | 2026-12-26 | Node-Media-Server before 4.4.8 contains a null pointer dereference vulnerability in WebSocket-FLV handling that allows u |
| CVE-2026-160095 | 7.5 | 2026-12-26 | Node-Media-Server before 4.4.8 contains an uncaught exception vulnerability in RTMP command parsing that allows unauthen |
| CVE-2026-160098 | 8.1 | 2026-12-26 | FastSchema before 0.15.2 contains an incorrect authorization vulnerability in AuthService.GetPermission() that returns t |
| CVE-2026-160101 | 8.1 | 2026-12-26 | Komodo before 2.4.0 contains a path traversal vulnerability in write_sync_file_contents_on_host() that allows authentica |
| CVE-2026-160105 | 8.1 | 2026-12-26 | Waline @waline/vercel before 1.43.7 contains a host header poisoning vulnerability in requestPasswordReset() that allows |
| CVE-2026-160106 | 7.7 | 2026-12-26 | OpenStatus before commit d847ea6 contains a server-side request forgery vulnerability in the HTTP monitor checker becaus |
| CVE-2026-160117 | 8.8 | 2026-12-26 | Cloud Commander 19.20.2 before 19.23.2 contains a path traversal vulnerability in onPUT() of server/rest/index.js becaus |
| CVE-2026-160120 | 7.3 | 2026-12-26 | Xiu before 0.15.0 contains a missing authentication vulnerability that allows remote unauthenticated attackers to access |
| CVE-2026-160121 | 7.5 | 2026-12-26 | Mockoon @mockoon/commons-server 5.1.0 before 9.12.0 contains a file descriptor leak vulnerability in MockoonServer file  |
| CVE-2026-160125 | 7.5 | 2026-12-26 | @inverz/shield 0.2.0 before 0.4.1 contains an inefficient regular expression complexity vulnerability in the CRLF header |
| CVE-2026-160126 | 7.5 | 2026-12-26 | @inverz/shield 0.2.0 before 0.4.1 contains an inefficient regular expression complexity vulnerability in the ENTITY chec |
| CVE-2026-152000 | 7.5 | 2026-12-26 | Veraison Services is a set of attestation verification services based on Veraison components. Prior to 0.0.261000, the R |
| CVE-2026-131919 | 7.5 | 2026-12-26 | OpenStack Networking-Generic-Switch through 10.2.0 does not sanitize all inputs. By setting crafted network metadata, an |
| CVE-2026-160127 | 8.8 | 2026-12-26 | wvp-GB28181-pro through v2.7.4-20260107 contains a missing authorization vulnerability in UserApiKeyController that allo |
| CVE-2026-160128 | 7.5 | 2026-12-26 | llm-d-router 0.4.0 through 1.1.0 contains an allocation of resources without limits vulnerability in pd-sidecar that all |
| CVE-2026-160131 | 9.8 | 2026-12-26 | @smenikdov/libreoffice-convert before 1.0.6 contains an OS command injection vulnerability in convertWordFiles() that al |
| CVE-2026-160132 | 7.5 | 2026-12-26 | css-select through 7.0.0 contains an inefficient algorithmic complexity vulnerability in the sibling() matcher in src/ge |
| CVE-2026-100226 | 7.8 | 2026-12-26 | In Input Leap (aka input-leap) through 3.0.3 on Windows, local users can execute commands as NT AUTHORITY\SYSTEM because |
| CVE-2026-78120 | 7.5 | 2026-12-26 | In HAProxy through 3.4.2, an out-of-bounds write occurs because sample converters advance the sample's data pointer (smp |
| CVE-2026-90665 | 8.2 | 2026-12-26 | OS command injection in the Stellar Cyber Agent Sensor for Windows before 6.6.0 allows a local attacker who can modify t |
| CVE-2026-105084 | 9.1 | 2026-12-26 | translate5 before 7.40.6 enables an obsolete worker API endpoint for background processing. |
| CVE-2026-158477 | 7.1 | 2026-12-26 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in yalla ya! Simple P |
| CVE-2026-158759 | 8.8 | 2026-12-26 | Cross-Site Request Forgery (CSRF) vulnerability in e4jvikwp VikBooking Hotel Booking Engine & PMS vikbooking allows Cros |
| CVE-2026-158763 | 7.1 | 2026-12-26 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in e4jvikwp VikBookin |
| CVE-2026-158764 | 7.1 | 2026-12-26 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in e4jvikwp VikBookin |
| CVE-2026-158770 | 7.1 | 2026-12-26 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Codepeople Appoint |
| CVE-2026-159023 | 8.8 | 2026-12-26 | Cross-Site Request Forgery (CSRF) vulnerability in Xfinitysoft Order Limit for WooCommerce wc-order-limit-lite allows Cr |
| CVE-2026-152341 | 8.8 | 2026-12-26 | Cross-Site Request Forgery (CSRF) vulnerability in ThemeGrill Masteriyo - LMS learning-management-system allows Cross Si |
| CVE-2026-158772 | 8.8 | 2026-12-26 | Deserialization of Untrusted Data vulnerability in AtlasAiDev Text To Speech TTS Accessibility text-to-audio allows Obje |
| CVE-2026-159106 | 7.1 | 2026-12-26 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Muralidharan Ramas |
| CVE-2026-159307 | 7.1 | 2026-12-26 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Rymera Web Co WC V |
| CVE-2026-105063 | 7.1 | 2026-12-26 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in yalla ya! Simple P |
| CVE-2026-157195 | 7.1 | 2026-12-26 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Stiofan UsersWP us |
| CVE-2026-160075 | 7.3 | 2026-12-26 | A vulnerability was detected in ThinkCMF up to 8.0.1. Affected by this vulnerability is the function userInfo of the fil |
| CVE-2026-160189 | 9.1 | 2026-12-26 | Improper verification of cryptographic signature vulnerability in PruvaSoft Apinizer API GW allows Authentication Bypass |
| CVE-2026-160190 | 9.4 | 2026-12-26 | Missing authentication for critical function vulnerability in PruvaSoft Apinizer API GW allows Authentication Bypass.

T |
| CVE-2026-160191 | 9.8 | 2026-12-26 | Use of hard-coded cryptographic key vulnerability in PruvaSoft Apinizer API GW allows Authentication Bypass.

This issue |
| CVE-2026-159325 | 8.8 | 2026-12-26 | Cross-Site Request Forgery (CSRF) vulnerability in BdThemes Smart Admin Assistant smart-admin-assistant allows Cross Sit |
| CVE-2026-160203 | 8.8 | 2026-12-26 | The Indie Stone Project Zomboid before Build 42.23 contains a path traversal vulnerability in ServerSettings.saveSpawnPo |
| CVE-2026-160204 | 7.8 | 2026-12-26 | Muse Group MuseHub for Windows before 3.4.0 (2335) contains a local privilege escalation vulnerability in MuseHubUpdater |
| CVE-2026-160205 | 9.8 | 2026-12-26 | dots.ocr through commit 36d7248 contains a code injection vulnerability in demo/demo_gradio_batch.py that allows unauthe |
| CVE-2023-54430 | 7.4 | 2026-12-26 | eventsource 1.0.0 before 3.0.0 contains an improper certificate validation vulnerability in the EventSource constructor  |
| CVE-2026-160076 | 7.3 | 2026-12-26 | A flaw has been found in ThinkCMF up to 5.1.5/6.0.8/8.0.2. Affected by this issue is the function sp_create_db_config of |
| CVE-2026-160206 | 8.8 | 2026-12-26 | Kener 4.0.23 before 4.3.2 contains an incorrect authorization vulnerability that allows users with users.write permissio |
| CVE-2026-160207 | 8.5 | 2026-12-26 | Jarvis Registry asc0.3.0 before asc0.6.0 contains a path traversal vulnerability in http_json_proxy() that appends unnor |
| CVE-2026-160211 | 7.5 | 2026-12-26 | Engine.IO before 3.6.3 and 4.0.0 through 6.6.13 contains an uncaught exception vulnerability in Server.handleUpgrade() b |
| CVE-2026-160212 | 7.4 | 2026-12-26 | MySqlConnector 2.4.0 before 3.1.0 contains an improper certificate validation vulnerability in ServerSession that accept |
| CVE-2026-160214 | 7.5 | 2026-12-26 | @inverz/shield 0.3.0 before 0.4.2 contains an inefficient algorithmic complexity vulnerability in setNested() in src/bod |
| CVE-2026-160219 | 7.7 | 2026-12-26 | ScadaBR through 1.2.0 contains a server-side request forgery vulnerability that allows any authenticated user to make th |
| CVE-2026-160220 | 7.5 | 2026-12-26 | Jaal before 0.2.0 contains a code injection vulnerability that allows remote attackers to execute code by passing dashbo |
| CVE-2026-160221 | 7.8 | 2026-12-26 | mdfreader through 4.8.1 contains a code injection vulnerability that allows attackers to execute Python by embedding mal |
| CVE-2026-160222 | 9.8 | 2026-12-26 | Kotori through 0.29.1 contains an eval injection vulnerability in get_timedelta() that allows unauthenticated attackers  |
| CVE-2026-160224 | 7.8 | 2026-12-26 | AeroSandbox before 4.3.0 contains a deserialization of untrusted data vulnerability in load() in aerosandbox/common.py t |
| CVE-2026-160225 | 7.8 | 2026-12-26 | NDlib 6.0.0 through 6.0.1 contains a code injection vulnerability in _safe_eval() that allows attackers to escape an emp |
| CVE-2026-160226 | 7.8 | 2026-12-26 | pyOpenRiverCam through 0.9.10 contains an eval injection vulnerability in the ORCBase xarray accessor in pyorc/api/orcba |
| CVE-2026-160227 | 9.8 | 2026-12-26 | PGYER CodeFever before commit 21078db contains an improper restriction of excessive authentication attempts vulnerabilit |
| CVE-2026-160230 | 7.2 | 2026-12-26 | Schmitech ORBIT 2.3.1 before 2.3.7 contains an SQL injection vulnerability in QASSQLRetriever that allows authenticated  |
| CVE-2026-160231 | 8.2 | 2026-12-26 | Ryot 7.4.0 before 10.7.1 contains an incorrect authorization vulnerability that treats public profile and shared access  |
| CVE-2026-160235 | 9.8 | 2026-12-26 | Ycode 1.8.0 before 1.43.0 contains an authentication bypass vulnerability in verifyApiAuth() in proxy.ts that fails open |
| CVE-2026-160237 | 8.2 | 2026-12-26 | PwnDrop through 1.0.1 contains a missing authorization vulnerability in Server.ServeHTTP() that routes requests with a T |
| CVE-2026-160238 | 7.5 | 2026-12-26 | fused-render before 0.9.62 contains an origin validation error in its local server that allows remote attackers to execu |
| CVE-2026-160239 | 8.8 | 2026-12-26 | rustguac 0.2.0 before 1.15.5 contains a privilege escalation vulnerability in the create_my_token handler that lets capp |
| CVE-2026-160240 | 7.2 | 2026-12-26 | rustguac 1.14.0 before 1.15.5 contains an incorrect authorization vulnerability in the admin_create_user_token handler t |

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