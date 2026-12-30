# Vulnerability Intelligence Report

**Date:** 2026-12-30  
**Generated:** 2026-12-30T15:57:09Z  

---

## Executive Summary

Our environment faces significant exposure from 225 high-severity CVEs, predominantly affecting the Linux kernel, with CVSS scores ranging from 7.0 to 8.4. Key vulnerabilities include stack out-of-bounds access, network tunnel header issues, and KVM hypervisor flaws. Additionally, 11 new entries were added to the CISA Known Exploited Vulnerabilities catalog this week, including actively exploited flaws in SonicWall SMA1000 appliances and GLPI project software. While no monitored CVEs currently match the KEV catalog, the volume of high-severity kernel vulnerabilities and new KEV additions demand immediate attention to prevent potential system compromise, privilege escalation, and network disruption.

---

## Risk Narrative

The current threat landscape presents compounding risk across infrastructure and application layers. The 225 high-severity Linux kernel CVEs expose core system functions including networking, GPU drivers, SMB clients, and hypervisor operations, creating pathways for privilege escalation, denial of service, and memory corruption. The 11 new CISA KEV entries signal active, real-world exploitation, particularly concerning for organizations using SonicWall remote access appliances and GLPI IT management platforms. Exploitation of these vulnerabilities could result in unauthorized access, data exfiltration, and operational disruption. The absence of current KEV matches among monitored CVEs is a temporary safeguard, not a signal of safety, given the rapid pace at which newly disclosed vulnerabilities enter active exploitation cycles.

---

## Prioritized Action Items

