# Vulnerability Intelligence Report

**Date:** 2026-12-29  
**Generated:** 2026-12-29T16:13:36Z  

---

## Executive Summary

Our environment faces significant exposure from 135 high-severity CVEs and 9 newly added CISA Known Exploited Vulnerabilities (KEVs). Critical concerns include authentication bypass flaws in pgwire, stored XSS in LuCI firewall management, unsafe deserialization in multiple tools, and an out-of-bounds write in NASA CryptoLib. The 9 new KEV additions—spanning SonicWall, Six Apart, Rocket Software, and Quantum products—signal active exploitation in the wild. Immediate patching and compensating controls are required to reduce organizational risk.

---

## Risk Narrative

The threat landscape reflects a broad attack surface spanning web applications, network appliances, authentication systems, and scientific software. Active exploitation of KEV-listed products indicates organized threat actors are targeting common enterprise and infrastructure tools. Authentication weaknesses in pgwire and WonderCMS could expose sensitive data or enable full system compromise. Deserialization flaws in kafe2 and CellProfiler present remote code execution risk in research or operational environments. The NASA CryptoLib buffer overflow introduces integrity risks in cryptographic operations. Collectively, these vulnerabilities increase the likelihood of data breaches, lateral movement, and operational disruption, posing material financial and reputational risk to the organization.

---

## Prioritized Action Items

