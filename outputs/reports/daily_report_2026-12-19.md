# Vulnerability Intelligence Report

**Date:** 2026-12-19  
**Generated:** 2026-12-19T13:52:02Z  

---

## Executive Summary

Our environment faces critical exposure across multiple platforms. Two CVEs in Secomea GateManager carry the maximum CVSS score of 10.0, enabling server-side request forgery and file manipulation. Seven monitored vulnerabilities in Mitel MiCollab and MiVoice are confirmed exploited in the wild and listed in CISA's Known Exploited Vulnerabilities catalog, all requiring remediation by December 21, 2026. Additionally, 117 high-severity CVEs are active across the portfolio, including authentication bypasses and remote code execution vectors. Immediate prioritization of KEV-listed vulnerabilities and critical-rated Secomea flaws is essential to prevent potential system compromise, data exfiltration, and operational disruption.

---

## Risk Narrative

The organization faces an elevated threat posture driven by actively exploited vulnerabilities across communication and industrial remote-access platforms. Mitel MiCollab's presence in CISA's KEV catalog confirms real-world exploitation, posing immediate risks to unified communications infrastructure including unauthorized command execution and data manipulation. Secomea GateManager flaws expose industrial control system access points to full compromise via unauthenticated remote attacks. The broader pool of 117 high-severity CVEs—spanning CSRF, buffer overflows, and authentication bypasses—widens the attack surface considerably. Exploitation could result in operational disruption, sensitive data exfiltration, ransomware deployment, and regulatory non-compliance. Threat actors actively targeting these vulnerability classes include both financially motivated cybercriminal groups and nation-state actors.

---

## Prioritized Action Items

1. Immediately patch or isolate all Mitel MiCollab and MiVoice systems affected by the seven CISA KEV-listed vulnerabilities before the December 21, 2026 federal remediation deadline.
2. Apply vendor patches or implement network-level controls to remediate the two CVSS 10.0 Secomea GateManager vulnerabilities (CVE-2026-128897 and CVE-2026-128899) covering SSRF and file manipulation.
3. Address the Secomea GateManager authorization bypass (CVE-2026-110515, CVSS 9.9) and missing authentication flaw (CVE-2026-128898) by upgrading to a patched GateManager release immediately.
4. Remediate the unauthenticated user-creation vulnerability in Myddleware (CVE-2026-129697, CVSS 9.8) by applying available patches and restricting network access to the application.
5. Conduct a full audit of the remaining 107 high-severity CVEs to triage, prioritize, and schedule remediation based on exploitability and business impact within 30 days.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-110515 | 9.9 | 2026-12-18 | Authorization bypass through User-Controlled key vulnerability in Secomea GateManager allows Accessing Functionality Not |
| CVE-2026-128897 | 10.0 | 2026-12-18 | Server-Side request forgery (SSRF) vulnerability in Secomea GateManager allows Server Side Request Forgery.

This issue  |
| CVE-2026-128898 | 7.5 | 2026-12-18 | Missing authentication for critical function vulnerability in Secomea GateManager allows Authentication Bypass.

This is |
| CVE-2026-128899 | 10.0 | 2026-12-18 | External control of file name or path vulnerability in Secomea GateManager allows File Manipulation.