1. Immediately audit your environment for SonicWall SMA1000 appliances and apply vendor patches or mitigations due to active exploitation confirmed by CISA.
2. Prioritize patching CVE-2026-161637 (CVSS 8.4) and CVE-2026-161656 (CVSS 8.1), the highest-severity Linux kernel vulnerabilities, across all affected systems within 72 hours.
3. Conduct an emergency inventory of all Linux kernel versions in production and establish an accelerated patch cycle to remediate all 225 high-severity CVEs.
4. Assess exposure to GLPI and Nu.Validator deployments and apply available patches immediately given their inclusion in the CISA KEV catalog.
5. Establish continuous KEV catalog monitoring with automated alerting to ensure any future overlap between monitored CVEs and known exploited vulnerabilities triggers an immediate incident response workflow.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-161322 | 7.5 | 2026-12-29 | eProsima Fast DDS is a C++ implementation of the DDS (Data Distribution Service) standard of the OMG (Object Management  |
| CVE-2026-161628 | 7.4 | 2026-12-29 | In the Linux kernel, the following vulnerability has been resolved:

gpio: keep the chip reference when deferred setup f |
| CVE-2026-161637 | 8.4 | 2026-12-29 | In the Linux kernel, the following vulnerability has been resolved:

gpiolib: fix stack out-of-bounds access in gpiochip |
| CVE-2026-161640 | 7.5 | 2026-12-29 | In the Linux kernel, the following vulnerability has been resolved:

smb: client: unlock reconnect_mutex before putting  |
| CVE-2026-161656 | 8.1 | 2026-12-29 | In the Linux kernel, the following vulnerability has been resolved:

net: make room for the tunnel header in skb_segment |
| CVE-2026-161667 | 7.8 | 2026-12-29 | In the Linux kernel, the following vulnerability has been resolved:

memstick: rtsx_usb_ms: disable poll_card work on re |
| CVE-2026-161680 | 7.7 | 2026-12-29 | In the Linux kernel, the following vulnerability has been resolved:

drm/vmwgfx: avoid underflow when stripping short Gu |
| CVE-2026-161688 | 7.5 | 2026-12-29 | In the Linux kernel, the following vulnerability has been resolved:

smb: client: don't fail writeback preparation if th |
| CVE-2026-161715 | 7.0 | 2026-12-29 | In the Linux kernel, the following vulnerability has been resolved:

netfilter: conntrack: prevent helper extension relo |
| CVE-2026-161722 | 7.8 | 2026-12-29 | In the Linux kernel, the following vulnerability has been resolved:

KVM: x86/xen: Pin kvm->mm prior to borrowing mm whe |
| CVE-2026-161937 | 7.8 | 2026-12-29 | Kitware MetaIO before commit 0202161 contains an out-of-bounds write vulnerability in MetaObject::M_Read() and MET_InitR |
| CVE-2026-161938 | 7.6 | 2026-12-29 | msgraphfs before 0.5.1 contains an improper encoding vulnerability in _path_to_url(), _touch() and upload session code t |
| CVE-2026-161940 | 7.3 | 2026-12-29 | Operately before 1.12.0 contains a stored cross-site scripting vulnerability that allows authenticated company members t |
| CVE-2026-161942 | 7.1 | 2026-12-29 | NSQ nsqadmin through 1.3.0 contains a cross-site request forgery vulnerability in createTopicChannelHandler() and topicC |
| CVE-2026-161950 | 7.4 | 2026-12-29 | Twenty before 2.36.0 contains an improper authentication vulnerability in AuthService.checkAccessForSignIn() that grants |
| CVE-2026-161952 | 7.2 | 2026-12-29 | Nebulynk before 0.8.6 contains a privilege escalation vulnerability that allows authenticated users with create_invites  |
| CVE-2026-161953 | 7.1 | 2026-12-29 | Nebulynk before 0.8.6 contains a missing authorization vulnerability in the channels service join method that allows aut |
| CVE-2026-161962 | 7.2 | 2026-12-29 | eProsima Fast DDS is a C++ implementation of the DDS (Data Distribution Service) standard of the OMG (Object Management  |
| CVE-2026-151210 | 7.3 | 2026-12-29 | Incorrect default permissions on the configuration file directory in Simplight SCADA 5 before 5.2.0.1565 allow a local l |
| CVE-2026-161293 | 7.3 | 2026-12-29 | Rocket Terminal Emulator Web Edition (RTE Web) and Rocket Web Deployment Manager (WDM) allow a remote, unauthenticated a |
| CVE-2026-161294 | 7.3 | 2026-12-29 | Rocket Terminal Emulator Web Edition (RTE Web) and Rocket Web Deployment Manager (WDM) allow a remote, unauthenticated a |
| CVE-2026-161965 | 8.6 | 2026-12-29 | ReactNative Run serves React Native examples. Prior to 0.4.0, reactnative-esm ran `npm install` and `bun install` of use |
| CVE-2026-161995 | 8.8 | 2026-12-29 | Taskosaur before 0.1.5 contains an authorization bypass vulnerability in ProjectInboxService.updateInbox() that allows r |
| CVE-2026-161996 | 7.5 | 2026-12-29 | Taskosaur before 0.1.5 contains a privilege escalation vulnerability that allows VIEWER-role members to obtain secret in |
| CVE-2026-162000 | 9.8 | 2026-12-29 | upload-server-1 through 3.0.0 contains a missing authentication vulnerability in backend/application.ts that leaves the  |
| CVE-2026-162003 | 9.1 | 2026-12-29 | HentaiPark 0.14.5 before 0.17.3 contains an authentication bypass vulnerability in the Web build API server because the  |
| CVE-2026-162005 | 7.5 | 2026-12-29 | pygeoapi before 0.25.0 contains an sql injection vulnerability in OGRProvider.query() that allows unauthenticated attack |
| CVE-2026-73684 | 8.8 | 2026-12-29 | Xorcom CompletePBX before 5.4.1 contains an OS command injection vulnerability in the phonebook click-to-dial feature th |
| CVE-2026-73685 | 7.2 | 2026-12-29 | Xorcom CompletePBX before 5.4.1 contains an OS command injection vulnerability in the System Settings timezone field tha |
| CVE-2026-73686 | 7.5 | 2026-12-29 | Xorcom CompletePBX before 5.4.1 contains an OS command injection vulnerability in the register_license API endpoint that |
| CVE-2026-73687 | 7.5 | 2026-12-29 | Xorcom CompletePBX before 5.4.1 contains an information disclosure vulnerability in the phonebook provisioning URL that  |
| CVE-2026-161499 | 9.9 | 2026-12-29 | A vulnerability was detected in Netis WF2419E 2.2.40982/3.2.40537. This issue affects the function network_test_sh of th |
| CVE-2026-161500 | 7.3 | 2026-12-29 | A flaw has been found in Chanjet CRM 1.0. Impacted is an unknown function of the file /tools/exporthelp.php. This manipu |
| CVE-2026-162048 | 7.5 | 2026-12-29 | node-tar is a tar archive manipulation library for Node.js. From 8.0.0 until 8.1.5, codecStream in src/server/codecs.ts  |
| CVE-2026-162092 | 7.1 | 2026-12-29 | node-tar is a tar archive manipulation library for Node.js. From 8.0.0 until 8.1.4, ReadEntry.arrayBuffer() and ReadEntr |
| CVE-2026-160792 | 7.5 | 2026-12-29 | NUglify before 1.24.2 contains a regular expression denial of service vulnerability in the CSS scanner that allows attac |
| CVE-2026-160793 | 7.5 | 2026-12-29 | NUglify before 1.24.2 contains an uncontrolled recursion vulnerability in the CSS parser that allows attackers who can s |
| CVE-2026-160794 | 7.5 | 2026-12-29 | NUglify before 1.24.2 contains an uncontrolled recursion vulnerability in the JavaScript parser that allows attackers wh |
| CVE-2026-160795 | 7.5 | 2026-12-29 | SOPE through 5.12.14, the application server framework used by SOGo, contains a path traversal vulnerability in the web  |
| CVE-2026-160796 | 7.1 | 2026-12-29 | SellYourSaas prior to commit 10a487b contains an OS command injection vulnerability in scripts/master_move_instance.php  |
| CVE-2026-162050 | 7.4 | 2026-12-29 | dj-rest-auth 7.2.0 before 7.3.2 contains an authentication bypass by capture-replay vulnerability in TOTP.validate_code( |
| CVE-2026-162051 | 9.8 | 2026-12-29 | NocoBase @nocobase/plugin-ai 2.1.0 before 2.2.66 contains a missing authorization vulnerability that allows logged-in us |
| CVE-2026-162052 | 7.8 | 2026-12-29 | Logseq through 2.0.4 exposes a dangerous method via call-api in sci.cljs that allows attackers to invoke privileged wind |
| CVE-2026-162056 | 8.8 | 2026-12-29 | PGYER CodeFever before commit 665d40d contains an OS command injection vulnerability in GitCommand::getCommitList() that |
| CVE-2026-162057 | 7.1 | 2026-12-29 | Magpie 0.1.4629 before 0.1.7844 contains a missing authorization vulnerability in the MCP router's run_code tool that le |
| CVE-2026-162058 | 7.4 | 2026-12-29 | Nebulynk before 0.8.6 contains an authentication bypass vulnerability in backend/src/authentication.js that exposes the  |
| CVE-2026-162059 | 8.1 | 2026-12-29 | Skyvern before 1.0.60 contains an incomplete denylist vulnerability in is_safe_script_code() that allows authenticated u |
| CVE-2026-162061 | 7.5 | 2026-12-29 | S3Proxy 4.2.0 before 4.4.0 contains an uncontrolled resource allocation vulnerability in ChunkedInputStream that allows  |
| CVE-2026-162062 | 8.1 | 2026-12-29 | Krayin CRM before 2.2.9 contains a password reset poisoning vulnerability that allows unauthenticated attackers to hijac |
| CVE-2026-162065 | 9.8 | 2026-12-29 | jiuwenswarm through 0.2.11 contains a missing authentication vulnerability in the JiuwenBox sandbox server, which listen |
| CVE-2026-162071 | 7.5 | 2026-12-29 | AstronRPA through 1.1.9 contains a code injection vulnerability in the astronverse-cua computer-use agent that allows at |
| CVE-2026-162076 | 8.1 | 2026-12-29 | Rasa through 3.6.21 contains a path traversal vulnerability in _pull_model_and_fingerprint() in rasa/core/agent.py that  |
| CVE-2026-162078 | 9.8 | 2026-12-29 | UVdesk core-framework through 1.1.7 contains a path traversal vulnerability in TicketService::saveThreadEmailAttachments |
| CVE-2026-162079 | 7.6 | 2026-12-29 | UVdesk core-framework through 1.1.7 contains a missing authorization vulnerability that allows authenticated non-adminis |
| CVE-2026-162081 | 7.4 | 2026-12-29 | CoAI through 4.0.0 contains an improper certificate validation vulnerability in newClient() in utils/net.go that disable |
| CVE-2026-162082 | 8.8 | 2026-12-29 | gh-dash through 4.28.1 contains an OS command injection vulnerability in runCustomIssueCommand() and runCustomCommand()  |
| CVE-2026-162083 | 7.1 | 2026-12-29 | Mapas Culturais 7.6.0 before 7.9.2 contains a missing authorization vulnerability in the OpportunityWorkplan Workplan co |
| CVE-2026-162103 | 8.1 | 2026-12-29 | HTML Minifier is an HTML minifier written in JavaScript. Prior to 5.6.4, HTML Minifier could create template delimiters  |
| CVE-2026-160797 | 8.8 | 2026-12-29 | Simple Client Dashboard (WordPress plugin webmaster-user-role) through 2.1.7.30 contains a privilege escalation vulnerab |
| CVE-2026-161295 | 8.1 | 2026-12-29 | Rocket Terminal Emulator Web Edition (RTE Web) and Rocket Web Deployment Manager (WDM) store a hard-coded secret service |
| CVE-2026-161296 | 7.3 | 2026-12-29 | Rocket Terminal Emulator Web Edition (RTE Web) and Rocket Web Deployment Manager (WDM) disables authentication by defaul |
| CVE-2026-162110 | 7.5 | 2026-12-29 | HTML Minifier is a highly effective, configurable, and well-tested web page minifier. Prior to 5.6.1, HTML Minifier uses |
| CVE-2026-54392 | 8.8 | 2026-12-29 | FirstWave NMIS before 9.7.0 contains an OS command injection vulnerability in the SMS notification module (lib/Notify/sm |
| CVE-2026-56108 | 8.8 | 2026-12-29 | FirstWave NMIS before 9.7.0 contains an OS command injection vulnerability in the fping_loop() function of the nmisd dae |
| CVE-2026-56110 | 8.8 | 2026-12-29 | FirstWave NMIS before 9.7.0 contains an OS command injection vulnerability in the netsend escalation method of process_e |
| CVE-2026-58117 | 8.8 | 2026-12-29 | FirstWave NMIS before 9.7.0 contains an OS command injection vulnerability in port-based service monitoring in lib/NMISN |
| CVE-2026-161297 | 7.3 | 2026-12-29 | Rocket Terminal Emulator Web Edition (RTE Web) and Rocket Web Deployment Manager (WDM) disables authentication by defaul |
| CVE-2026-161299 | 7.6 | 2026-12-29 | Rocket Terminal Emulator Web Edition (RTE Web) and Rocket Web Deployment Manager (WDM) allow directory traversal via cer |
| CVE-2026-161300 | 7.6 | 2026-12-29 | Rocket Terminal Emulator Web Edition (RTE Web) and Rocket Web Deployment Manager (WDM) allow directory traversal via 'de |
| CVE-2026-161302 | 9.1 | 2026-12-29 | Rocket Terminal Emulator Web Edition (RTE Web) and Rocket Web Deployment Manager (WDM) allows an unauthenticated user to |
| CVE-2026-161303 | 7.3 | 2026-12-29 | Rocket Terminal Emulator Web Edition (RTE Web) and Rocket Web Deployment Manager (WDM) uses a hard-coded JWT signing key |
| CVE-2026-162118 | 7.0 | 2026-12-29 | Vite+ is a unified toolchain and entry point for web development. From 0.1.0 until 1.12.0, npm could forward an untruste |
| CVE-2026-162119 | 7.8 | 2026-12-29 | Vite+ is a unified toolchain and entry point for web development. From 0.2.2 until 1.11.1, detectPackageMetadata() in pa |
| CVE-2026-162142 | 7.8 | 2026-12-29 | Vite+ is a unified toolchain and entry point for web development. From 0.1.0 until 1.11.1, Vite+ stored package-manager  |
| CVE-2026-162169 | 7.8 | 2026-12-29 | Vite+ is a unified toolchain and entry point for web development. From 0.1.15 until 1.11.1, dynamic completion for vp ru |
| CVE-2026-162180 | 7.8 | 2026-12-29 | Vite+ is a unified toolchain and entry point for web development. From 1.2.0 until 1.11.1, the global vp CLI used a proj |
| CVE-2026-34418 | 7.5 | 2026-12-29 | MikoPBX Core from 2026.1.223 before 2026.6.34 contains a missing authorization vulnerability in the public cdr:playback  |
| CVE-2026-61522 | 9.8 | 2026-12-29 | cohere-terrarium through 1.0.1 contains a sandbox escape vulnerability in its Pyodide-based Python sandbox that allows a |
| CVE-2026-65691 | 9.8 | 2026-12-29 | Microweber CMS before 2.0.21 contains an unsafe reflection vulnerability in the /api/{all} route handled by ApiControlle |
| CVE-2026-66726 | 8.8 | 2026-12-29 | Shuffle through 2.3.0 contains a missing authorization vulnerability in the user registration and password change endpoi |
| CVE-2026-89014 | 9.8 | 2026-12-29 | DrayTek VigorAP 805, 905, and 962C running DrayOS5 firmware before 5.1.2 contain an unauthenticated OS command injection |
| CVE-2026-89015 | 9.8 | 2026-12-29 | DrayTek VigorAP 805, 905, and 962C running DrayOS5 firmware before 5.1.2 contain an authentication bypass vulnerability  |
| CVE-2026-89016 | 7.2 | 2026-12-29 | DrayTek VigorAP 805, 905, and 962C running DrayOS5 firmware before 5.1.2 contain an OS command injection vulnerability i |
| CVE-2026-162146 | 7.5 | 2026-12-29 | Needle before 2.9.2, 3.0.0 before 3.5.3, and 4.0.0 before 4.0.1 contains an uncaught exception in send_request() in lib/ |
| CVE-2026-162147 | 7.5 | 2026-12-29 | Needle before 2.9.2, 3.0.0 before 3.5.3, and 4.0.0 before 4.0.1 contains an uncaught exception in the send_request() res |
| CVE-2026-162148 | 7.4 | 2026-12-29 | Needle 3.1.0 before 3.5.3 and 4.0.0 before 4.0.1 contains an improper certificate validation vulnerability in Needle.pro |
| CVE-2026-162149 | 7.5 | 2026-12-29 | adm-zip 0.5.15 before 0.6.2 contains an inefficient algorithmic complexity vulnerability in makeTemporaryFolders() in zi |
| CVE-2026-162150 | 7.5 | 2026-12-29 | Vigil 1.26.0 before 1.29.2 contains a path traversal vulnerability in the assets handlers in src/responder/routes.rs tha |
| CVE-2026-162151 | 7.1 | 2026-12-29 | Streamystats 2.0.0 before 2.23.2 contains a missing authorization vulnerability that allows authenticated non-admin user |
| CVE-2026-162152 | 7.4 | 2026-12-29 | HasteHealth before 0.135.1 contains an improper restriction of excessive authentication attempts vulnerability in totp_v |
| CVE-2026-162155 | 7.8 | 2026-12-29 | BentoML 1.4.31 and 1.4.36 through 1.4.40 contains a Dockerfile instruction injection vulnerability in the base_v2.j2 tem |
| CVE-2026-162157 | 7.8 | 2026-12-29 | BentoML 1.4.31 through 1.4.40 contains a Dockerfile instruction injection vulnerability in the base_v2.j2 template that  |
| CVE-2026-162158 | 7.8 | 2026-12-29 | BentoML 1.3.10 through 1.4.40 contains an OS command injection vulnerability that allows attackers to execute commands b |
| CVE-2026-162161 | 8.8 | 2026-12-29 | RAGFlow 0.26.2 before 0.27.3 and 1.0.0-rc1 before 1.0.0-rc3 contains a missing authorization vulnerability allowing any  |
| CVE-2026-162163 | 9.1 | 2026-12-29 | Meteor before 3.3.4, 3.4 before 3.4.3, and 3.5 before 3.5.4 contains a prototype pollution vulnerability in the EJSON $e |
| CVE-2026-162164 | 9.1 | 2026-12-29 | Meteor before 3.4.4 and 3.5 before 3.5.5 contains a NoSQL injection vulnerability in the accounts-passwordless requestLo |
| CVE-2026-162250 | 7.5 | 2026-12-29 | ws is an open source WebSocket client and server for Node.js. From 2.0.0 until 5.2.10, 6.2.9, 7.5.16, and 8.23.4, ws wit |
| CVE-2026-162251 | 7.5 | 2026-12-29 | ws is an open source WebSocket client and server for Node.js. From 2.0.0 until 5.2.10, 6.2.9, 7.5.16, and 8.23.4, a remo |
| CVE-2026-162252 | 7.5 | 2026-12-29 | ws is an open source WebSocket client and server for Node.js. From 5.0.0 until 5.2.9, 6.2.8, 7.5.15, and 8.23.2, a remot |
| CVE-2026-162253 | 7.5 | 2026-12-29 | ws is an open source WebSocket client and server for Node.js. Prior to 5.2.9, 6.2.8, 7.5.15, and 8.23.2, a remote peer c |
| CVE-2026-162278 | 7.5 | 2026-12-29 | js-yaml is a JavaScript YAML parser and dumper. From 3.0.0 until 3.15.3 and 4.3.3, storeMappingPair() applies String(key |
| CVE-2026-162288 | 8.1 | 2026-12-29 | Krayin CRM (krayin/laravel-crm) by Webkul, before version 2.2.8, contains an authorization bypass vulnerability where th |
| CVE-2026-162289 | 7.1 | 2026-12-29 | Krayin CRM (krayin/laravel-crm) by Webkul, before version 2.2.8, contains an authorization bypass vulnerability where th |
| CVE-2026-162291 | 7.1 | 2026-12-29 | Krayin CRM (krayin/laravel-crm) by Webkul, before version 2.2.8, contains an authorization bypass vulnerability where th |
| CVE-2026-162294 | 8.1 | 2026-12-29 | Serialize JavaScript serializes JavaScript values to a superset of JSON that includes regular expressions and functions. |
| CVE-2026-89018 | 7.5 | 2026-12-29 | Skyline DataMiner Orchestrator contains a missing authorization vulnerability in its deployment handling that allows att |
| CVE-2026-161531 | 10.0 | 2026-12-29 | A vulnerability was determined in TRENDnet TEW-673GRU 1.00B40. The affected element is an unknown function of the compon |
| CVE-2026-63468 | 9.1 | 2026-12-29 | Open Access Management (OpenAM) is an access management solution. Prior to 16.1.2, the /xacml/policies import endpoint a |
| CVE-2023-54432 | 9.8 | 2026-12-30 | PGYER CodeFever before commit 21078db contains an authentication bypass vulnerability that allows unauthenticated attack |
| CVE-2026-161538 | 10.0 | 2026-12-30 | A flaw has been found in Star Micronics TSP100 up to 20261202. Affected by this issue is some unknown functionality of t |
| CVE-2026-161540 | 7.3 | 2026-12-30 | A vulnerability was found in Xinhu Rainrock RockOA up to 2.7.7. This vulnerability affects the function backAction of th |
| CVE-2026-161581 | 10.0 | 2026-12-30 | A vulnerability was identified in Mercury B360G 1.0.5 Build 20241220 Rel.16619. Impacted is the function uhttpdSetPasswo |
| CVE-2026-162301 | 7.3 | 2026-12-30 | TubeHaus server before 3.1.0 contains an incorrect authorization vulnerability in public_blocked() that allows unauthent |
| CVE-2026-162035 | 7.3 | 2026-12-30 | A vulnerability was detected in CatchAdmin 1.2.0/1.2.1. This impacts the function install of the file src/Support/Compos |
| CVE-2026-162324 | 8.1 | 2026-12-30 | musl libc before 1.2.7, when an untrusted regular expression is used with regcomp, has multiple integer overflows, possi |
| CVE-2026-159091 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in ShortPixel ShortPi |
| CVE-2026-159739 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Ays Pro Quiz Maker |
| CVE-2026-160458 | 9.8 | 2026-12-30 | oc-id, the account-management web service in Cinc Server 14.14.1 through 15.x before 15.10.136, signs the password-reset |
| CVE-2026-162042 | 7.3 | 2026-12-30 | A weakness has been identified in Mes-Open OpenMes up to 0.30.1. Impacted is an unknown function of the file backend/dat |
| CVE-2026-162043 | 7.3 | 2026-12-30 | A security vulnerability has been detected in Landray OA up to 20200101. The affected element is an unknown function of  |
| CVE-2026-152376 | 8.5 | 2026-12-30 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Karolína Vyskočilo |
| CVE-2026-152502 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in DevItems ShopLento |
| CVE-2026-152594 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in ThimPress LearnPre |
| CVE-2026-157129 | 9.3 | 2026-12-30 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Jegstudio Gutenver |
| CVE-2026-158494 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in DevItems ShopLento |
| CVE-2026-158528 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Studio Wombat Adva |
| CVE-2026-158652 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in minimus Special Te |
| CVE-2026-158655 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Cloudways Breeze b |
| CVE-2026-159090 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in David Lingren Medi |
| CVE-2026-159199 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in PressTigers Simple |
| CVE-2026-159298 | 8.8 | 2026-12-30 | Cross-Site Request Forgery (CSRF) vulnerability in Rymera Web Co Product Feed PRO for WooCommerce woo-product-feed-pro a |
| CVE-2026-159299 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Rymera Web Co Prod |
| CVE-2026-159673 | 9.3 | 2026-12-30 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Cryout Creations T |
| CVE-2026-159675 | 9.3 | 2026-12-30 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Cyberchimps Respon |
| CVE-2026-159722 | 9.8 | 2026-12-30 | Deserialization of Untrusted Data vulnerability in Viszt Péter Csomagpontok és szállítási címkék WooCommerce-hez hungari |
| CVE-2026-159735 | 9.3 | 2026-12-30 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Designinvento Dire |
| CVE-2026-159752 | 9.3 | 2026-12-30 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Cryout Creations P |
| CVE-2026-159891 | 8.5 | 2026-12-30 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in StoreApps Smart Ma |
| CVE-2026-162046 | 7.3 | 2026-12-30 | A vulnerability has been found in cwalter-at freemodbus up to 1.6.0-24-ga9ec789. This impacts the function eMBFuncReadFi |
| CVE-2026-162047 | 7.5 | 2026-12-30 | A vulnerability was found in 3cky mbusd up to 0.5.3. Affected is the function conn_loop of the file src/conn.c of the co |
| CVE-2026-162084 | 7.3 | 2026-12-30 | A vulnerability was determined in Jeecg JeecgBoot up to 3.9.6. Affected by this vulnerability is an unknown functionalit |
| CVE-2026-162085 | 7.3 | 2026-12-30 | A vulnerability was identified in Jeecg JeecgBoot up to 3.9.6. Affected by this issue is some unknown functionality of t |
| CVE-2026-162355 | 9.6 | 2026-12-30 | A malicious actor with access to the network and low privileges could exploit an External Control of File Name or Path v |
| CVE-2026-162356 | 9.6 | 2026-12-30 | A malicious actor with access to the network and low privileges could exploit a Missing Authorization vulnerability foun |
| CVE-2026-162357 | 9.0 | 2026-12-30 | A malicious actor with access to the network could, under certain conditions, exploit a Session Isolation vulnerability  |
| CVE-2026-162358 | 7.8 | 2026-12-30 | A malicious actor with local access and low privileges could exploit an Incorrect Ownership Assignment vulnerability fou |
| CVE-2026-162359 | 7.1 | 2026-12-30 | A malicious actor with access to the network and low privileges could exploit a Missing Authorization vulnerability foun |
| CVE-2026-162360 | 7.1 | 2026-12-30 | A malicious actor with access to the network and low privileges could exploit a Missing Authorization vulnerability foun |
| CVE-2026-162361 | 7.1 | 2026-12-30 | A malicious actor with access to the network and low privileges could exploit a Missing Authorization vulnerability foun |
| CVE-2026-162368 | 8.1 | 2026-12-30 | In Mage AI, an authenticated user can read or write files outside the project directory when platform mode is active. Th |
| CVE-2026-162369 | 8.8 | 2026-12-30 | In Mage AI, any authenticated user can execute operating system commands through the version control API, regardless of  |
| CVE-2026-162381 | 8.4 | 2026-12-30 | A flaw was found in libqb's interprocess communication (IPC) implementation. When a client connects, a per-connection di |
| CVE-2026-162394 | 8.2 | 2026-12-30 | A flaw was found in the keylime registrar. A re-registration request for an existing agent that omits the TPM identity f |
| CVE-2026-152317 | 8.8 | 2026-12-30 | Deserialization of Untrusted Data vulnerability in InspiryThemes RealHomes realhomes allows Object Injection.This issue  |
| CVE-2026-157155 | 9.8 | 2026-12-30 | Deserialization of Untrusted Data vulnerability in KaizenCoders Update URLs & Quick and Easy way to search old links and |
| CVE-2026-158502 | 9.8 | 2026-12-30 | Deserialization of Untrusted Data vulnerability in Pepro Dev. Group PeproDev Ultimate Invoice pepro-ultimate-invoice all |
| CVE-2026-158972 | 9.8 | 2026-12-30 | Incorrect Privilege Assignment vulnerability in WordLift Srl WordLift wordlift allows Privilege Escalation.This issue af |
| CVE-2026-159305 | 9.3 | 2026-12-30 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Ultimate Member Jo |
| CVE-2026-159389 | 9.9 | 2026-12-30 | Improper Control of Generation of Code ('Code Injection') vulnerability in ShortPixel ShortPixel Image Optimizer shortpi |
| CVE-2026-159678 | 9.3 | 2026-12-30 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Podlove org Podlov |
| CVE-2026-159725 | 9.3 | 2026-12-30 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Groundhogg Groundh |
| CVE-2026-159748 | 9.3 | 2026-12-30 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in plainware Locatora |
| CVE-2026-162121 | 10.0 | 2026-12-30 | A weakness has been identified in Mercury MAC1200R 2.0_150228/2.0_161124. The impacted element is an unknown function of |
| CVE-2026-162122 | 10.0 | 2026-12-30 | A security vulnerability has been detected in Universidad de Chile SUCHAI Flight Software up to 3.0.0.rc-2. This affects |
| CVE-2026-162399 | 9.8 | 2026-12-30 | A flaw was found in the redis resource agent in resource-agents, which is used to manage Redis or Valkey servers in Pace |
| CVE-2026-162417 | 7.7 | 2026-12-30 | In affected Hermes Agent releases before 1.0.1, including 0.18.2, the URL safety filter fails to recognize NAT64 and 6to |
| CVE-2026-162124 | 10.0 | 2026-12-30 | A flaw has been found in Universidad de Chile SUCHAI Flight Software up to 3.0.0.rc-2. Affected is the function tm_merge |
| CVE-2026-162129 | 10.0 | 2026-12-30 | A security flaw has been discovered in Vantiva SBG10 9.1.103AA72. This issue affects the function cmWEB_ValidCredential  |
| CVE-2026-162131 | 8.8 | 2026-12-30 | A security vulnerability has been detected in Achal Dhir Open DHCP Server 2.01. The affected element is the function ope |
| CVE-2026-162310 | 7.1 | 2026-12-30 | Dokploy 0.25.0 before 0.32.0 contains an incorrect authorization vulnerability that allows authenticated organization me |
| CVE-2026-162429 | 7.5 | 2026-12-30 | Jayson 3.6.4 before 4.3.2 and 5.0.0 before 5.1.1 contains an uncaught exception vulnerability in the Server.websocket tr |
| CVE-2026-162431 | 7.5 | 2026-12-30 | Checkeasy 1.0.1 before 1.2.2 contains a regular expression denial of service vulnerability in the email() validator in s |
| CVE-2026-162432 | 9.1 | 2026-12-30 | Nessie before 0.110.2 contains an authentication bypass vulnerability in NessieAuthMechanism.authenticate() because chec |
| CVE-2026-162433 | 8.8 | 2026-12-30 | Refitter before 2.4.1 contains a code injection vulnerability that allows attackers to inject C# code by supplying unesc |
| CVE-2026-162434 | 8.1 | 2026-12-30 | Budibase before 4.4.0 contains a missing authorization vulnerability in the public API table write endpoints that allows |
| CVE-2026-162435 | 8.6 | 2026-12-30 | Pangolin before 1.29.0 contains an authentication bypass vulnerability in isPathAllowed() path rule matching that allows |
| CVE-2026-162436 | 8.2 | 2026-12-30 | MediaMTX 1.6.0 before 1.22.0 contains an authentication bypass vulnerability in Path.validate() that converts deprecated |
| CVE-2026-162437 | 8.8 | 2026-12-30 | xsdata before 26.11.1 contains a code injection vulnerability in its code generator that fails to escape QName namespace |
| CVE-2026-162438 | 8.6 | 2026-12-30 | Deeplook svglib before 2.5.0 contains a code injection vulnerability in xlink_href_target() that allows attackers to tri |
| CVE-2026-162443 | 8.0 | 2026-12-30 | GL.iNet glkvm-cloud 2.0.0 before 3.3.0 sets the sid session cookie without the HttpOnly flag via setCookieToken(), allow |
| CVE-2026-162444 | 8.8 | 2026-12-30 | GL.iNet glkvm-cloud 2.0.0 before 3.3.0 contains a cross-site request forgery vulnerability that allows remote attackers  |
| CVE-2026-162445 | 7.5 | 2026-12-30 | GL.iNet glkvm-cloud 2.0.0 before 3.3.0 contains an improper session invalidation vulnerability that lets revoked users k |
| CVE-2026-162450 | 7.7 | 2026-12-30 | Pterodactyl Wings before 1.13.4 contains an uncontrolled resource consumption vulnerability in server/filesystem/archive |
| CVE-2026-162453 | 7.8 | 2026-12-30 | Passenger 0.4.0 before 0.5.12 contains a workspace trust bypass in CSharpService.ConnectLoaded() that passes C# document |
| CVE-2026-162454 | 7.8 | 2026-12-30 | Zaneris Passenger 0.4.0 before 0.5.11 contains a workspace trust bypass in MainWindow.ShowCloneRepository() that automat |
| CVE-2026-162455 | 7.8 | 2026-12-30 | Passenger 0.4.0 before 0.5.11 contains a workspace trust bypass vulnerability in UntrustedGit.Overrides() and UntrustedG |
| CVE-2026-162456 | 7.8 | 2026-12-30 | Zaneris Passenger 0.4.0 before 0.5.11 contains a workspace trust bypass vulnerability in UntrustedGit.Overrides() that o |
| CVE-2026-162484 | 9.8 | 2026-12-30 | In COPA-DATA zenon, STRATONRT.EXE, which listens on TCP port 1200, does not properly validate file names supplied in fil |
| CVE-2026-162485 | 7.5 | 2026-12-30 | In COPA-DATA zenon, an integer overflow exists in zrsLicSrv.exe, which listens on TCP port 50779, when processing a mess |
| CVE-2026-162486 | 7.5 | 2026-12-30 | In COPA-DATA zenon, zenDBSrv.exe, which listens on TCP port 1103, does not verify the type of objects deserialized from  |
| CVE-2026-162487 | 9.8 | 2026-12-30 | COPA-DATA zenon uses default credentials for the built-in zenOnSrv account of the ZENON_2022 SQL Server instance. An una |
| CVE-2026-113637 | 8.8 | 2026-12-30 | Unsafe Java deserialization in the legacy XML project format of Convertigo Server 6.0.0 through 8.4.3 (8.3.13 and earlie |
| CVE-2026-113638 | 8.1 | 2026-12-30 | A path traversal vulnerability in the project archive extraction of Convertigo Server 6.0.0 through 8.4.3 (8.3.13 and ea |
| CVE-2026-113639 | 8.1 | 2026-12-30 | A path traversal vulnerability in the certificates.Remove administration service of Convertigo Server 6.0.0 through 8.4. |
| CVE-2026-113640 | 7.5 | 2026-12-30 | Convertigo Server 6.0.0 through 8.4.3 (8.3.13 and earlier on the 8.3 branch) allows a remote unauthenticated attacker to |
| CVE-2026-113641 | 7.4 | 2026-12-30 | A path traversal vulnerability in DownloadHttpTransaction of Convertigo Server 8.3.0 through 8.4.3 (8.3.13 and earlier o |
| CVE-2026-147485 | 9.8 | 2026-12-30 | Path traversal in Alchemy Phraseanet 4.1.20 and lower allowing an authenticated remote attacker to write arbitrary file  |
| CVE-2026-147486 | 7.5 | 2026-12-30 | OAuth token disclosure in Alchemy Phraseanet when guest access is enabled. A guest user can obtain an OAuth authorizatio |
| CVE-2026-147487 | 7.2 | 2026-12-30 | Server-Side Request Forgery (SSRF) in Alchemy Phraseanetvia the source.url and destination.url parameters in /api/v3/sub |
| CVE-2026-158184 | 7.1 | 2026-12-30 | Authentication Bypass by Alternate Name vulnerability in Station Mesh Maillon Mesh maillon-mesh allows Authentication Ab |
| CVE-2026-158489 | 8.8 | 2026-12-30 | Deserialization of Untrusted Data vulnerability in VillaTheme 9Map 9map-map-multi-locations allows Object Injection.This |
| CVE-2026-159720 | 8.8 | 2026-12-30 | Cross-Site Request Forgery (CSRF) vulnerability in Cusmin Absolutely Glamorous Custom Admin ag-custom-admin allows Cross |
| CVE-2026-159727 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Lab WP-Lister L |
| CVE-2026-159729 | 8.8 | 2026-12-30 | Deserialization of Untrusted Data vulnerability in Ruben Garcia GamiPress gamipress allows Object Injection.This issue a |
| CVE-2026-159730 | 9.8 | 2026-12-30 | Deserialization of Untrusted Data vulnerability in Ruben Garcia AutomatorWP automatorwp allows Object Injection.This iss |
| CVE-2026-159745 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Epiphyt Block Cont |
| CVE-2026-159746 | 9.3 | 2026-12-30 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in WP Mailster WP Mai |
| CVE-2026-159750 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WPXPO WowStore pro |
| CVE-2026-159755 | 9.8 | 2026-12-30 | Incorrect Privilege Assignment vulnerability in Dimitri Grassi Salon booking system salon-booking-system allows Privileg |
| CVE-2026-159763 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Pluginandplay Post |
| CVE-2026-159783 | 7.1 | 2026-12-30 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Lab WP-Lister L |
| CVE-2026-160019 | 9.8 | 2026-12-30 | Deserialization of Untrusted Data vulnerability in Bas Elbers Invoices for WooCommerce woocommerce-pdf-invoices allows O |
| CVE-2026-162133 | 7.5 | 2026-12-30 | A flaw has been found in Achal Dhir Open DHCP Server 2.01. This affects the function procHTTP of the file OpenDHCPServer |
| CVE-2026-89220 | 7.5 | 2026-12-30 | An XML External Entity vulnerability in Convertigo Server 6.0.0 through 8.4.3 (8.3.13 and earlier on the 8.3 branch) all |
| CVE-2026-162492 | 8.8 | 2026-12-30 | Jpom before 2.11.17 contains an incorrect authorization vulnerability that allows authenticated users with script EDIT p |
| CVE-2026-162528 | 8.2 | 2026-12-30 | MiroTalk SFU before 3.1.93 contains a missing authentication vulnerability in the Socket.IO join handler in app/src/Serv |
| CVE-2026-162530 | 8.8 | 2026-12-30 | FeatBit 5.3.1 before 6.1.6 contains an improper privilege management vulnerability that allows authenticated Developer u |
| CVE-2026-162531 | 8.8 | 2026-12-30 | OpenGRC before 1.1.0 contains an unsafe reflection and missing authorization vulnerability in BaseApiController::show()  |
| CVE-2026-162535 | 7.5 | 2026-12-30 | Piflow 2.0.0 through 2.0.1 contains a missing authentication vulnerability in download_workspace_file() that allows unau |
| CVE-2026-162538 | 8.6 | 2026-12-30 | Formbricks before 4.7.0 contains a missing authentication vulnerability in the Google Sheets OAuth callback route that a |
| CVE-2026-162539 | 7.6 | 2026-12-30 | Formbricks before 4.7.0 contains an authorization bypass vulnerability that allows authenticated users to overwrite othe |
| CVE-2026-95694 | 7.5 | 2026-12-30 | Incorrect Authorization vulnerability in FEEDBACK4E Yazılım Danışmanlık A.Ş. OKR Performans Sistemi allows Accessing Fun |
| CVE-2026-162175 | 7.5 | 2026-12-30 | A weakness has been identified in Libre Space Foundation upsat-ecss-services up to 616003e52e2ab282054b89c1dfac0b4bd0f96 |
| CVE-2026-162177 | 9.9 | 2026-12-30 | A vulnerability was detected in Mercury MNVR816 3.0.1.0.6. This vulnerability affects unknown code of the file /usr/bin/ |
| CVE-2026-162547 | 8.7 | 2026-12-30 | Krayin CRM (krayin/laravel-crm) by Webkul, before version 2.2.8, contains an unrestricted file exposure vulnerability th |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-161211 | Validator / Nu.Validator | 2026-12-29 | 2027-01-01 | Unknown |
| CVE-2026-52728 | pluginsGLPI / GenericObject | 2026-12-29 | 2027-01-01 | Unknown |
| CVE-2020-15175 | GLPI Project / Teclib / GLPI | 2026-12-29 | 2027-01-01 | Unknown |
| CVE-2026-149358 | CAREL / boss Supervisors | 2026-12-29 | 2027-01-01 | Unknown |
| CVE-2026-152654 | SonicWall / SMA1000 Appliances | 2026-12-28 | 2026-12-31 | Unknown |
| CVE-2026-139968 | Six Apart / Movable Type | 2026-12-28 | 2026-12-31 | Unknown |
| CVE-2026-155261 | Rocket Software / Rocket Terminal Emulator | 2026-12-28 | 2026-12-31 | Unknown |
| CVE-2026-156442 | Quantum / CatDV | 2026-12-23 | 2026-12-26 | Unknown |
| CVE-2026-156441 | Quantum / CatDV | 2026-12-23 | 2026-12-26 | Unknown |
| CVE-2026-125615 | Six Apart / Movable Type | 2026-12-23 | 2026-12-26 | Unknown |
| CVE-2026-144980 | Six Apart / Movable Type | 2026-12-23 | 2026-12-26 | Unknown |

---

*Total entries in CISA KEV catalog: 1874*