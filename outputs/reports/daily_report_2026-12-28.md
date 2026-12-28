# Vulnerability Intelligence Report

**Date:** 2026-12-28  
**Generated:** 2026-12-28T18:34:38Z  

---

## Executive Summary

Our environment faces significant exposure across 140 high-severity CVEs, with the most critical being four Easypanel vulnerabilities scoring 9.9 CVSS, enabling potential remote code execution and container escape. Apache MINA SSHD contains three serious flaws allowing authentication bypass and pre-authentication denial of service. Additionally, six new CISA Known Exploited Vulnerabilities were added this week affecting Quantum CatDV, Six Apart Movable Type, and ServiceNow AI Platform, indicating active threat actor exploitation in the wild. Immediate remediation prioritization is required to reduce organizational risk.

---

## Risk Narrative

The current threat landscape reflects converging risks from critical infrastructure vulnerabilities and actively exploited weaknesses. The Easypanel CVSS 9.9 flaws represent severe business risk, potentially allowing attackers to execute arbitrary commands within containerized environments, threatening data confidentiality and service availability. Apache MINA SSHD authentication flaws expose SSH infrastructure to unauthorized access and service disruption. The six new CISA KEV additions signal organized threat actor activity targeting enterprise platforms including ServiceNow, amplifying the likelihood of exploitation against unpatched systems. Combined, these vulnerabilities expose the organization to ransomware deployment, data exfiltration, and prolonged service outages with significant operational and reputational consequences.

---

## Prioritized Action Items