This issue affects |
| CVE-2026-129697 | 9.8 | 2026-12-18 | Missing authentication for critical function vulnerability in Myddleware allows unauthenticated attackers with network a |
| CVE-2026-150850 | 8.8 | 2026-12-18 | Cross-Site Request Forgery (CSRF) vulnerability in DevItems HashBar – WordPress Notification Bar hashbar-wp-notification |
| CVE-2026-152326 | 8.8 | 2026-12-18 | Cross-Site Request Forgery (CSRF) vulnerability in Syed Balkhi WPChat – Live Chat &amp; Messaging Widget for Customer Su |
| CVE-2026-155631 | 7.1 | 2026-12-18 | olsrd 0.5.6 through 0.9.8 contains an out-of-bounds write vulnerability in olsr_calculate_tc_border() that uses unchecke |
| CVE-2026-155632 | 9.1 | 2026-12-18 | GuruxDLMS.c before 9.0.2608.1701 contains an out-of-bounds write vulnerability in cosem_setPushSetup() that allows remot |
| CVE-2026-155634 | 9.1 | 2026-12-18 | GuruxDLMS.c before 9.0.2608.1701 contains a heap-based buffer overflow vulnerability in cosem_copyIP6Address() that allo |
| CVE-2026-155638 | 8.1 | 2026-12-18 | Coral Talk before 10.0.2 contains an open redirect vulnerability in OAuth2 state handling that allows unauthenticated at |
| CVE-2026-155645 | 8.1 | 2026-12-18 | phpxmlrpc before 4.11.7 contains a PHP code injection vulnerability in Wrapper::buildWrapMethodSource that allows malici |
| CVE-2026-155679 | 7.5 | 2026-12-18 | Kamailio before 6.0.9 and 6.1.0 before 6.1.6 contains a stack-based buffer overflow in the lcr module that allows remote |
| CVE-2026-155680 | 9.1 | 2026-12-18 | GuruxDLMS.c before 9.0.2608.1701 contains an out-of-bounds write vulnerability in apdu_parsePDU() that allows remote una |
| CVE-2026-155682 | 8.1 | 2026-12-18 | Nextcloud Server before 33.0.11, 34.0.6 and 35.0.3 contains a two-factor authentication bypass vulnerability that allows |
| CVE-2026-114587 | 7.1 | 2026-12-18 | The MCP251xFD CAN driver (drivers/can/can_mcp251xfd.c) copies the raw 4-bit DLC from a received RX object into struct ca |
| CVE-2026-114588 | 7.0 | 2026-12-18 | The Ambiq Apollo510 I2S driver (drivers/i2s/i2s_ambiq.c) has a double free. i2s_ambiq_write() waits for a free DMA buffe |
| CVE-2026-146868 | 9.9 | 2026-12-18 | An arbitrary file upload vulnerability in the MiCollab Client Service component of Mitel MiCollab and MiVoice Business S |
| CVE-2026-153052 | 7.5 | 2026-12-18 | Allocation of resources without limits or throttling in pre-authentication API handling in LXD allows an unauthenticated |
| CVE-2026-155117 | 7.8 | 2026-12-18 | A vulnerability in the NuPoint Unified Messaging (NPM) component of Mitel MiCollab through 10.3 (10.3.0.18) could allow  |
| CVE-2026-155119 | 9.8 | 2026-12-18 | A command injection vulnerability in the NuPoint Unified Messaging (NPM) component of Mitel MiCollab through 10.3 (10.3. |
| CVE-2026-155120 | 10.0 | 2026-12-18 | A command injection vulnerability in the NuPoint Unified Messaging (NPM) component of Mitel MiCollab through 10.3 (10.3. |
| CVE-2026-155121 | 10.0 | 2026-12-18 | A command injection vulnerability in the NuPoint Unified Messaging (NPM) component of Mitel MiCollab through 10.3 (10.3. |
| CVE-2026-155683 | 7.3 | 2026-12-18 | A flaw was found in accountsservice. An authenticated local user can exploit this vulnerability by submitting password d |
| CVE-2026-127164 | 9.9 | 2026-12-18 | In LXD, a missing authorization vulnerability allows an authenticated attacker with edit permission on a profile in an u |
| CVE-2026-135364 | 8.3 | 2026-12-18 | Improper certificate validation in the LXC client in LXD allows a remote attacker to capture an active certificate-add t |
| CVE-2026-135371 | 8.3 | 2026-12-18 | Improper certificate validation in the lxd-convert import tool in LXD allows an unauthenticated on-path attacker to capt |
| CVE-2026-146857 | 7.2 | 2026-12-18 | A vulnerability in the Audio, Web and Video Conferencing (AWV) component of Mitel MiCollab through 10.3 (10.3.0.18) coul |
| CVE-2026-146859 | 7.2 | 2026-12-18 | A command injection vulnerability in the Audio, Web, and Video Conferencing (AWV) component of Mitel MiCollab through 10 |
| CVE-2026-146888 | 9.0 | 2026-12-18 | A command injection vulnerability in the Audio, Web, and Video (AWV) conferencing component of Mitel MiCollab through 10 |
| CVE-2026-153033 | 9.9 | 2026-12-18 | Incorrect permission assignment for critical resource in the migration rsync receiver in LXD allows an authenticated use |
| CVE-2026-153034 | 9.9 | 2026-12-18 | OS command injection in xtables firewall rule teardown in LXD allows an authenticated user with container creation permi |
| CVE-2026-153038 | 8.8 | 2026-12-18 | Improper certificate validation in PKI client certificate verification in LXD allows a remote client with a revoked cert |
| CVE-2026-153039 | 8.1 | 2026-12-18 | Authentication bypass by spoofing in bridge MAC filtering in LXD allows an instance on a shared bridge with `security.ma |
| CVE-2026-153040 | 8.3 | 2026-12-18 | Cross-site request forgery (CSRF) in API Sec-Fetch-Site header validation in LXD allows an unauthenticated remote attack |
| CVE-2026-153047 | 9.9 | 2026-12-18 | Improper authorization in OVN network configuration in LXD allows an authenticated user in a restricted project to hijac |
| CVE-2026-153048 | 8.8 | 2026-12-18 | Improper privilege management and time-of-check time-of-use (TOCTOU) race conditions in root-privileged helper processes |
| CVE-2026-153049 | 7.7 | 2026-12-18 | Allocation of resources without limits or throttling in project limit enforcement in LXD allows an authenticated user in |
| CVE-2026-153050 | 9.9 | 2026-12-18 | Improper authorization in network device (NIC) handling in LXD allows an authenticated user in a restricted project to a |
| CVE-2026-153051 | 9.9 | 2026-12-18 | Improper privilege management and link following in disk devices and user namespace ID mapping in LXD allow an authentic |
| CVE-2026-153053 | 9.9 | 2026-12-18 | Improper authentication, authorization, and certificate validation in LXD allow a restricted client to bypass project is |
| CVE-2026-153054 | 9.9 | 2026-12-18 | Path traversal, symlink following, and race conditions in instance and volume imports, migrations, and refreshes in LXD  |
| CVE-2026-153055 | 7.7 | 2026-12-18 | Uncaught exception in request and instance configuration handling in LXD allows a user with access to a restricted proje |
| CVE-2026-153056 | 9.9 | 2026-12-18 | Improper authorization and race conditions in restricted project validation in LXD allow an authenticated user in a rest |
| CVE-2026-153057 | 7.7 | 2026-12-18 | Uncontrolled resource consumption in request, image, and guest data handling in LXD allows a restricted-project user, lo |
| CVE-2026-155111 | 8.1 | 2026-12-18 | A vulnerability in the Audio, Web and Video Conferencing (AWV) component of Mitel MiCollab through 10.3 (10.3.0.18) coul |
| CVE-2026-155112 | 8.8 | 2026-12-18 | A command injection vulnerability in the Audio, Web and Video Conferencing (AWV) component of Mitel MiCollab through 10. |
| CVE-2026-155114 | 9.1 | 2026-12-18 | A command injection vulnerability in the Audio, Web and Video Conferencing (AWV) component of Mitel MiCollab through 10. |
| CVE-2026-155116 | 7.7 | 2026-12-18 | An improper authentication vulnerability in the NuPoint Unified Messaging (NPM) component of Mitel MiCollab through 10.3 |
| CVE-2026-155725 | 7.5 | 2026-12-18 | ### Summary

`MultiPartParser` read the `charset` parameter from a `multipart/form-data` request's `Content-Type` header |
| CVE-2026-94554 | 7.5 | 2026-12-18 | nfdump is a suite of tools for collecting, processing, and analyzing NetFlow, IPFIX, and sFlow data from network devices |
| CVE-2026-96621 | 7.5 | 2026-12-18 | Haraka is a Node.js mail server. Prior to version 1.4.2, Haraka's inbound email header parser uses an unanchored regular |
| CVE-2026-152680 | 8.3 | 2026-12-18 | In JetBrains IntelliJ IDEA before 2025.2.6.6, 2025.3.6.4, 2026.1.5.3, 2026.2.7, 2026.3.2 code execution was possible in  |
| CVE-2026-152683 | 8.3 | 2026-12-18 | In JetBrains IntelliJ IDEA before 2026.2.7, 2026.3.2 code execution was possible in Safe Mode via Maven toolchains confi |
| CVE-2026-152686 | 7.8 | 2026-12-18 | In JetBrains PyCharm before 2026.3.2 code execution was possible via a crafted settings archive during settings import |
| CVE-2026-152687 | 7.8 | 2026-12-18 | In JetBrains DataGrip before 2026.1.4.3, 2026.2.9, 2026.3.2 code execution was possible in untrusted projects via SQL da |
| CVE-2026-152688 | 7.8 | 2026-12-18 | In JetBrains PyCharm before 2026.3.2 code execution was possible in Safe Mode via the project interpreter during PEP 8 c |
| CVE-2026-152690 | 7.8 | 2026-12-18 | In JetBrains Rider before 2026.3.2 code execution was possible in untrusted projects via Claude Code hook migration |
| CVE-2026-152692 | 7.8 | 2026-12-18 | In JetBrains IntelliJ Platform before 2026.1.5.3, 2026.2.7, 2026.3.2 code execution was possible in untrusted projects v |
| CVE-2026-152693 | 7.0 | 2026-12-18 | In JetBrains IntelliJ Platform before 2026.3.2 arbitrary file write was possible via backend IDE archive installation |
| CVE-2026-152702 | 7.8 | 2026-12-18 | In JetBrains DataGrip before 2026.3.2 code execution was possible in Safe Mode via data source history |
| CVE-2026-152703 | 7.1 | 2026-12-18 | In JetBrains PyCharm before 2026.3.2, 2026.2.7, 2026.1.5.3, 2025.3.6.4, 2025.2.6.5 arbitrary file read was possible via  |
| CVE-2026-152705 | 8.6 | 2026-12-18 | In JetBrains PyCharm before 2026.3.2 code execution was possible in Safe Mode via a project virtual environment |
| CVE-2026-152748 | 8.8 | 2026-12-18 | In JetBrains IntelliJ Platform before 2026.2.7, 2026.3.2 unauthorized plugin repository configuration was possible from  |
| CVE-2026-155261 | 7.2 | 2026-12-18 | Rocket Terminal Emulator Web Edition (RTE Web) versions 10.1.4 and 10.2.0 allow a remote, unauthenticated attacker to ma |
| CVE-2026-94555 | 7.5 | 2026-12-18 | nfdump is a suite of tools for collecting, processing, and analyzing NetFlow, IPFIX, and sFlow data from network devices |
| CVE-2026-102526 | 8.1 | 2026-12-18 | Application ActivityPub is an implementation of the ActivityPub protocol for XWiki. Starting in version 1.5 and prior to |
| CVE-2026-152331 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Pepro Dev. Group P |
| CVE-2026-152337 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Booknetic Bookneti |
| CVE-2026-155266 | 7.8 | 2026-12-18 | hiyouga/llamafactory deserializes pickle objects insecurely, which can invoke any arbitrary Python callables named in th |
| CVE-2026-102528 | 8.2 | 2026-12-18 | Justniffer is a network TCP packet sniffer and logging tool. Versions prior to 0.6.14 contain a buffer over-read vulnera |
| CVE-2026-146652 | 7.0 | 2026-12-18 | In ConnectWise RMM™ scripting plugin versions prior to 1247, the plugin on Windows applied directory permissions that co |
| CVE-2026-149359 | 7.2 | 2026-12-18 | The request decoding engine of WAAP Gateway, applied
before the filtering engine, does not decode content encoded using  |
| CVE-2026-151697 | 8.8 | 2026-12-18 | A flaw was found in the Ansible Automation Platform (AAP) gateway. When an existing deployment is upgraded in place to A |
| CVE-2026-85752 | 8.8 | 2026-12-18 | Appcircle Git Clone component clones a Git repository to the build agent with the given arguments. Versions prior to 1.1 |
| CVE-2026-93407 | 7.1 | 2026-12-18 | Shelf is a platform for tracking physical assets. Prior to version 2.0.1, several Shelf booking endpoints enforce worksp |
| CVE-2026-144838 | 8.3 | 2026-12-18 | In SUSE Rancher Fleet, in versions 0.13 before 0.13.19, 0.14 before 0.14.14, 0.15 before 0.15.10, 0.16 before 0.16.5 and |
| CVE-2026-155221 | 9.8 | 2026-12-18 | Inclusion of functionality from an untrusted source exists in model loading in Amazon Deep Java Library before 0.37.0. T |
| CVE-2026-155794 | 7.5 | 2026-12-18 | svglib before 2.6.0 contains an uncontrolled resource consumption vulnerability in svg2rlg() because the use clone budge |
| CVE-2026-155808 | 8.8 | 2026-12-18 | qcadoo MES before 3.2.3 contains a missing authorization vulnerability in the report development console of the qcadoo f |
| CVE-2026-155809 | 8.8 | 2026-12-18 | qcadoo MES before 3.2.3 contains a missing authorization vulnerability in the plugin installer of the qcadoo framework,  |
| CVE-2026-29019 | 7.7 | 2026-12-18 | ScreenTinker before 2.6.2 contains a server-side request forgery vulnerability in the AI routes, where endpointAllowed() |
| CVE-2026-32855 | 8.6 | 2026-12-18 | IFM (Improved File Manager) before 4.2.0 contains a server-side request forgery vulnerability in the remoteUpload functi |
| CVE-2026-32858 | 7.1 | 2026-12-18 | ServerKit before 1.7.114 contains a missing authorization vulnerability in the workspace creation endpoint, where create |
| CVE-2026-128888 | 8.8 | 2026-12-18 | IBM Netezza Appliance CallHome 1.0.0.0 - 1.0.2.7, NPS 11.3.0.2-IF2 - 11.3.1.5, Cyclops 11.3.0.2-IF2 - 11.3.1.5, and Plat |
| CVE-2026-128891 | 9.8 | 2026-12-18 | IBM Netezza Appliance CallHome 1.0.0.0 - 1.0.2.7, NPS 11.3.0.2-IF2 - 11.3.1.5, Cyclops 11.3.0.2-IF2 - 11.3.1.5, and Plat |
| CVE-2026-13085 | 7.8 | 2026-12-18 | A flaw was found in PackageKit when used with the classic DNF backend. UpgradeSystem does not validate the caller-suppli |
| CVE-2026-144287 | 8.1 | 2026-12-18 | Use after free in the TCP listen handler in Amazon FreeRTOS-Plus-TCP from V4.2.0 before V4.4.3 might allow remote unauth |
| CVE-2026-154233 | 8.2 | 2026-12-18 | A heap-based buffer overflow in TCP reply option handling in FreeRTOS-Plus-TCP 4.0.0 through 4.4.2 might allow a remote  |
| CVE-2026-154625 | 7.1 | 2026-12-18 | A vulnerability was identified in JetKVM up to 0.5.11. This vulnerability affects the function handleLocalWebRTCSignal o |
| CVE-2026-155490 | 8.5 | 2026-12-18 | A privilege escalation flaw was found in Migration Toolkit for Virtualization (MTV). Via OLMv0 role aggregation, a names |
| CVE-2026-155687 | 7.7 | 2026-12-18 | Improper link resolution before file access exists in the code artifact packaging in the AWS Lambda Deploy GitHub Action |
| CVE-2026-155706 | 9.0 | 2026-12-18 | A security vulnerability in HPE
  Integrated Lights-Out 7, Lights-Out 6, and Lights-Out 5, IPMI-over-LAN under certain c |
| CVE-2026-155707 | 8.8 | 2026-12-18 | Multiple ASN.1 parsing
  vulnerabilities in HPE Integrated Lights-Out 7 (iLO 7) may allow attacker to
  cause memory cor |
| CVE-2026-155708 | 8.2 | 2026-12-18 | A vulnerability in HPE Integrated Lights-Out 7 (iLO
7) firmware verification may allow signature verification bypass. |
| CVE-2026-155709 | 8.8 | 2026-12-18 | A privilege-escalation vulnerability in HPE Integrated
Lights-Out 7 (iLO 7) may allow an attacker to execute arbitrary c |
| CVE-2026-155712 | 7.2 | 2026-12-18 | A security vulnerability in HPE Integrated Lights-Out
7 (iLO 7) Redfish SNMP configuration may allow remote user with ad |
| CVE-2026-155810 | 7.1 | 2026-12-18 | Ghost Commander File Manager before 1.64.2b5 contains a path traversal vulnerability in FileCommander.getFileUriFromCont |
| CVE-2026-155890 | 7.5 | 2026-12-18 | venomous-maker Grav before 1.21.0 contains an inefficient algorithmic complexity vulnerability in grav_str_hash() that h |
| CVE-2026-155891 | 7.5 | 2026-12-18 | venomous-maker Grav 1.13.0 before 1.21.0 contains an uncontrolled resource allocation vulnerability in HTTP/2 header blo |
| CVE-2026-155892 | 7.5 | 2026-12-18 | venomous-maker Grav 1.13.0 before 1.21.0 contains a denial of service vulnerability in grav_hp_decode() in lib/net/http2 |
| CVE-2026-155893 | 7.5 | 2026-12-18 | venomous-maker Grav 1.17.0 before 1.21.0 contains an allocation of resources without limits vulnerability in GrpcConn.on |
| CVE-2026-155895 | 7.5 | 2026-12-18 | venomous-maker Grav 1.13.0 before 1.21.0 contains an improper restriction of recursive references vulnerability in YamlP |
| CVE-2026-155903 | 7.5 | 2026-12-18 | venomous-maker Grav before 1.21.0 contains an algorithmic complexity vulnerability in FormData.parse in lib/net/http.gra |
| CVE-2026-155908 | 9.8 | 2026-12-18 | Agenta before 0.133.2 contains a use of default credentials vulnerability that allows unauthenticated remote attackers t |
| CVE-2026-155909 | 7.6 | 2026-12-18 | TastyIgniter ti-ext-api before 4.6.1 contains an authorization bypass vulnerability in the Orders API accept() and rejec |
| CVE-2026-155911 | 9.8 | 2026-12-18 | LinkPi ENC1 builds 20231130 through 20260930 contain a missing authentication vulnerability in /link/relay.php that allo |
| CVE-2026-155912 | 9.8 | 2026-12-18 | LinkPi ENC1 firmware builds 20260731 through 20260930 contain an unauthenticated OS command injection vulnerability in t |
| CVE-2026-155914 | 7.8 | 2026-12-18 | GPy 1.8.1 before 1.16.1 contains an eval injection vulnerability in Model.from_dict() that passes the deserialized model |
| CVE-2026-155915 | 7.8 | 2026-12-18 | yq 4.35.1 through 4.55.1 contains a code injection vulnerability in the Lua output encoder that writes !!int, !!bool or  |
| CVE-2026-155917 | 7.8 | 2026-12-18 | ComfyUI-Easy-Use 1.3.6 through 1.4.2 contains an eval injection vulnerability in evaluate_formula() that allows attacker |
| CVE-2026-155918 | 7.0 | 2026-12-18 | Sudo 1.8.6 through 1.9.17p2 contains a privilege escalation vulnerability that allows local users to bypass site Default |
| CVE-2026-155920 | 9.8 | 2026-12-18 | llama.cpp b12658 through b13467 contains an out-of-bounds read and write vulnerability in deserialize_tensor() that allo |
| CVE-2026-128977 | 7.8 | 2026-12-19 | Use-after-free in the NXP Vivante/Galcore GPU kernel
driver's DRM/Galcore bridge may allow a local low-privileged attack |
| CVE-2026-155714 | 8.8 | 2026-12-19 | A security vulnerability in HPE Integrated Lights-Out
7 (iLO 7) SSH configuration access controls may allow to potential |
| CVE-2026-155715 | 8.8 | 2026-12-19 | A security vulnerability in HPE Integrated Lights-Out
7 (iLO 7) in webserver privilege management may allow to potential |
| CVE-2026-155716 | 9.1 | 2026-12-19 | A vulnerability in HPE Integrated
Lights-Out 7 (iLO 7) Firmware Update Manager (FUM)  may allow an
authenticated privile |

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