1. Immediately identify and patch or isolate all systems running SonicWall SMA1000, Six Apart Movable Type, Rocket Software Terminal Emulator, and Quantum CatDV products listed in the new CISA KEV entries, as these are confirmed actively exploited.
2. Prioritize remediation of the pgwire authentication vulnerabilities (CVE-2026-160835, CVE-2026-160836) by upgrading to a patched version, as they allow unauthorized database access.
3. Patch LuCI luci-app-firewall to a version beyond 25.12.7 to eliminate the stored XSS vulnerability that could enable attacker persistence on network devices.
4. Remediate unsafe deserialization vulnerabilities in kafe2 and CellProfiler by updating to patched versions and restricting file input sources to prevent arbitrary code execution.
5. Enforce authentication rate limiting and brute-force protections on WonderCMS and audit all admin interfaces for missing authorization controls identified across madong-admin and FS PBX.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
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
| CVE-2026-161188 | 7.5 | 2026-12-28 | Nginx UI is a web user interface for the Nginx web server. From 2.5.3 until 3.0.0, the authenticated /api/debug router e |
| CVE-2026-161190 | 8.8 | 2026-12-28 | python-arango is the official Python driver for ArangoDB. From 7.6.1 until 8.3.4, build_filter_conditions() in arango/ut |
| CVE-2026-161194 | 7.7 | 2026-12-28 | Cube is a semantic layer for building data applications. Prior to 1.4.4, 1.6.70, and 1.7.12 on their respective release  |
| CVE-2026-161196 | 7.7 | 2026-12-28 | Cube is a semantic layer for building data applications. Prior to 1.4.4, 1.6.70, and 1.7.12 on their respective release  |
| CVE-2026-161198 | 7.7 | 2026-12-28 | Cube is a semantic layer for building data applications. Prior to 1.4.4, 1.6.70, and 1.7.12 on their respective release  |
| CVE-2026-120028 | 7.0 | 2026-12-28 | The eSPI syscall verification handlers in drivers/espi/espi_handlers.c copied the caller's packet structure into a kerne |
| CVE-2026-120029 | 8.8 | 2026-12-28 | The k_pipe_init() system call verifier z_vrfy_k_pipe_init() in kernel/pipe.c checks only that the calling thread can wri |
| CVE-2026-120030 | 7.8 | 2026-12-28 | On arm64, private_map() in arch/arm64/core/mmu.c builds a memory domain's private mapping for a memory partition (arch_m |
| CVE-2026-160785 | 7.5 | 2026-12-28 | DStarRepeater prior to commit 0a6760d contains an infinite loop vulnerability in the repeater threads' network frame pro |
| CVE-2026-161203 | 7.5 | 2026-12-28 | ArangoDB is a native multi-model database for documents, graphs, and key-values. Prior to 3.12.12, the HTTP/2 request pa |
| CVE-2026-160777 | 9.8 | 2026-12-28 | HaloPSA prior to 2.250.115, and beta builds prior to 2.264.9, contains an authentication bypass vulnerability in the /ap |
| CVE-2026-160778 | 8.1 | 2026-12-28 | HaloPSA prior to 2.250.115, and beta builds prior to 2.264.9, contains a missing authorization vulnerability in the anon |
| CVE-2026-161185 | 7.7 | 2026-12-28 | Nginx UI is a web user interface for the Nginx web server. Prior to 2.9.0, the TestHealthCheck endpoint at POST /api/sit |
| CVE-2026-161211 | 9.8 | 2026-12-28 | The Nu Html Checker (vnu) checks HTML, CSS, and SVG documents for conformance. Prior to 26.12.22, web-service deployment |
| CVE-2026-161254 | 7.1 | 2026-12-28 | ArangoDB is a native multi-model database for documents, graphs, and key-values. Prior to 3.12.12, DELETE /_db/<db>/_api |
| CVE-2026-161262 | 9.9 | 2026-12-28 | ArangoDB is a native multi-model database for documents, graphs, and key-values. From 3.12.0 until 3.12.10, requests und |
| CVE-2026-161265 | 8.1 | 2026-12-28 | ArangoDB is a native multi-model database for documents, graphs, and key-values. From 3.12.0 until 3.12.13, encoding::lz |
| CVE-2026-161268 | 9.9 | 2026-12-28 | ArangoDB is a native multi-model database for documents, graphs, and key-values. Prior to 3.12.12, Foxx management actio |
| CVE-2026-161269 | 9.8 | 2026-12-28 | ArangoDB is a native multi-model database for documents, graphs, and key-values. From 3.12.8 until 3.12.11, ES256 JWT fo |
| CVE-2026-161273 | 9.9 | 2026-12-28 | ArangoDB is a native multi-model database for documents, graphs, and key-values. Prior to 3.12.9, self-hosted deployment |
| CVE-2026-161277 | 8.1 | 2026-12-28 | ArangoDB is a native multi-model database for documents, graphs, and key-values. Prior to 3.12.12, including affected 3. |
| CVE-2026-161278 | 7.1 | 2026-12-28 | ArangoDB is a native multi-model database for documents, graphs, and key-values. Prior to 3.12.13, the default database- |
| CVE-2026-161279 | 8.1 | 2026-12-28 | ArangoDB is a native multi-model database for documents, graphs, and key-values. From 3.12.5 until 3.12.10.1, the access |
| CVE-2026-161280 | 8.1 | 2026-12-28 | ArangoDB is a native multi-model database for documents, graphs, and key-values. From 3.12.0 until 3.12.10, Foxx service |
| CVE-2026-161281 | 9.9 | 2026-12-28 | ArangoDB is a native multi-model database for documents, graphs, and key-values. Prior to 3.12.11, POST /_api/tasks acce |
| CVE-2026-161284 | 7.4 | 2026-12-28 | Forge, also called node-forge, is a native implementation of Transport Layer Security in JavaScript. Prior to 1.4.6, a f |
| CVE-2026-161286 | 7.4 | 2026-12-28 | Forge, also called node-forge, is a native implementation of Transport Layer Security in JavaScript. Prior to 1.4.6, for |
| CVE-2026-160790 | 7.5 | 2026-12-28 | MikoPBX through 2026.11.1 contains an unauthenticated path traversal vulnerability in the /pbxcore/api/cdr/v2/playback e |
| CVE-2026-161287 | 7.5 | 2026-12-28 | Forge, also called node-forge, is a native implementation of Transport Layer Security in JavaScript. In 1.4.5, pki.verif |
| CVE-2026-161288 | 7.4 | 2026-12-28 | Forge, also called node-forge, is a native implementation of Transport Layer Security in JavaScript. From 1.4.3 until 1. |
| CVE-2026-161290 | 7.4 | 2026-12-28 | Forge, also called node-forge, is a native implementation of Transport Layer Security in JavaScript. From 1.4.3 until 1. |
| CVE-2026-161291 | 7.5 | 2026-12-28 | Forge, also called node-forge, is a native implementation of Transport Layer Security in JavaScript. Prior to 1.4.5, asn |
| CVE-2026-161292 | 7.5 | 2026-12-28 | Forge, also called node-forge, is a native implementation of Transport Layer Security in JavaScript. Prior to 1.4.5, pkc |
| CVE-2026-161304 | 7.5 | 2026-12-28 | Forge, also called node-forge, is a native implementation of Transport Layer Security in JavaScript. Prior to 1.4.5, RSA |
| CVE-2026-161318 | 7.4 | 2026-12-28 | Forge, also called node-forge, is a native implementation of Transport Layer Security in JavaScript. From 1.4.3 until 1. |
| CVE-2026-161319 | 7.4 | 2026-12-28 | Forge, also called node-forge, is a native implementation of Transport Layer Security in JavaScript. From 1.4.3 until 1. |
| CVE-2026-161320 | 7.4 | 2026-12-28 | Forge, also called node-forge, is a native implementation of Transport Layer Security in JavaScript. Prior to 1.4.5, pki |
| CVE-2026-147839 | 8.8 | 2026-12-29 | The GUI TLS listener requires a client certificate. It trusts Client.CaCertificate and also every CA in Client.Crypto.Ro |
| CVE-2026-161331 | 8.8 | 2026-12-29 | Slidev through 53.5.2 contains a cross-site request forgery vulnerability that allows remote attackers to overwrite slid |
| CVE-2026-161333 | 7.5 | 2026-12-29 | MCPHub Desktop through 26.11.25 contains a hard-coded cryptographic key vulnerability because the Tauri updater private  |
| CVE-2026-161340 | 8.8 | 2026-12-29 | Twenty before 2.38.0 contains a privilege escalation vulnerability in ApiKeyResolver that allows workspace members to bi |
| CVE-2026-161346 | 7.5 | 2026-12-29 | Namingo Registrar before 1.2.12 contains a missing release of resource vulnerability in whois/start_whois.php that allow |
| CVE-2026-161347 | 9.1 | 2026-12-29 | Unmark before 2026.2 contains an SQL injection vulnerability in Plain_Controller::getUserInfo() that allows unauthentica |
| CVE-2026-161348 | 7.1 | 2026-12-29 | Unmark 2020.1 before 2026.2 contains an authorization bypass vulnerability in Marks::edit() that allows authenticated us |
| CVE-2026-161349 | 8.8 | 2026-12-29 | Cua before 0.36.3 contains a command injection vulnerability in rootfs::build_ext4() that allows attackers to inject deb |
| CVE-2026-161350 | 7.9 | 2026-12-29 | Cua before 0.36.5 contains a path traversal vulnerability in Vfs::rename() of the cua-volume crate that allows guest pri |
| CVE-2026-161353 | 8.5 | 2026-12-29 | langchain4j-aideepin before 3.34.0 contains a server-side request forgery vulnerability in HttpRequestNode.onProcess() t |
| CVE-2026-161354 | 7.5 | 2026-12-29 | NewsBlur before commit d11247aad9bdb1c5cf07ce0ddf1ed76863e66537 contains an authorization bypass vulnerability in starre |
| CVE-2026-161355 | 8.6 | 2026-12-29 | Tunarr before 2026.12.1 contains an insufficiently protected credentials vulnerability that allows unauthenticated attac |
| CVE-2026-161356 | 9.8 | 2026-12-29 | DRYTRIX TimeTracker 5.20.0 before 5.23.0 contains an authentication bypass vulnerability in the login() view of app/rout |
| CVE-2026-161359 | 7.5 | 2026-12-29 | Papercut SMTP 8.0.0 before 8.1.2 contains an information disclosure vulnerability that allows unauthenticated attackers  |
| CVE-2026-161360 | 8.1 | 2026-12-29 | 2FAuth 9.0.1 before 9.0.2 contains an incorrect authorization vulnerability that allows holders of refused personal acce |
| CVE-2026-161361 | 7.5 | 2026-12-29 | getID3 before 1.9.29 contains an allocation of resources without limits vulnerability in its ASF parser and FLV AMFReade |
| CVE-2026-161362 | 8.1 | 2026-12-29 | Langroid 0.65.7 before 0.70.6 contains an incorrect authorization vulnerability in TaskTool._set_up_task() that enables  |
| CVE-2026-156984 | 9.6 | 2026-12-29 | The debug server under /debug/ is limited to root-org SERVER_ADMIN users. The server displays a number of debug "profile |
| CVE-2026-161408 | 8.7 | 2026-12-29 | Koillection before 1.9.0 allows stored cross-site scripting (XSS) in lightbox captions on shared item and signature page |
| CVE-2026-161409 | 7.7 | 2026-12-29 | Koillection before 1.9.0 allows server-side request forgery (SSRF) through redirects in the browser-based item scraper.  |
| CVE-2026-159840 | 8.5 | 2026-12-29 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Code for Recovery  |
| CVE-2026-159411 | 8.0 | 2026-12-29 | Cross-Site Request Forgery (CSRF) vulnerability in WP User Manager WP User Manager wp-user-manager allows Cross Site Req |
| CVE-2026-161467 | 7.5 | 2026-12-29 | The MeetingHub developed by HAMASTAR Technology has a Sensitive Data Exposure vulnerability. Unauthenticated remote atta |
| CVE-2026-161468 | 7.5 | 2026-12-29 | The MeetingHub developed by HAMASTAR Technology has a SQL Injection vulnerability. Unauthenticated remote attackers can  |
| CVE-2026-161469 | 9.8 | 2026-12-29 | The MeetingHub developed by HAMASTAR Technology has a Use of Hard-coded Cryptographic Key vulnerability. Unauthenticated |
| CVE-2026-155691 | 7.5 | 2026-12-29 | In proxygen prior to v2026.12.28.00, insufficient limits on retained transaction state in the non-coroutine HTTP/2 serve |
| CVE-2026-161543 | 8.1 | 2026-12-29 | cbitstruct before 1.2.2 contains an out-of-bounds read and write vulnerability in the unpack_from(), pack_into() and byt |
| CVE-2026-161548 | 8.3 | 2026-12-29 | REDCELL before 0.23.0 contains a default credentials vulnerability in its production docker-compose.yml that sets the Po |
| CVE-2026-161551 | 8.8 | 2026-12-29 | RedAmon 3.2.0 before 8.1.1 contains an argument injection vulnerability in nmap_scan.py that allows authenticated users  |
| CVE-2026-161552 | 8.2 | 2026-12-29 | Aralez before 0.96.2 contains an authentication bypass vulnerability in get_host() route selection that matches routes o |
| CVE-2026-161555 | 8.2 | 2026-12-29 | OpenClaw through 2026.12.23 contains an improper access control vulnerability in OpenShellFsBridge that allows sandboxed |
| CVE-2026-161556 | 9.0 | 2026-12-29 | Multica Desktop through 0.19.0 contains an origin validation vulnerability in createRendererWebPreferences() that disabl |
| CVE-2026-161557 | 8.8 | 2026-12-29 | Multica through 0.19.0 contains an incorrect authorization vulnerability in rerunIssue() that allows authenticated works |
| CVE-2026-161558 | 8.8 | 2026-12-29 | Gmail-MCP-Server 1.1.10 through 1.1.11 contains a path traversal vulnerability in the download_attachment tool handler t |
| CVE-2026-161559 | 7.0 | 2026-12-29 | godot-mcp through 0.1.1 contains an unsafe reflection vulnerability in godot_operations.gd that allows attackers to exec |
| CVE-2026-161562 | 7.8 | 2026-12-29 | ModelScope through 1.40.3 contains an unsafe deserialization vulnerability in the MTCNN face detection model, whose PNet |
| CVE-2026-161564 | 7.8 | 2026-12-29 | SpeechBrain through 1.1.2 contains an unsafe deserialization vulnerability in MiniBatchKMeansSklearn.load() that allows  |
| CVE-2026-161565 | 7.8 | 2026-12-29 | OCELOT through 26.6.1 contains an unsafe deserialization vulnerability in read_field_file() in ocelot/optics/wave.py tha |
| CVE-2026-161566 | 7.5 | 2026-12-29 | MQTT.js 5.6.0 before 5.18.0 contains an improper input validation vulnerability in MQTT 5 CONNACK handling that allows m |
| CVE-2026-161567 | 9.8 | 2026-12-29 | Magic before 24.5.10 contains an incorrect authorization vulnerability in the Hyperlambda whitelist sandbox because the  |
| CVE-2026-161571 | 9.8 | 2026-12-29 | Manage My Damn Life 0.10.5 before 0.11.1 contains a weak password recovery vulnerability in otpIsValid() that validates  |
| CVE-2026-161572 | 7.1 | 2026-12-29 | OpenGRC before 1.1.0 contains a missing authorization vulnerability in Filament admin panel actions that declare no requ |
| CVE-2026-161865 | 7.8 | 2026-12-29 | FFmpeg 0.11 through 9.1 contains a heap out-of-bounds read and write vulnerability in the YUV420P processing of the colo |
| CVE-2026-161866 | 7.8 | 2026-12-29 | FFmpeg 3.1 through 9.1 contains a heap out-of-bounds read and write vulnerability in filter_frame() in libavfilter/vf_fi |
| CVE-2026-161872 | 7.5 | 2026-12-29 | PhoneBox before 0.13.3 contains a UI misrepresentation vulnerability in phone permission cards for AI coding-agent reque |
| CVE-2026-161874 | 7.0 | 2026-12-29 | PhoneBox 0.11.8 before 0.13.4 contains a fail-open owner check in LocalPeer.DecideAsync() that allows local attackers to |
| CVE-2026-161875 | 7.5 | 2026-12-29 | Skyphone before 0.3.5 contains an OS command injection vulnerability in launch_app() that allows attackers to run shell  |
| CVE-2026-161882 | 7.1 | 2026-12-29 | MailFlow before 4.8.1 contains an improper authentication vulnerability that allows invited users to hijack SSO identiti |
| CVE-2026-161884 | 7.4 | 2026-12-29 | vutuv 7.76.0 before commit e85a67df contains an authentication bypass vulnerability that allows unauthenticated attacker |
| CVE-2026-161886 | 7.5 | 2026-12-29 | Jimp before 2.4.0 contains an allocation of resources without limits vulnerability in the @jimp/js-png and @jimp/js-ico  |
| CVE-2026-82515 | 9.8 | 2026-12-29 | Pulumi MCP Server (@pulumi/mcp-server) from 0.1.6 and prior to 0.3.0 contains a missing authentication vulnerability in  |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-152654 | SonicWall / SMA1000 Appliances | 2026-12-28 | 2026-12-31 | Unknown |
| CVE-2026-139968 | Six Apart / Movable Type | 2026-12-28 | 2026-12-31 | Unknown |
| CVE-2026-155261 | Rocket Software / Rocket Terminal Emulator | 2026-12-28 | 2026-12-31 | Unknown |
| CVE-2026-156442 | Quantum / CatDV | 2026-12-23 | 2026-12-26 | Unknown |
| CVE-2026-156441 | Quantum / CatDV | 2026-12-23 | 2026-12-26 | Unknown |
| CVE-2026-125615 | Six Apart / Movable Type | 2026-12-23 | 2026-12-26 | Unknown |
| CVE-2026-144980 | Six Apart / Movable Type | 2026-12-23 | 2026-12-26 | Unknown |
| CVE-2026-138442 | ServiceNow / ServiceNow AI Platform | 2026-12-22 | 2026-12-25 | Unknown |
| CVE-2026-145459 | Apple / iOS and iPadOS | 2026-12-22 | 2026-12-25 | Unknown |

---

*Total entries in CISA KEV catalog: 1870*