1. Patch all Easypanel instances to versions above 2.32.0 immediately, as the four CVSS 9.9 vulnerabilities enable remote code execution and container shell compromise.
2. Upgrade Apache MINA SSHD to version 2.21.0 or 3.0.0-M8 or later to remediate authentication bypass and pre-auth denial-of-service vulnerabilities.
3. Audit and remediate all systems running Quantum CatDV and Six Apart Movable Type affected by newly added CISA KEV entries, as active exploitation is confirmed.
4. Apply available patches or mitigations to ServiceNow AI Platform addressing CVE-2026-138442, which has been confirmed exploited in the wild by CISA.
5. Conduct a full inventory review of College Management System and Internet Cafe Management System deployments to assess exposure from the remaining high-severity CVEs.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-160246 | 7.3 | 2026-12-27 | A vulnerability was determined in arajajyothibabu College-Management-System up to b6a5f5876ae3009648bd3c3a87773ad43fc4c2 |
| CVE-2026-160247 | 7.3 | 2026-12-27 | A security flaw has been discovered in arajajyothibabu College-Management-System up to b6a5f5876ae3009648bd3c3a87773ad43 |
| CVE-2026-113878 | 8.1 | 2026-12-27 | Missing critical step in gssapi-with-mic SSH authentication in sshd-core in Apache MINA SSHD, versions 0.6.0 to 2.20.1 a |
| CVE-2026-133125 | 7.5 | 2026-12-27 | An out-of-memory condition in component sshd-core of Apache MINA SSHD, versions < 2.21.0 and 3.0.0-M1 to 3.0.0-M7, may l |
| CVE-2026-145781 | 8.1 | 2026-12-27 | Improper workflow enforcement in component sshd-core in Apache MINA SSHD, versions <= 2.20.1 and 3.0.0-M1 to 3.0.0-M7 ca |
| CVE-2026-160307 | 9.9 | 2026-12-27 | A flaw has been found in Easypanel up to 2.30.0. This affects an unknown part of the file /ws/containerShell of the comp |
| CVE-2026-160308 | 9.9 | 2026-12-27 | A vulnerability has been found in Easypanel up to 2.32.0. This vulnerability affects the function projects.getDockerCont |
| CVE-2026-160309 | 9.9 | 2026-12-27 | A vulnerability was found in Easypanel up to 2.32.0. This issue affects some unknown processing of the file /ws/serviceL |
| CVE-2026-160310 | 9.9 | 2026-12-27 | A vulnerability was determined in Easypanel up to 2.32.0. Impacted is an unknown function of the file /api/upload-code o |
| CVE-2026-160314 | 7.3 | 2026-12-27 | A security flaw has been discovered in SourceCodester Internet Cafe Management System 1.0. The impacted element is the f |
| CVE-2026-160317 | 10.0 | 2026-12-27 | A vulnerability was detected in Tektronix Series DPO up to 2.24.4/2.26.13/2.28.19. Affected is an unknown function of th |
| CVE-2026-160320 | 8.8 | 2026-12-27 | A flaw has been found in QiYou iYouInstaller 7.2.0.187. Affected by this vulnerability is the function sub_140001754 in  |
| CVE-2026-145734 | 7.5 | 2026-12-27 | In HAProxy before 3.4.9, a reachable assertion in the HTTP/3 implementation of allows a remote, unauthenticated attacker |
| CVE-2026-145756 | 7.5 | 2026-12-27 | HAProxy before 3.4.8, when a QUIC listener is configured, allows a remote unauthenticated attacker to cause a denial of  |
| CVE-2026-145758 | 7.5 | 2026-12-27 | HAProxy before 3.4.8 allows a remote unauthenticated attacker to cause a denial of service (process crash) by sending an |
| CVE-2026-145759 | 7.5 | 2026-12-27 | HAProxy before 3.4.8 allows a remote unauthenticated attacker to cause a denial of service (process crash) by sending cr |
| CVE-2026-160325 | 9.9 | 2026-12-27 | A vulnerability was identified in Easypanel up to 2.32.0. This issue affects the function services.wordpress.activatePlu |
| CVE-2026-160464 | 9.9 | 2026-12-28 | A security flaw has been discovered in GL.iNet AR150, SF1200, S1300 and USB150 3.216/3.218. Impacted is an unknown funct |
| CVE-2026-160465 | 9.1 | 2026-12-28 | A weakness has been identified in GL.iNet GL-AR150, GL-S1300, GL-SF1200 and GL-USB150 3.216/3.218. The affected element  |
| CVE-2026-160625 | 8.3 | 2026-12-28 | Aegra-cli before 0.14.1 contains an insecure default configuration vulnerability in the aegra dev command that binds to  |
| CVE-2026-160628 | 8.1 | 2026-12-28 | pH7Builder 1.4.0 before 18.5.0 contains an authentication bypass vulnerability in VerificationCodeFormProcess that trust |
| CVE-2026-160630 | 7.1 | 2026-12-28 | pH7Builder 14.3.6 before 18.6.0 contains a web cache poisoning vulnerability that allows unauthenticated attackers to st |
| CVE-2026-160635 | 8.8 | 2026-12-28 | facileManager before 6.0.11 contains an incorrect authorization vulnerability in fm_users::editUser() that allows authen |
| CVE-2026-160636 | 7.1 | 2026-12-28 | BorgBackup Server before 2.102.5 contains a protection mechanism failure that allows a compromised backup client to perm |
| CVE-2026-160639 | 9.0 | 2026-12-28 | Radar 1.4.4 before 1.21.5 contains a remote code execution vulnerability that allows users who can edit Secrets to run c |
| CVE-2026-93906 | 8.1 | 2026-12-28 | An unbound SQL query in XWiki Task Manager Application before 3.11.0 allows remote attackers to slow down the instance b |
| CVE-2026-138593 | 7.5 | 2026-12-28 | H323 in Pexip Infinity before 42.1 is affected by improper input validation in the signaling implementation that allows  |
| CVE-2026-138594 | 7.5 | 2026-12-28 | Pexip Infinity 41.x through 42.x before 42.1 are affected by improper input validation in the media implementation that  |
| CVE-2026-138595 | 8.2 | 2026-12-28 | Pexip Infinity before 41.2, plus 42.0, is affected by improper input validation in the media implementation that allows  |
| CVE-2026-138596 | 7.5 | 2026-12-28 | Pexip Infinity before 41.2, plus 42.0, is affected by improper input validation in the media implementation that allows  |
| CVE-2026-138597 | 8.1 | 2026-12-28 | Pexip Infinity before 41.2, plus 42.0, is affected by improper access control that allows an administrative user with in |
| CVE-2026-138598 | 7.5 | 2026-12-28 | Pexip Infinity 36.x through 41.x before 41.2, plus 42.0, is affected by improper access control that allows a remote att |
| CVE-2026-138599 | 9.8 | 2026-12-28 | Pexip Infinity before 41.2, plus 42.0, is affected by improper input validation that allows a remote attacker to execute |
| CVE-2026-145753 | 8.3 | 2026-12-28 | Pexip Infinity before 42.1 is affected by improper neutralization of input when rendering chat messages in the legacy we |
| CVE-2026-160650 | 7.1 | 2026-12-28 | jupyter-mcp-server 0.22.1 before 2.2.6 contains a missing authorization vulnerability in the connect_to_jupyter MCP tool |
| CVE-2026-160651 | 10.0 | 2026-12-28 | sshpiper before 1.6.4 contains an authentication bypass vulnerability in the kubernetes and yaml plugins, whose TestPass |
| CVE-2026-160653 | 7.5 | 2026-12-28 | go-libp2p 0.42.0 before 0.54.0 contains a resource limit bypass in the WebTransport listener httpHandler that releases c |
| CVE-2026-160654 | 7.8 | 2026-12-28 | Semantic Notes Vault MCP (obsidian-mcp-plugin) before 0.13.4 contains a code injection vulnerability in ExpressionEvalua |
| CVE-2026-160656 | 8.0 | 2026-12-28 | Dromara Warm-Flow 1.8.6 before 2.1.2 contains an expression language injection vulnerability in SpelHelper.parseExpressi |
| CVE-2026-160657 | 9.8 | 2026-12-28 | Papercut SMTP 8.0.0 before 8.1.1 contains a missing authentication vulnerability in the PUT /api/rules handler that allo |
| CVE-2026-160658 | 8.1 | 2026-12-28 | PegaProx before 1.6.0 contains an authorization bypass vulnerability in update_vm_config_api() and the cdrom route that  |
| CVE-2026-160659 | 7.7 | 2026-12-28 | RustFS 1.0.5 before 1.1.0-preview.1 contains a stored cross-site scripting vulnerability in the Console PDF preview caus |
| CVE-2026-160660 | 7.5 | 2026-12-28 | Etherpad before 3.3.22 on Windows contains a path traversal vulnerability in sanitizeRoot() that allows unauthenticated  |
| CVE-2026-160661 | 7.3 | 2026-12-28 | TREK 5.0.0 before 5.2.0 contains an authentication bypass vulnerability because the email_self_asserted backfill migrati |
| CVE-2026-160662 | 7.2 | 2026-12-28 | Atlantis 0.30.0 before 0.50.0 contains an OS command injection vulnerability in buildCommandString() that allows attacke |
| CVE-2026-160663 | 8.1 | 2026-12-28 | Magic before 24.5.19 contains a path traversal vulnerability in the HTTP client slots that allows authenticated users to |
| CVE-2026-160665 | 7.5 | 2026-12-28 | Magic before 24.5.19 contains an uncontrolled recursion vulnerability in Node.Clone() that allows unauthenticated attack |
| CVE-2026-160666 | 8.8 | 2026-12-28 | Magic before 24.5.19 contains an insufficient session expiration vulnerability in the refresh-ticket endpoint that allow |
| CVE-2026-160667 | 7.7 | 2026-12-28 | Magic before 24.5.19 contains an insufficiently protected credentials vulnerability in the mail plugin helpers that allo |
| CVE-2026-160668 | 7.5 | 2026-12-28 | Magic before 24.5.19 contains a memory allocation with excessive size value vulnerability in the [format] slot that allo |
| CVE-2026-160669 | 7.5 | 2026-12-28 | Magic before 24.5.19 contains an inefficient algorithmic complexity vulnerability in the [html2lambda] and [html2markdow |
| CVE-2026-160672 | 8.8 | 2026-12-28 | Magic before 24.5.19 contains a credential disclosure vulnerability that allows sandboxed Hyperlambda to set arbitrary r |
| CVE-2026-160673 | 8.2 | 2026-12-28 | Magic through 24.5.19 contains a cross-site scripting vulnerability in the dashboard because oidcAuthorizeUrl() in oidc. |
| CVE-2026-160674 | 8.2 | 2026-12-28 | The Magic Cloud OAuth module before 1.0.1 contains a cross-site scripting and open redirect vulnerability in authorize.g |
| CVE-2026-160675 | 9.8 | 2026-12-28 | Magic before 24.5.19 contains an unverified password change vulnerability in the magic.auth.change-password slot that al |
| CVE-2026-160676 | 8.1 | 2026-12-28 | The Magic Cloud MCP module before 1.0.1 contains a missing authorization vulnerability in tools.hl that allows authentic |
| CVE-2026-160677 | 7.5 | 2026-12-28 | Magic before 24.5.19 contains an uncontrolled recursion vulnerability in the [apply] slot, where Transform() in Apply.cs |
| CVE-2026-160678 | 7.5 | 2026-12-28 | Magic before 24.5.19 contains an uncontrolled recursion vulnerability in the [or] and [and] slots that allows unauthenti |
| CVE-2026-160679 | 7.5 | 2026-12-28 | Magic before 24.5.19 contains an uncontrolled recursion vulnerability in lambda expression evaluation that allows unauth |
| CVE-2026-160680 | 7.5 | 2026-12-28 | Magic before 24.5.19 contains an infinite loop vulnerability in the [validators.default] slot that allows unauthenticate |
| CVE-2026-160681 | 7.5 | 2026-12-28 | Magic before 24.5.19 contains an inefficient algorithmic complexity vulnerability in the ** and ! expression iterators,  |
| CVE-2026-160682 | 7.5 | 2026-12-28 | Magic before 24.5.19 contains an allocation of resources without limits vulnerability in the JSON request handler in Req |
| CVE-2026-160684 | 7.5 | 2026-12-28 | Magic before 24.5.19 contains an infinite loop vulnerability in the [yield] slot that allows unauthenticated attackers t |
| CVE-2026-138588 | 7.8 | 2026-12-28 | Pexip Infinity before 41.2, plus 42.0, is affected by improper input validation (for an internal service) that allows a  |
| CVE-2026-138589 | 7.5 | 2026-12-28 | Pexip Infinity before 42.1 is affected by improper input validation in the signaling implementation that allows a remote |
| CVE-2026-138592 | 7.5 | 2026-12-28 | SIP in Pexip Infinity before 42.1 is affected by improper input validation in the signaling implementation that allows a |
| CVE-2026-160487 | 10.0 | 2026-12-28 | A security vulnerability has been detected in TRENDnet TEW-632BRP 1.10B32. Impacted is the function httpd_main of the fi |
| CVE-2026-158844 | 8.1 | 2026-12-28 | A missing authorization vulnerability exists in GROWI. If this vulnerability is exploited, a user with a valid login ses |
| CVE-2026-160494 | 7.3 | 2026-12-28 | A security flaw has been discovered in EricLBuehler mistral.rs up to 0.8.17. Affected by this issue is the function pars |
| CVE-2026-160687 | 7.5 | 2026-12-28 | Geode Server (geode-sdk/server) 0.1.0 before 0.61.4 does not effectively rate-limit the POST /v1/login/github/poll endpo |
| CVE-2026-160688 | 7.1 | 2026-12-28 | Geode Server (geode-sdk/server) 0.56.0 before 0.61.4 re-downloads mod files from their original download URLs during the |
| CVE-2026-160690 | 9.6 | 2026-12-28 | Geode Server (geode-sdk/server) 0.36.0 before 0.61.2 does not verify that a GitHub access token submitted to the POST /v |
| CVE-2026-160691 | 9.0 | 2026-12-28 | Geode Server (geode-sdk/server) 0.39.2 before 0.61.2 treats a GitHub app installation token scoped to a single repositor |
| CVE-2026-160692 | 8.3 | 2026-12-28 | Geode Server (geode-sdk/server) 0.1.0 before 0.61.3 keys GitHub device-flow login attempts by client IP address, and the |
| CVE-2026-86559 | 8.8 | 2026-12-28 | The ZTE ZXSCP 1.0 product contains an unauthenticated interface, enabling attackers to spoof certain camera models to ac |
| CVE-2026-137692 | 8.8 | 2026-12-28 | TTSSH2 provided by TeraTerm Project contains an integer underflow vulnerability in an error handler. If a user connects  |
| CVE-2026-137693 | 8.8 | 2026-12-28 | Tera Term and UTF-8 TeraTerm Pro provided by TeraTerm Project contain an out-of-bounds write vulnerability. If a user co |
| CVE-2026-160694 | 9.1 | 2026-12-28 | ITfoxtec.Identity.Saml2 before 4.23.1 verifies the signature of an HTTP-Redirect binding message over a query string reb |
| CVE-2026-160695 | 8.8 | 2026-12-28 | The local API server in BloopAI Vibe Kanban (npm package vibe-kanban) before 0.1.47 listens on 127.0.0.1 without authent |
| CVE-2026-160696 | 7.1 | 2026-12-28 | In MaxKB before 2.10.11-lts, an incorrect authorization vulnerability in TaskSourceTriggerView.get and TaskSourceTrigger |
| CVE-2026-160600 | 7.3 | 2026-12-28 | A security flaw has been discovered in OpenBMB ChatDev 0.1.0. Affected by this vulnerability is the function create_loca |
| CVE-2026-74924 | 8.2 | 2026-12-28 | The MultiVendorX  WordPress plugin before 5.0.18 does not correctly authorise requests to its host MultiVendorX  WordPre |
| CVE-2026-79628 | 8.2 | 2026-12-28 | The WPFunnels  WordPress plugin before 3.13.0, wpfunnels-pro WordPress plugin before 2.10.0 do not correctly verify that |
| CVE-2026-79711 | 7.5 | 2026-12-28 | The Breeze Cache WordPress plugin before 2.5.14 does not validate a third-party service identifier it extracts from the  |
| CVE-2026-84255 | 9.8 | 2026-12-28 | The PrivateContent Free WordPress plugin before 1.6.0, Private Content WordPress plugin before 9.11.0 do not correctly v |
| CVE-2026-88906 | 8.6 | 2026-12-28 | The File Manager for Google Drive  WordPress plugin before 1.6.8 does not have proper authorisation on one of its file-r |
| CVE-2026-94237 | 7.5 | 2026-12-28 | The Square Gateway for GiveWP by WPExperts WordPress plugin before 1.3.3 does not perform any authorisation, nonce or ca |
| CVE-2026-160603 | 10.0 | 2026-12-28 | A vulnerability was detected in Mercury MAX1500G 1.0_1.0.3_Build_20240624_Rel.41062. This vulnerability affects unknown  |
| CVE-2026-152831 | 7.8 | 2026-12-28 | The Export Objects dialog "Preview" feature could execute code in 5.0.0 and 4.6.0 to 4.6.10 allows code execution |
| CVE-2026-19242 | 7.4 | 2026-12-28 | Use of Hard-coded Credentials vulnerability in Vadi Kurumsal Bilgi Sistemleri Digismart allows Read Sensitive Constants  |
| CVE-2026-155828 | 8.8 | 2026-12-28 | ProxMenux Monitor from 1.2.9 prior to 1.3.1 contains an OS command injection vulnerability in the Borg backup destinatio |
| CVE-2026-140888 | 9.0 | 2026-12-28 | Insufficient encryption controls in HCL Digital Experience Compose could enable user impersonation, including of adminis |
| CVE-2026-140889 | 9.3 | 2026-12-28 | In HCL Digital Experience and HCL Digital Experience Compose, Web Content Manager presentation templates are vulnerable  |
| CVE-2026-160825 | 7.5 | 2026-12-28 | pdf-reader before 2.17.0 contains an improper handling of highly compressed data vulnerability in PDF::Reader::LZW.decod |
| CVE-2026-160826 | 7.4 | 2026-12-28 | WonderCMS before 3.7.2 contains an improper restriction of excessive authentication attempts vulnerability in loginActio |
| CVE-2026-160829 | 8.8 | 2026-12-28 | LuCI luci-app-firewall through 25.12.7 contains a stored cross-site scripting vulnerability in rule_src_txt() that place |
| CVE-2026-160835 | 7.5 | 2026-12-28 | pgwire 0.37.0 through 0.44.0 contains an improper authentication vulnerability in SimpleOidcValidator::validate() that a |
| CVE-2026-160836 | 8.8 | 2026-12-28 | pgwire 0.37.0 through 0.44.0 contains an improper authentication vulnerability in SimpleOidcValidator::validate() that m |
| CVE-2026-160839 | 7.5 | 2026-12-28 | madong-admin through 5.1.6 contains a missing authorization vulnerability in ConfigController::getByGroup() that allows  |
| CVE-2026-160840 | 8.1 | 2026-12-28 | FS PBX before 2.4.0 contains a missing authorization vulnerability in DomainController::bulkDelete() that allows authent |
| CVE-2026-160845 | 7.8 | 2026-12-28 | kafe2 through 2.11.0 contains an unsafe deserialization vulnerability in kafe2/config/__init__.py that loads kafe2.yaml  |
| CVE-2026-160846 | 7.8 | 2026-12-28 | CellProfiler through 4.2.9 contains an unsafe deserialization vulnerability in FilterObjects.load_classifier() that pass |
| CVE-2026-160847 | 8.2 | 2026-12-28 | NASA CryptoLib through 1.5.2 contains an out-of-bounds write vulnerability in Crypto_Key_OTAR() that allows attackers to |
| CVE-2026-160850 | 8.1 | 2026-12-28 | phpxmlrpc before 4.11.8 contains a PHP code injection vulnerability in Wrapper::buildWrapMethodSource() that allows mali |
| CVE-2026-160857 | 7.3 | 2026-12-28 | NUnit Console 3.0.0 through 3.23.0 contains a deserialization of untrusted data vulnerability in TcpChannelUtils.CreateT |
| CVE-2026-160859 | 7.8 | 2026-12-28 | NoteGen before 0.42.0 contains a cross-site scripting vulnerability that allows attackers to run JavaScript because merm |
| CVE-2026-160861 | 8.1 | 2026-12-28 | Baihu Panel 1.1.17 before 1.8.2 contains a missing authentication vulnerability in TravelProxyMiddleware that allows una |
| CVE-2026-160870 | 8.1 | 2026-12-28 | Fusio fusio/impl before 8.10.8 contains an open redirect vulnerability in Identity::redirect() that allows unauthenticat |
| CVE-2026-160872 | 9.8 | 2026-12-28 | Little Backup Box through 1.0.0 contains an OS command injection vulnerability in exec_command() in scripts/cmd.php that |
| CVE-2026-160873 | 9.8 | 2026-12-28 | PCLink before 5.2.1 contains a missing authentication vulnerability in the /ui/pairing routes that allows unauthenticate |
| CVE-2026-160877 | 7.5 | 2026-12-28 | bird-lg-go before 1.5.0 contains an incomplete input restriction in isBirdCommandAllowed() that allows unauthenticated a |
| CVE-2026-160880 | 7.5 | 2026-12-28 | MCP TypeScript SDK 1.10.0 before 1.30.1 and 2.0.0 before 2.1.0 contains a resource allocation without limits vulnerabili |
| CVE-2026-160881 | 7.5 | 2026-12-28 | NanoClaw 2.0.0 before 2.0.15 contains a path traversal vulnerability in extractAttachmentFiles() in src/session-manager. |
| CVE-2026-160883 | 7.6 | 2026-12-28 | Taskosaur before 0.1.3 contains a missing authorization vulnerability in AutomationController that allows any authentica |
| CVE-2026-160887 | 9.6 | 2026-12-28 | Pangolin 1.0.0-beta.9 before 1.26.0 contains an authentication bypass vulnerability in verifyResourceSession() that cach |
| CVE-2026-160888 | 8.5 | 2026-12-28 | Jarvis Registry before asc0.6.0 contains a server-side request forgery vulnerability that allows authenticated low-privi |
| CVE-2026-160889 | 7.5 | 2026-12-28 | Gately before 0.7.7 contains an allocation of resources without limits vulnerability in the STUN UDP forwarder that igno |
| CVE-2026-160890 | 7.4 | 2026-12-28 | dumbproxy before 1.52.5 contains an improper certificate validation vulnerability in TLSFactoryFromURL() that skips serv |
| CVE-2026-160891 | 7.4 | 2026-12-28 | RouteDNS before 1.0.6 contains an improper certificate hostname verification vulnerability in NewDTLSClient() in dtlscli |
| CVE-2026-160897 | 7.4 | 2026-12-28 | Authorizer 2.0.0-rc.1 before 2.5.4 contains an MFA bypass vulnerability that lets attackers obtain challenge sessions fr |
| CVE-2026-160898 | 8.8 | 2026-12-28 | Teable before 2026-12-27T12-44-51Z.4511 contains an authorization bypass vulnerability that allows authenticated users t |
| CVE-2026-159083 | 7.5 | 2026-12-28 | Forge, also called node-forge, is a native implementation of Transport Layer Security in JavaScript. Prior to 1.5.0, pki |
| CVE-2026-159117 | 7.4 | 2026-12-28 | Forge, also called node-forge, is a native implementation of Transport Layer Security in JavaScript. From 1.4.3 until 1. |
| CVE-2026-160913 | 9.9 | 2026-12-28 | Improper link resolution before file access ('link following') in RdiffRepo.fstat() in rdiffweb/core/librdiff.py in ikus |
| CVE-2026-160941 | 7.1 | 2026-12-28 | ToolJet through 4.0.18-lts contains an incorrect authorization vulnerability in defineAppAbility() that grants the RELEA |
| CVE-2026-160946 | 7.5 | 2026-12-28 | msgpack-java jackson-dataformat-msgpack before 0.9.14 contains a resource exhaustion vulnerability in MessagePackParser. |
| CVE-2026-160949 | 7.6 | 2026-12-28 | DRYTRIX TimeTracker 4.1.0 before 5.25.1 contains a missing authorization vulnerability in app/services/workflow_engine.p |
| CVE-2026-160952 | 7.8 | 2026-12-28 | APSW through 3.55.0.0 contains a command injection vulnerability in the shell's .dump command in apsw/shell.py, which wr |
| CVE-2026-160954 | 9.8 | 2026-12-28 | SOGo 2.0.0 before 5.12.13 contains an sql injection vulnerability in recordForEntryWithID: in GCSSessionsFolder.m that a |
| CVE-2026-160955 | 8.8 | 2026-12-28 | Alinto SOGo 2.0.1 before 5.12.13 contains a path traversal vulnerability in draftFolderPath in SOGoDraftObject.m that ap |
| CVE-2026-160956 | 7.5 | 2026-12-28 | SOGo 3.0.0 before 5.12.13 contains a stack-based buffer overflow in initWithDaysAndOccurrences: in SOPE/NGCards/iCalByDa |
| CVE-2026-160960 | 9.1 | 2026-12-28 | TranslateBooksWithLLMs before 1.8.2 contains a path traversal vulnerability in CheckpointManager.delete_checkpoint() tha |
| CVE-2026-152001 | 7.5 | 2026-12-28 | Veraison Services is a set of attestation verification services based on Veraison components. Prior to 0.0.261000, unbou |
| CVE-2026-161164 | 7.4 | 2026-12-28 | Forge, also called node-forge, is a native implementation of Transport Layer Security in JavaScript. Prior to 1.4.6, uti |
| CVE-2026-161175 | 8.8 | 2026-12-28 | python-arango-async is the official asynchronous Python driver for ArangoDB. From 0.0.1 until 1.2.4, StandardCollection. |
| CVE-2026-161176 | 7.5 | 2026-12-28 | Tapflow is a self-hosted platform for streaming iOS and Android simulators. Prior to 0.33.0, the relay's POST /api/v1/au |
| CVE-2026-161178 | 9.9 | 2026-12-28 | Arkeep is a self-hosted backup management tool for multiple servers built on Restic and Rclone. Prior to 0.6.0, an authe |
| CVE-2026-161180 | 9.9 | 2026-12-28 | Borg Backup Server is a GUI manager for multiple Borg endpoints. Prior to 2.94.1, an authenticated non-admin user with a |
| CVE-2026-161183 | 7.5 | 2026-12-28 | Tapflow is a self-hosted platform for streaming iOS and Android simulators. Prior to 0.27.1, relay upload handlers do no |
| CVE-2026-161184 | 8.2 | 2026-12-28 | sshd in OpenSSH before 10.7 sometimes allows ticket substitution attacks by man-in-the-middle attackers between the serv |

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