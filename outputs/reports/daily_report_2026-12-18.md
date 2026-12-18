# Vulnerability Intelligence Report

**Date:** 2026-12-18  
**Generated:** 2026-12-18T14:41:18Z  

---

## Executive Summary

Our environment faces critical exposure from 486 high-severity vulnerabilities, predominantly concentrated in Graphviz, involving use-after-free and heap buffer overflow flaws that enable arbitrary code execution. Additionally, CISA added 28 new Known Exploited Vulnerabilities (KEVs) in the past seven days, targeting products including Barracuda Email Security Gateway, Drupal Core, Ping Identity PingAM, and Apple platforms. While no monitored CVEs currently appear in the KEV catalog, the volume and severity of open vulnerabilities represent significant organizational risk. Immediate remediation prioritization is essential to reduce attack surface before active exploitation occurs.

---

## Risk Narrative

The organization faces a compounding threat landscape driven by a large volume of memory-corruption vulnerabilities in Graphviz, a widely used diagramming library. Use-after-free and heap overflow flaws at CVSS 7.8 provide reliable pathways for attackers to achieve code execution or privilege escalation. Concurrently, CISA's addition of 28 KEVs in a single week signals an accelerating pace of active exploitation across enterprise software. Barracuda ESG and Drupal Core have historically been targeted in widespread campaigns. If any of these products are present and unpatched, the probability of compromise is high. Business risks include data exfiltration, ransomware deployment, regulatory penalties, and reputational damage. Proactive remediation and threat monitoring are essential to prevent operational disruption.

---

## Prioritized Action Items

1. Immediately patch or upgrade all Graphviz installations to the latest stable release to remediate the 486 high-severity CVEs including heap overflows and use-after-free vulnerabilities.
2. Conduct an emergency audit to determine whether Barracuda ESG, Drupal Core, Ping Identity PingAM, or Apple products are deployed in your environment and apply available patches without delay.
3. Implement network-level controls and application whitelisting to restrict untrusted input processing by vulnerable Graphviz components until patching is complete.
4. Establish continuous KEV catalog monitoring with automated alerting so newly added exploited vulnerabilities trigger immediate response workflows within 24 hours.
5. Engage vulnerability management and asset teams to validate patch deployment coverage and confirm no monitored CVEs migrate into the KEV catalog over the next 30 days.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2023-54428 | 7.8 | 2026-12-17 | Graphviz before 16.1.1 contains a use-after-free vulnerability in flat_reorder in lib/dotgen/mincross.c that installs an |
| CVE-2025-71483 | 7.8 | 2026-12-17 | Graphviz before 14.1.3 contains a heap-based out-of-bounds write vulnerability in agstrcanon_bytes that allows attackers |
| CVE-2025-71484 | 7.8 | 2026-12-17 | Graphviz through 16.1.3 contains a heap-based out-of-bounds write vulnerability in the TB_balance function in lib/common |
| CVE-2025-71488 | 7.8 | 2026-12-17 | Graphviz before 16.1.1 contains a use-after-free vulnerability in the flat_edges function of lib/dotgen/flat.c that allo |
| CVE-2025-71490 | 7.8 | 2026-12-17 | Graphviz before 14.1.4 contains a use-after-free vulnerability in dot_position in lib/dotgen/position.c that ignores dot |
| CVE-2025-71493 | 7.8 | 2026-12-17 | Graphviz through 16.1.3 contains a use-after-free vulnerability in the collapse_sets function in lib/dotgen/rank.c that  |
| CVE-2025-71496 | 7.8 | 2026-12-17 | Graphviz before 16.1.1 contains a heap buffer overflow vulnerability in deriveClusters in lib/pack/ccomps.c that reuses  |
| CVE-2025-71499 | 7.8 | 2026-12-17 | Graphviz before 16.1.1 contains a heap-based buffer overflow vulnerability in the dot layout engine because make_aux_edg |
| CVE-2025-71500 | 7.8 | 2026-12-17 | Graphviz before 16.1.1 contains a heap-based buffer overflow in the ortho edge router, where make_new_monotone_poly writ |
| CVE-2025-71501 | 7.8 | 2026-12-17 | Graphviz through 16.1.3 contains a heap-based buffer overflow vulnerability in the ortho edge router that allows attacke |
| CVE-2026-110683 | 9.8 | 2026-12-17 | The RSVPMaker plugin for WordPress is vulnerable to unauthorized modification of data that can lead to privilege escalat |
| CVE-2026-114738 | 8.8 | 2026-12-17 | A flaw was found in the tackle2-hub component of the Migration Toolkit for Applications. The bucket content API does not |
| CVE-2026-114739 | 8.1 | 2026-12-17 | A flaw was found in the tackle2-hub component of the Migration Toolkit for Applications. When extracting uploaded tar ar |
| CVE-2026-123126 | 8.0 | 2026-12-17 | The Export WordPress Pages to Static HTML & PDF — Static Site Export plugin for WordPress is vulnerable to Arbitrary Fil |
| CVE-2026-124075 | 7.2 | 2026-12-17 | The Country and State Selection Addon for Gravity Forms plugin for WordPress is vulnerable to Stored Cross-Site Scriptin |
| CVE-2026-125299 | 7.5 | 2026-12-17 | The Houzez theme for WordPress is vulnerable to PHP Object Injection in all versions up to, and including, 4.4.4 via des |
| CVE-2026-127014 | 8.8 | 2026-12-17 | A flaw was found in GStreamer. By convincing a user to open, play, or generate a thumbnail for a specially crafted MOV o |
| CVE-2026-131860 | 7.2 | 2026-12-17 | The PeproDev Ultimate Invoice plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'billing_email'  |
| CVE-2026-132205 | 7.2 | 2026-12-17 | The YITH WooCommerce Subscription plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'billing_add |
| CVE-2026-135013 | 8.8 | 2026-12-17 | Improper Control of Filename for Include/Require Statement in PHP Program ('PHP Remote File Inclusion') vulnerability in |
| CVE-2026-138348 | 8.8 | 2026-12-17 | Apache Pinot 1.3.0 through 1.6.0 accepts unregistered plan-node types during time-series worker plan deserialization and |
| CVE-2026-138352 | 9.8 | 2026-12-17 | In Apache Pinot versions 1.2.0 through 1.6.0 inclusive, the Protobuf codegen decoder allowed a realtime table configurat |
| CVE-2026-141223 | 7.8 | 2026-12-17 | Improper limitation of a pathname to a restricted directory in the file name conversion code (unicode.cpp) of RARLAB UnR |
| CVE-2026-141224 | 7.8 | 2026-12-17 | An out-of-bounds write in the RAR 2.9/3.x decompression code (unpack30.cpp) of RARLAB UnRAR and RAR before 7.30 allows a |
| CVE-2026-141422 | 7.2 | 2026-12-17 | The Product Delivery Date for WooCommerce – Lite plugin for WordPress is vulnerable to Stored Cross-Site Scripting via t |
| CVE-2026-142166 | 8.8 | 2026-12-17 | Improper neutralization of special elements used in an OS command ('OS command injection') vulnerability in HAVELSAN A.Ş |
| CVE-2026-144097 | 7.1 | 2026-12-17 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Swings Bookings |
| CVE-2026-145196 | 7.1 | 2026-12-17 | A flaw was found in GStreamer's H.264 NAL unit parser. Undersized prefix or slice extension NAL units can cause an integ |
| CVE-2026-145197 | 8.1 | 2026-12-17 | A flaw was found in GStreamer's RTSP server. A race between SETUP/RECORD handling and concurrent TEARDOWN of the same se |
| CVE-2026-145198 | 7.5 | 2026-12-17 | A flaw was found in GStreamer's MIKEY security policy handling within SDP key management attributes. Crafted MIKEY data  |
| CVE-2026-145199 | 7.5 | 2026-12-17 | A flaw was found in GStreamer where uncontrolled recursion in caps/value string parsing and in FLV AMF metadata parsing  |
| CVE-2026-145776 | 7.5 | 2026-12-17 | In Wren:AM before 15.3.2, the legacy remote authentication endpoint /authservice accepts XML requests from the client SD |
| CVE-2026-145777 | 7.5 | 2026-12-17 | In Wren:AM before 15.3.2, the legacy JAX-RPC interface /jaxrpc/SMSObjectIF, used by the remote client SDK, has an operat |
| CVE-2026-146485 | 7.5 | 2026-12-17 | In Wren:AM before 15.3.2, the legacy remote SDK endpoint /jaxrpc, used by ssoadm and the client SDK, does not restrict s |
| CVE-2026-146980 | 8.8 | 2026-12-17 | In Wren:AM through 15.3.1, the /cdcservlet endpoint for cross-domain SSO (CDSSO) of policy agents returns, for a user wi |
| CVE-2026-147383 | 9.8 | 2026-12-17 | A flaw was found in Wasmtime's Cranelift code generator. A remote attacker can exploit this vulnerability by providing a |
| CVE-2026-147386 | 9.8 | 2026-12-17 | A flaw was found in Wasmtime's Cranelift code generator component. An attacker could exploit an overflow vulnerability i |
| CVE-2026-147781 | 7.5 | 2026-12-17 | The MP3 Audio Player – Music Player, Podcast Player & Radio by Sonaar plugin for WordPress is vulnerable to Directory Tr |
| CVE-2026-148246 | 8.8 | 2026-12-17 | GroupSession provided by Japan Total System Co.,Ltd. contains an unsafe reflection vulnerability, which may allow an aut |
| CVE-2026-148741 | 7.1 | 2026-12-17 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Winwar Medi Peppol |
| CVE-2026-149288 | 9.8 | 2026-12-17 | A CLI command authorization RBAC vulnerability was discovered in Nokia SR Linux in versions earlier than 26.7.3, 25.10.6 |
| CVE-2026-150522 | 7.7 | 2026-12-17 | Apache Traffic Server's lua plugin can read past a URL buffer in ts.fetch, resume a coroutine without the Lua VM lock in |
| CVE-2026-150523 | 8.1 | 2026-12-17 | Apache Traffic Server's experimental wasm plugin can free a borrowed server certificate, enter a shared guest VM without |
| CVE-2026-150524 | 8.9 | 2026-12-17 | Apache Traffic Server's ESI plugin trusts unchecked length prefixes and performs misaligned stores when it packs and unp |
| CVE-2026-150526 | 8.2 | 2026-12-17 | Apache Traffic Server's authproxy plugin lets an authenticated client forge the identity headers it forwards to the orig |
| CVE-2026-150531 | 8.1 | 2026-12-17 | Apache Traffic Server can overflow a stack buffer when caching an oversized OCSP response with OCSP stapling enabled.


 |
| CVE-2026-150532 | 8.1 | 2026-12-17 | Apache Traffic Server's prefetch plugin, with --cmcd-nor enabled, writes past a stack buffer when a client sends a CMCD  |
| CVE-2026-150533 | 7.5 | 2026-12-17 | Apache Traffic Server's experimental txn_box plugin crashes on a request whose query string has a pair that no query-fil |
| CVE-2026-150534 | 8.8 | 2026-12-17 | Apache Traffic Server's experimental stek_share plugin can overflow memory when an authenticated Raft peer sends a log e |
| CVE-2026-150535 | 7.5 | 2026-12-17 | Apache Traffic Server's uri_signing plugin chooses the token verification key from the unverified issuer claim, which le |
| CVE-2026-150536 | 9.3 | 2026-12-17 | Apache Traffic Server treats a header name that collides with a well-known header's FNV-1a hash and length as that heade |
| CVE-2026-150537 | 7.4 | 2026-12-17 | Apache Traffic Server accepts an origin certificate whose DNS subjectAltName does not match the origin name if its Commo |
| CVE-2026-150543 | 10.0 | 2026-12-17 | Apache Traffic Server skips IP-based remap ACL rules, allowing access to protected resources, when proxy.config.acl.subj |
| CVE-2026-150547 | 8.2 | 2026-12-17 | Apache Traffic Server's experimental mp4 plugin overflows a stack buffer on 9.x, and reads past it into the rewritten re |
| CVE-2026-150549 | 8.1 | 2026-12-17 | Apache Traffic Server's experimental stale_response plugin lets an unauthenticated client overflow a stack buffer in the |
| CVE-2026-150577 | 10.0 | 2026-12-17 | Apache Traffic Server treats a request with two Transfer-Encoding: chunked field lines as bodyless, so the body is parse |
| CVE-2026-150578 | 7.5 | 2026-12-17 | Apache Traffic Server's regex_remap plugin lets a client redirect a request to an arbitrary host when a substitution pla |
| CVE-2026-150579 | 7.5 | 2026-12-17 | Apache Traffic Server's default redirect.actions policy treats some addresses that reach the local host or internal netw |
| CVE-2026-150582 | 8.6 | 2026-12-17 | Apache Traffic Server's ip_allow method ACLs can be bypassed: denied methods sent in lower or mixed case, nonstandard me |
| CVE-2026-150583 | 7.5 | 2026-12-17 | Apache Traffic Server's ESI plugin can route an ordinary http include to a unix-domain-socket origin that a map_with_rec |
| CVE-2026-150851 | 7.1 | 2026-12-17 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Patrick Posner Sim |
| CVE-2026-150912 | 7.1 | 2026-12-17 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WebFactory Gift Wr |
| CVE-2026-150913 | 7.1 | 2026-12-17 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Icegram Icegram Ma |
| CVE-2026-150914 | 7.1 | 2026-12-17 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Codexpert, Inc CoD |
| CVE-2026-151806 | 8.1 | 2026-12-17 | OrbitPage is an open-source page builder. From version 4.8.0 until 4.21.1, the authenticated-session verifier accepts tw |
| CVE-2026-151956 | 7.2 | 2026-12-17 | The Responsive Thumbnail Slider plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'url' paramete |
| CVE-2026-152070 | 8.8 | 2026-12-17 | Local privilege escalation due to improper authorization in system log collection. The following products are affected:  |
| CVE-2026-152072 | 8.8 | 2026-12-17 | Sensitive information disclosure due to insecure folder permissions. The following products are affected: Acronis Backup |
| CVE-2026-152073 | 8.8 | 2026-12-17 | Arbitrary file read due to improper symbolic link handling. The following products are affected: Acronis Backup extensio |
| CVE-2026-152074 | 8.8 | 2026-12-17 | Local privilege escalation due to improper symbolic link handling. The following products are affected: Acronis Backup p |
| CVE-2026-152076 | 8.8 | 2026-12-17 | Sensitive information disclosure due to improper authorization in the file download endpoint. The following products are |
| CVE-2026-152077 | 7.3 | 2026-12-17 | Stored cross-site scripting (XSS) in the File Manager. The following products are affected: Acronis Backup extension for |
| CVE-2026-152078 | 8.8 | 2026-12-17 | Arbitrary file modification due to improper symbolic link handling. The following products are affected: Acronis Backup  |
| CVE-2026-152079 | 8.8 | 2026-12-17 | Local privilege escalation due to OS command injection vulnerability. The following products are affected: Acronis Backu |
| CVE-2026-152080 | 8.8 | 2026-12-17 | Local privilege escalation due to OS command injection vulnerability. The following products are affected: Acronis Backu |
| CVE-2026-152178 | 8.1 | 2026-12-17 | The default authentication augmentation scripts auth/amSessionCheck.js and auth/populateAsManagedUser.js in Wren:IDM bui |
| CVE-2026-152219 | 7.7 | 2026-12-17 | Source review identified potential credential and metrics disclosure in Cost Management Metrics Operator. Tenant-control |
| CVE-2026-152421 | 8.8 | 2026-12-17 | Deserialization of Untrusted Data vulnerability in GS Plugins GS Testimonial Slider gs-testimonial allows Object Injecti |
| CVE-2026-152656 | 9.8 | 2026-12-17 | Wren:IDM before 7.3.4 allows an unauthenticated attacker to obtain administrator access when self-service user registrat |
| CVE-2026-152671 | 8.1 | 2026-12-17 | Wren:AM through 15.3.1 can use one OAuth 2.0 client's remote key set to verify a JWT presented for another client. The a |
| CVE-2026-152856 | 8.1 | 2026-12-17 | The InstaWP Connect – 1-click WP Staging & Migration plugin for WordPress is vulnerable to Authentication Bypass Leading |
| CVE-2026-152857 | 7.5 | 2026-12-17 | The VikAppointments Services Booking Calendar plugin for WordPress is vulnerable to Directory Traversal in all versions  |
| CVE-2026-152858 | 7.5 | 2026-12-17 | The Events Made Easy plugin for WordPress is vulnerable to Directory Traversal in all versions up to, and including, 3.3 |
| CVE-2026-154106 | 7.3 | 2026-12-17 | GNU SASL SECURID server-side out-of-bounds with malicious input from unauthenticated client |
| CVE-2026-154142 | 9.9 | 2026-12-17 | Incorrect Authorization vulnerability in HAVELSAN A.Ş. Liman MYS allows Accessing Functionality Not Properly Constrained |
| CVE-2026-154144 | 7.0 | 2026-12-17 | Use of Hard-coded Credentials vulnerability in HAVELSAN A.Ş. Liman MYS allows Privilege Escalation.

This issue affects  |
| CVE-2026-154618 | 7.3 | 2026-12-17 | A vulnerability has been found in arthajonar voucher-management-system up to 91e6685736e876356f55bb427669fa022bf70799. T |
| CVE-2026-154619 | 7.3 | 2026-12-17 | A vulnerability was found in arthajonar voucher-management-system up to 91e6685736e876356f55bb427669fa022bf70799. This a |
| CVE-2026-154620 | 7.3 | 2026-12-17 | A vulnerability was determined in arthajonar voucher-management-system up to 91e6685736e876356f55bb427669fa022bf70799. T |
| CVE-2026-154641 | 7.3 | 2026-12-17 | A vulnerability was detected in halo-dev halo up to 2.27.1. The impacted element is an unknown function of the component |
| CVE-2026-154719 | 9.8 | 2026-12-17 | @remix-run/data-table before 1.1.0 contains a sql injection vulnerability in the sql tagged-template helper that treats  |
| CVE-2026-154720 | 7.8 | 2026-12-17 | fermipy 1.4.1 before 1.5.0 contains an insecure deserialization vulnerability in CastroData.create_from_yamlfile that re |
| CVE-2026-154721 | 7.8 | 2026-12-17 | fermipy before 1.5.0 contains an insecure deserialization vulnerability in fermipy.utils.load_npy, which calls np.load w |
| CVE-2026-154722 | 7.8 | 2026-12-17 | bCNC through 1.0.3 contains a code injection vulnerability that allows attackers to execute Python code via G-code lines |
| CVE-2026-154723 | 7.8 | 2026-12-17 | PeakRDL-python 2.0.0 before 4.0.1 contains a code injection vulnerability in the field_enums.py.jinja template, which wr |
| CVE-2026-154724 | 8.8 | 2026-12-17 | Agentica before 1.6.6 contains a sandbox escape vulnerability that allows attackers with sandboxed command execution to  |
| CVE-2026-154729 | 9.8 | 2026-12-17 | Nette php-generator before 4.2.5 contains a code injection vulnerability in Dumper::dumpArguments() that allows attacker |
| CVE-2026-154730 | 7.4 | 2026-12-17 | Scrutiny 0.9.0 before 0.11.0 contains a Flux query injection vulnerability that allows unauthenticated attackers to inje |
| CVE-2026-154731 | 8.8 | 2026-12-17 | WolfStack before 25.50.8 contains an improper authentication vulnerability in the oidc_callback handler that creates ses |
| CVE-2026-154736 | 7.7 | 2026-12-17 | HeadlessX before 2.2.0 contains a server-side request forgery vulnerability that allows API key holders to load arbitrar |
| CVE-2026-154738 | 9.8 | 2026-12-17 | HeadlessX before 2.2.0 contains a missing authentication vulnerability in the dashboard catch-all API proxy route that i |
| CVE-2026-154739 | 7.8 | 2026-12-17 | SQLite through 3.55.0 built with FTS5 contains a heap buffer overflow vulnerability that allows attackers able to execut |
| CVE-2026-154740 | 7.8 | 2026-12-17 | SQLite through 3.55.0 built with FTS5 contains a heap buffer overflow vulnerability in fts5MergePrefixLists() that allow |
| CVE-2026-154747 | 7.0 | 2026-12-17 | FFmpeg before 4.4.7, 5.0 before 5.1.9, 6.0 before 6.1.5, 7.0 before 7.1.4, and 8.0 before 8.0.2 contains a heap out-of-b |
| CVE-2026-154752 | 7.8 | 2026-12-17 | FFmpeg before 4.4.9, 5.0 before 5.1.11, 6.0 before 6.1.7, 7.0 before 7.1.6, 8.0 before 8.0.4, 8.1 before 8.1.4, and 9.0  |
| CVE-2026-154754 | 7.8 | 2026-12-17 | FFmpeg 7.0 before 7.1.6, 8.0 before 8.0.4, and 8.1 before 8.1.3 contains a heap-based buffer overflow in update_input_ar |
| CVE-2026-154760 | 7.0 | 2026-12-17 | FFmpeg before 5.1.11, 6.x before 6.1.7, 7.x before 7.1.6, 8.0.x before 8.0.4, and 8.1.x before 8.1.3 contains a heap-bas |
| CVE-2026-154761 | 7.0 | 2026-12-17 | FFmpeg before 5.1.9, 6.x before 6.1.5, 7.x before 7.1.4, and 8.0.x before 8.0.2 contains a stack-based buffer overflow i |
| CVE-2026-154816 | 8.8 | 2026-12-17 | TurboVNC 2.1 through 3.3.2 contains a heap-based buffer overflow in rfbProcessClientNormalMessage() that allows authenti |
| CVE-2026-154817 | 7.5 | 2026-12-17 | TurboVNC 3.0 through 3.3.2 contains a NULL pointer dereference vulnerability in webSocketsHandshake() that allows unauth |
| CVE-2026-154822 | 9.8 | 2026-12-17 | MintHCM before 4.3.6 contains a weak password recovery vulnerability in AuthController::resetForgetPassword() that allow |
| CVE-2026-154823 | 8.8 | 2026-12-17 | Wexflow before 10.5 contains a weak password recovery vulnerability in the ResetPassword() handler for POST /api/v1/rese |
| CVE-2026-154824 | 7.3 | 2026-12-17 | AdventureLog before 0.14.0 contains a stored cross-site scripting vulnerability in the NoteCard.svelte and NoteModal.sve |
| CVE-2026-154825 | 7.1 | 2026-12-17 | Monoscope before 0.6.32 contains an authorization bypass vulnerability in the alertSingleGetH and alertUpsertPostH handl |
| CVE-2026-154827 | 9.8 | 2026-12-17 | Monoscope before 0.6.32 contains an SQL injection vulnerability in the unauthenticated GET /chart_data_shot endpoint tha |
| CVE-2026-154829 | 8.1 | 2026-12-17 | Waline @waline/vercel before 1.43.7 contains an open redirect vulnerability in the GET /api/oauth callback handler that  |
| CVE-2026-154831 | 7.5 | 2026-12-17 | wide-dhcpv6 through 20080615 contains a stack-based buffer overflow vulnerability in copy_option() in common.c that allo |
| CVE-2026-154832 | 7.8 | 2026-12-17 | libmpeg3 through 1.8 contains a heap-based buffer overflow in get_program_payload() in mpeg3demux.c that appends PES pay |
| CVE-2026-154857 | 8.2 | 2026-12-17 | Axoflow AxoSyslog 4.7.1 through 4.30.x before 4.31.0 has a use-after-free read in the rename() rewrite rule. log_msg_ren |
| CVE-2026-154858 | 7.5 | 2026-12-17 | Axoflow AxoSyslog 4.7.1 through 4.30.x before 4.31.0 has a NULL pointer dereference in the opentelemetry() destination.  |
| CVE-2026-154859 | 7.5 | 2026-12-17 | Axoflow AxoSyslog 4.7.1 through 4.30.x before 4.31.0 has a reachable assertion in partition key hashing. log_template_ha |
| CVE-2026-154860 | 10.0 | 2026-12-17 | A vulnerability was found in BiJetSoft BIOS Report 6.1 B20240815/7.0 B20260212. Impacted is an unknown function of the f |
| CVE-2026-154861 | 7.3 | 2026-12-17 | A vulnerability was determined in Siping Jiuzhou Yitong Technology CmsEasy 7.7.7. The affected element is the function s |
| CVE-2026-154869 | 7.3 | 2026-12-17 | A vulnerability was found in SonicJs-Org SonicJS up to 3.0.1. This vulnerability affects the function resolveCreateDocum |
| CVE-2026-154890 | 9.9 | 2026-12-17 | A privilege escalation flaw was found in Operator Lifecycle Manager v0 (OLMv0) role aggregation as utilized by OpenShift |
| CVE-2026-154975 | 8.7 | 2026-12-17 | A privilege escalation flaw was found in the Red Hat build of Apicurio Registry 3 Operator for OpenShift. When the conso |
| CVE-2026-154998 | 9.1 | 2026-12-17 | A flaw was found in the AWS Load Balancer Operator, deployed through OpenShift Operator Lifecycle Manager v0 (OLMv0). OL |
| CVE-2026-155002 | 8.2 | 2026-12-17 | MongoDB Compass does not properly neutralize special substitution characters that may appear in the host portion of a co |
| CVE-2026-155010 | 7.4 | 2026-12-17 | useSend before 1.11.0 contains an improper restriction of excessive authentication attempts vulnerability in its email s |
| CVE-2026-155011 | 7.5 | 2026-12-17 | Masuit.Tools.AspNetCore before 2026.4.7 contains an XML entity expansion vulnerability in BodyOrDefaultBinderMiddleware. |
| CVE-2026-155018 | 9.1 | 2026-12-17 | Edrys through commit 9aae4c8 contains an authentication bypass vulnerability that allows unauthenticated remote attacker |
| CVE-2026-155021 | 8.3 | 2026-12-17 | Edrys through commit 9aae4c8 contains a prototype pollution vulnerability in the /data/updateLiveClass/:class_id handler |
| CVE-2026-155024 | 7.8 | 2026-12-17 | Gooey through 1.0.8.2 contains an OS command injection vulnerability in the general() formatter in gooey/gui/formatters. |
| CVE-2026-155025 | 7.0 | 2026-12-17 | Sudo 1.9.9 through 1.9.17p2 contains a double free vulnerability in the DSO-based command intercept implementation in sr |
| CVE-2026-155088 | 8.1 | 2026-12-17 | In JetBrains Datalore before 2026.3 remote code execution was possible via SQL injection in public interactive report ta |
| CVE-2026-89433 | 8.8 | 2026-12-17 | The Dokan Pro plugin for WordPress is vulnerable to PHP Object Injection in all versions up to, and including, 5.3.5 via |
| CVE-2026-115944 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-118362 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-120510 | 8.1 | 2026-12-17 | IBM SDK, Java Technology Edition 7.1.5.33 and 8.0.8.75 on Power hardware contains a flaw in the hardware accelerated AES |
| CVE-2026-122089 | 8.8 | 2026-12-17 | IBM SDK, Java Technology Edition 7.1.5.33 and 8.0.8.75 may allow an attacker to induce out of bounds reads and writes du |
| CVE-2026-123825 | 8.1 | 2026-12-17 | IBM SDK, Java Technology Edition 7.1.5.33 and 8.0.8.75 may allow an attacker to induce out of bounds reads and writes du |
| CVE-2026-125899 | 7.8 | 2026-12-17 | IBM SDK, Java Technology Edition 7.1.5.33 and 8.0.8.75 may allow an attacker to induce out of bounds reads and writes du |
| CVE-2026-125919 | 8.1 | 2026-12-17 | IBM SDK, Java Technology Edition 7.1.5.33 and 8.0.8.75 may allow an attacker to induce out of bounds reads and writes du |
| CVE-2026-127175 | 8.1 | 2026-12-17 | IBM SDK, Java Technology Edition 7.1.5.33 and 8.0.8.75 may allow an attacker to induce out of bounds reads and writes du |
| CVE-2026-127225 | 9.1 | 2026-12-17 | The Govee Home Android application (com.govee.home) through 7.6.21 embeds the HS256 secret used to sign session tokens a |
| CVE-2026-127226 | 9.1 | 2026-12-17 | The Govee Home cloud API (app2.govee.com) before November 16, 2026 contains an improper restriction of excessive authent |
| CVE-2026-134653 | 7.5 | 2026-12-17 | A remote attacker can cause excessive memory and CPU consumption in SpamAssassin, ending scans, stopping spamd and bypas |
| CVE-2026-134724 | 7.5 | 2026-12-17 | A remote attacker can cause excessive memory and CPU consumption in SpamAssassin's learning and markup removal tools, st |
| CVE-2026-134736 | 7.5 | 2026-12-17 | A remote attacker can tie up SpamAssassin's scanning processes and bypass spam scoring by sending a message with crafted |
| CVE-2026-138548 | 7.5 | 2026-12-17 | A remote attacker who can connect to spamd from a host that --allowed-ips does not allow can cause a denial of service i |
| CVE-2026-145765 | 7.5 | 2026-12-17 | A remote attacker can get DKIM author signature and welcomelist passes for forged mail in SpamAssassin by sending a mess |
| CVE-2026-147813 | 7.5 | 2026-12-17 | Cudy TR3000 before 2.5.42 contains an OS command injection vulnerability in the mesh agent's router/batchcmd handler tha |
| CVE-2026-150048 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin's spamd by sending a me |
| CVE-2026-155000 | 8.8 | 2026-12-17 | A failure to neutralize special characters in externally supplied text allows a remote endpoint that a user connects to  |
| CVE-2026-155113 | 9.4 | 2026-12-17 | AnthonyGress lab-dash before version 2.0.0 contains a hard-coded JWT signing secret embedded across multiple backend sou |
| CVE-2026-115939 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-118416 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-118473 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-118980 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin, when the ExtractText p |
| CVE-2026-119454 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-119455 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption in SpamAssassin by sending a message with crafted header fields.
T |
| CVE-2026-119456 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-119464 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-120137 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-120181 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption in SpamAssassin by sending a message with a crafted MIME part head |
| CVE-2026-120183 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-134621 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-134723 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-134737 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU and memory consumption and bypass of spam scoring in SpamAssassin by sending a |
| CVE-2026-137282 | 7.5 | 2026-12-17 | A remote attacker can cause excessive memory consumption and bypass of spam scanning in SpamAssassin by sending a messag |
| CVE-2026-137332 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-137712 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-137808 | 7.5 | 2026-12-17 | A remote attacker can cause excessive memory consumption in SpamAssassin by sending crafted messages.
  This issue affec |
| CVE-2026-138116 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-138228 | 9.8 | 2026-12-17 | A remote attacker can use SpamAssassin to flood DNS blocklists and other name servers with queries by sending a crafted  |
| CVE-2026-138233 | 7.5 | 2026-12-17 | A remote attacker can cause excessive memory consumption in SpamAssassin by sending a message with crafted address heade |
| CVE-2026-138234 | 7.5 | 2026-12-17 | A remote attacker can cause excessive memory consumption in SpamAssassin by sending a message with crafted From header f |
| CVE-2026-138260 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU and memory consumption in SpamAssassin by sending a message with crafted MIME  |
| CVE-2026-138587 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-138601 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-138680 | 7.5 | 2026-12-17 | A remote attacker can cause excessive CPU consumption and bypass of spam scoring in SpamAssassin by sending a message wi |
| CVE-2026-149556 | 9.3 | 2026-12-17 | VMware ESX, Workstation, and Fusion contain a heap out-of-bounds memory access vulnerability in the SVGA device. A malic |
| CVE-2026-149557 | 9.3 | 2026-12-17 | VMware Workstation and Fusion contain a heap-overflow vulnerability in the 9PFS shared folders feature. A malicious acto |
| CVE-2026-149558 | 9.3 | 2026-12-17 | VMware Workstation and Fusion contain an out-of-bounds write vulnerability in the VMXNET3 virtual network adapter. A mal |
| CVE-2026-149559 | 8.1 | 2026-12-17 | VMware Workstation for Windows contains a reparse point abuse vulnerability in the HGFS shared folders feature. A malici |
| CVE-2026-149560 | 7.8 | 2026-12-17 | VMware Workstation for Windows contains a local privilege escalation vulnerability in the VMware Authorization Service.  |
| CVE-2026-149561 | 7.8 | 2026-12-17 | VMware Workstation for Windows contains a local privilege escalation vulnerability in the VMware Authorization Service c |
| CVE-2026-149562 | 7.3 | 2026-12-17 | VMware Workstation contains a directory-traversal vulnerability in the handling of the log file path in VMX configuratio |
| CVE-2026-149565 | 8.8 | 2026-12-17 | VMware vCenter contains a command-injection vulnerability in the SMB workflow. A malicious actor with write access to th |
| CVE-2026-149566 | 7.2 | 2026-12-17 | VMware vCenter contains an authenticated command-injection vulnerability in the sendmail workflow. A malicious actor wit |
| CVE-2026-149567 | 7.2 | 2026-12-17 | VMware vCenter contains a server-side request forgery (SSRF) vulnerability in the API Gateway. A malicious actor with ne |
| CVE-2026-149568 | 8.8 | 2026-12-17 | VMware Workstation, Fusion, and Remote Console contain an out-of-bounds write vulnerability. A malicious actor who convi |
| CVE-2026-151627 | 7.3 | 2026-12-17 | OS command injection in the GoFunction bundling in the Amazon Web Services (AWS) Cloud Development Kit (CDK) @aws-cdk/aw |
| CVE-2026-152764 | 7.5 | 2026-12-17 | Allocation of resources without limits in the request handling of Amazon aws-smithy-http-server before 0.69.0 and aws-sm |
| CVE-2026-154876 | 7.0 | 2026-12-17 | A vulnerability was identified in Malwarebytes 5.7.3.376 on Windows. Affected is the function DoDbMaintenanceHook in the |
| CVE-2026-154878 | 7.5 | 2026-12-17 | A weakness has been identified in Dennis Bush UFTP up to 4.10.2/5.0.4. Affected by this issue is the function get_naks o |
| CVE-2026-155134 | 8.8 | 2026-12-17 | BBOT's `gitdumper` module could be made to run arbitrary commands on the scanning host by a web server exposing a crafte |
| CVE-2021-48030 | 7.5 | 2026-12-17 | http-server-spa 1.0.0 through 1.3.0 contains a path traversal vulnerability in the server.js request handler that allows |
| CVE-2026-103947 | 9.1 | 2026-12-17 | Nessus versions prior to 10.12.5 do not sufficiently verify the integrity of plugin archives obtained through the plugin |
| CVE-2026-127059 | 7.5 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow a remote attacker to obtain sensitive information due to improper acce |
| CVE-2026-128863 | 8.8 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-128873 | 8.3 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow a remote authenticated attacker to obtain sensitive information due to |
| CVE-2026-129791 | 8.1 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow a low privileged attacker to bypass authentication due to improper val |
| CVE-2026-132158 | 8.8 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-132160 | 8.8 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow an attacker to execute arbitrary code due to improper enforcement of s |
| CVE-2026-132162 | 8.8 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow a remote attacker to place hostile instructions in the Assistant proce |
| CVE-2026-132163 | 8.5 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-132164 | 8.6 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow a remote attacker to obtain sensitive information due to a server-side |
| CVE-2026-132167 | 8.8 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow an authenticated attacker to bypass authentication and gain administra |
| CVE-2026-132168 | 8.8 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow an authenticated attacker to execute arbitrary code due to improper pr |
| CVE-2026-132170 | 8.1 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow a remote authenticated attacker to obtain sensitive information due to |
| CVE-2026-132171 | 8.8 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-132174 | 7.1 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow a remote authenticated attacker to obtain sensitive information due to |
| CVE-2026-132178 | 7.5 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-132193 | 8.1 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.1 could allow an unauthenticated remote attacker to execute unauthorized workflow ac |
| CVE-2026-134532 | 8.8 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.2 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-135900 | 7.4 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.3 could allow a remote attacker to bypass security restrictions due to improper auth |
| CVE-2026-136176 | 7.1 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.3 could allow a remote authenticated attacker to obtain sensitive information due to |
| CVE-2026-136205 | 8.8 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.3 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-136239 | 8.3 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.3 could allow a remote authenticated attacker to bypass security restrictions due to |
| CVE-2026-136634 | 8.8 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.3 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-136636 | 8.8 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.3 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-136646 | 7.5 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.3 could allow a remote attacker to obtain sensitive information due to improper acce |
| CVE-2026-136661 | 7.7 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.3 could allow a remote authenticated attacker to obtain sensitive information due to |
| CVE-2026-136662 | 8.8 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.3 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-136664 | 8.8 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.3 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-137608 | 8.8 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.3 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-140345 | 8.2 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.3 could allow a remote attacker to obtain sensitive information due to improper acce |
| CVE-2026-141278 | 7.1 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.4 could allow a remote authenticated attacker to obtain sensitive information due to |
| CVE-2026-141284 | 7.1 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.4 could allow a remote authenticated attacker to execute arbitrary code due to impro |
| CVE-2026-141292 | 7.5 | 2026-12-17 | IBM Langflow OSS 1.0.0 through 1.13.4 could allow a remote attacker to cause a denial of service due to uncontrolled res |
| CVE-2026-154879 | 7.3 | 2026-12-17 | A security vulnerability has been detected in Nextblock CMS up to 0.23.11. This affects the function completeSetup of th |
| CVE-2026-155139 | 9.9 | 2026-12-17 | Source review identified potential node compromise through Kernel Module Management's BootModuleConfig resources. A tena |
| CVE-2026-155143 | 8.5 | 2026-12-17 | SigNoz from 0.18.0 before 0.156.0 contains an sql injection vulnerability that allows authenticated Viewer users to inje |
| CVE-2026-155144 | 8.5 | 2026-12-17 | SigNoz from 0.95.0 before 0.156.0 contains a server-side request forgery vulnerability that allows authenticated Editors |
| CVE-2026-155153 | 7.5 | 2026-12-17 | Pebble Templates through 4.2.1 contains a path traversal vulnerability in ClasspathLoader that allows attackers to escap |
| CVE-2026-155155 | 7.5 | 2026-12-17 | pdf.js-extract 1.0.0 before 1.0.2 contains a path traversal vulnerability in getAttachments() that returns raw /Embedded |
| CVE-2026-155156 | 7.0 | 2026-12-17 | chrome-php/chrome before 1.17.1 contains an insecure temporary file vulnerability in BrowserProcess::createTempDir() tha |
| CVE-2026-155158 | 7.5 | 2026-12-17 | pdf-reader through 2.16.0 contains an unchecked loop condition vulnerability in XRef#load_xref_table in lib/pdf/reader/x |
| CVE-2026-155159 | 7.5 | 2026-12-17 | pdf-reader through 2.16.0 contains a denial of service vulnerability in PDF::Reader::Filter::Flate#zlib_inflate that inf |
| CVE-2026-155165 | 7.5 | 2026-12-17 | Html2Markdown 8.0.0.21 before 8.1.5.39 contains an uncontrolled recursion vulnerability in MarkdownRenderer that allows  |
| CVE-2026-155170 | 8.8 | 2026-12-17 | pgsql-deparser before 13.20.1, 14.2.1, 15.2.1, 16.2.2, 17.19.1 and 18.5.10 contains an SQL injection vulnerability becau |
| CVE-2026-155172 | 7.4 | 2026-12-17 | CoAI through 4.0.0 contains a rate limit bypass vulnerability that allows unauthenticated attackers to evade per-IP limi |
| CVE-2026-155175 | 7.5 | 2026-12-17 | FlightAware dump1090-fa 3.8.0 through 11.1 contains a NULL pointer dereference vulnerability in moveNetClient() in net_i |
| CVE-2026-74910 | 9.9 | 2026-12-17 | An unauthenticated remote code execution is possible in RackTables due to a combination of two weaknesses in the install |
| CVE-2022-51036 | 9.8 | 2026-12-17 | Landray OA contains an unauthenticated remote code execution vulnerability in the /data/sys-common/treexml.tmpl endpoint |
| CVE-2026-103948 | 7.2 | 2026-12-17 | Nessus versions prior to 10.12.5 improperly handle inconsistent length values in compiled plugin files. An authenticated |
| CVE-2026-103950 | 7.2 | 2026-12-17 | A type confusion vulnerability exists in Nessus versions prior to 10.12.5 in the processing of compiled plugin files. An |
| CVE-2026-103951 | 7.2 | 2026-12-17 | An out-of-bounds write vulnerability exists in Nessus versions prior to 10.12.5 in the processing of compiled plugin fil |
| CVE-2026-119453 | 7.5 | 2026-12-17 | IBM Content Cortex 26.0.0.0 and  26.0.1.0 could allow a remote authenticated attacker to execute arbitrary code due to u |
| CVE-2026-119537 | 8.5 | 2026-12-17 | IBM Content Cortex 26.0.0.0 and 26.0.1.0 could allow a remote authenticated attacker to obtain sensitive information due |
| CVE-2026-119538 | 7.5 | 2026-12-17 | IBM Content Cortex 26.0.0.0 and 26.0.1.0 could allow a remote authenticated attacker to execute arbitrary code due to im |
| CVE-2026-119539 | 8.5 | 2026-12-17 | IBM Content Cortex 26.0.0.0 and 26.0.1.0 could allow a remote authenticated attacker to obtain sensitive information due |
| CVE-2026-119540 | 9.0 | 2026-12-17 | IBM Content Cortex 26.0.0.0 and 26.0.1.0 could allow a remote authenticated attacker to execute arbitrary code due to im |
| CVE-2026-119541 | 9.9 | 2026-12-17 | IBM Content Cortex 26.0.0.0 and 26.0.1.0 could allow a remote authenticated attacker to execute arbitrary code due to im |
| CVE-2026-123143 | 7.5 | 2026-12-17 | IBM Content Cortex 26.0.0.0 and 26.0.1.0 could allow a remote authenticated attacker to execute arbitrary code due to us |
| CVE-2026-124592 | 8.8 | 2026-12-17 | IBM Content Cortex 26.0.0.0 could allow a remote authenticated attacker to execute arbitrary code due to improper neutra |
| CVE-2026-125290 | 8.8 | 2026-12-17 | IBM Content Cortex 26.0.0.0 could allow an authenticated attacker to execute arbitrary code due to unsafe reflection. An |
| CVE-2026-131891 | 7.7 | 2026-12-17 | A stored SQL injection vulnerability exists in Tenable Security Center versions prior to 6.10.0 in report definitions. A |
| CVE-2026-131892 | 7.7 | 2026-12-17 | Tenable Security Center versions prior to 6.10.0 allow a client to choose the authentication path used for service reque |
| CVE-2026-131893 | 8.8 | 2026-12-17 | When certificate authentication is enabled, Tenable Security Center versions prior to 6.10.0 verify certain internal tok |
| CVE-2026-131895 | 7.7 | 2026-12-17 | An SQL injection vulnerability exists in Tenable Security Center versions prior to 6.10.0 in a query parameter used when |
| CVE-2026-131897 | 9.1 | 2026-12-17 | A command injection vulnerability exists in Tenable Security Center versions prior to 6.10.0 in the import of archive fi |
| CVE-2026-136658 | 7.7 | 2026-12-17 | IBM WebSphere Application Server - Liberty 17.0.0.3 through 26.0.0.11 could allow a remote authenticated attacker to obt |
| CVE-2026-137380 | 9.1 | 2026-12-17 | IBM WebSphere Extreme Scale 8.6.1.0 through 8.6.2.2 could allow a remote authenticated attacker to obtain sensitive info |
| CVE-2026-137661 | 9.1 | 2026-12-17 | IBM WebSphere Application Server 8.5 and 9.0 could allow a remote attacker to cause a denial of service due to missing a |
| CVE-2026-143945 | 9.8 | 2026-12-17 | A use-after-free in the JSON parser of V8, the JavaScript engine bundled with Node.js, lets malformed input corrupt proc |
| CVE-2026-148670 | 8.7 | 2026-12-17 | IBM WebSphere Application Server - Liberty 17.0.0.3 through 26.0.0.11 and IBM WebSphere Application Server 8.5, and 9.0  |
| CVE-2026-150955 | 7.1 | 2026-12-17 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in e4jvikwp VikBookin |
| CVE-2026-150956 | 7.1 | 2026-12-17 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in e4jvikwp VikBookin |
| CVE-2026-150957 | 8.8 | 2026-12-17 | Cross-Site Request Forgery (CSRF) vulnerability in e4jvikwp VikBooking Hotel Booking Engine & PMS vikbooking allows Cros |
| CVE-2026-152689 | 8.2 | 2026-12-17 | A missing authentication vulnerability exists in an internal Tenable Security Center service. An unauthenticated, remote |
| CVE-2026-152695 | 7.1 | 2026-12-17 | An improper access control vulnerability exists in Tenable Security Center. An authenticated, remote Security Manager in |
| CVE-2026-152696 | 8.8 | 2026-12-17 | A missing authorization vulnerability exists in Tenable Security Center in the function that switches the current user's |
| CVE-2026-152699 | 8.1 | 2026-12-17 | An improper privilege management vulnerability exists in Tenable Security Center in the user update API. Role changes ar |
| CVE-2026-152701 | 8.1 | 2026-12-17 | An incorrect authorization vulnerability exists in Tenable Security Center in the function that switches the current use |
| CVE-2026-155066 | 9.9 | 2026-12-17 | Source review identified potential unauthorized hardware and managed-cluster actions in ORAN O2 IMS. Tenant-created Allo |
| CVE-2026-119314 | 9.9 | 2026-12-17 | A command injection vulnerability exists in the AD Events Listener of Tenable Identity Exposure on-premises versions 3.9 |
| CVE-2026-131878 | 7.7 | 2026-12-17 | An SQL injection vulnerability exists in Tenable Security Center versions prior to 6.10.0 in the handling of credential  |
| CVE-2026-131883 | 7.4 | 2026-12-17 | Tenable Security Center versions prior to 6.10.0 do not invalidate login tokens when a user logs out or an account is lo |
| CVE-2026-131888 | 9.9 | 2026-12-17 | An SQL injection vulnerability exists in Tenable Security Center versions prior to 6.10.0 in a vulnerability analysis fi |
| CVE-2026-131889 | 9.1 | 2026-12-17 | A command injection vulnerability exists in Tenable Security Center versions prior to 6.10.0 in the handling of uploaded |
| CVE-2026-149929 | 7.5 | 2026-12-17 | Unverified ownership of the default S3 bucket in the training and AI Registry workflows in AWS SageMaker Python SDK befo |
| CVE-2026-150239 | 8.1 | 2026-12-17 | rsyncwrapper versions prior to 4.0.0 contain an OS command injection vulnerability in lib/rsyncwrapper.js. The library a |
| CVE-2026-150292 | 8.2 | 2026-12-17 | Use of non-canonical URL paths in the credential scope check in Strands Shell before 0.7.2 might allow an actor who can  |
| CVE-2026-150370 | 7.4 | 2026-12-17 | Use of non-canonical URL paths in the URL allowlist check in Strands Shell before 0.7.2 might allow an actor who can inf |
| CVE-2026-155242 | 9.6 | 2026-12-17 | Use after free in FileAPI in Google Chrome prior to 159.0.8154.112 allowed a remote attacker to execute arbitrary code o |
| CVE-2026-155243 | 8.8 | 2026-12-17 | Use after free in XML in Google Chrome prior to 159.0.8154.112 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-155247 | 8.3 | 2026-12-17 | Use after free in Prerender in Google Chrome prior to 159.0.8154.112 allowed a remote attacker who had compromised the r |
| CVE-2026-155248 | 8.3 | 2026-12-17 | Use after free in FileSystem in Google Chrome prior to 159.0.8154.112 allowed a remote attacker who had compromised the  |
| CVE-2026-155249 | 8.8 | 2026-12-17 | Buffer overflow in Media in Google Chrome prior to 159.0.8154.112 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-155253 | 8.8 | 2026-12-17 | Use after free in Browser in Google Chrome prior to 159.0.8154.112 allowed a remote attacker leveraging social engineeri |
| CVE-2026-155254 | 8.8 | 2026-12-17 | Use after free in Layout in Google Chrome prior to 159.0.8154.112 allowed a remote attacker to potentially execute arbit |
| CVE-2026-155255 | 7.4 | 2026-12-17 | Non-equivalent data transformation in TrustedWebActivities in Google Chrome on on Android prior to 159.0.8154.112 allowe |
| CVE-2026-82831 | 8.1 | 2026-12-17 | IBM Guardium Data Protection 12.2 could allow a remote attacker to execute arbitrary commands due to improper neutraliza |
| CVE-2026-84227 | 7.0 | 2026-12-17 | IBM Guardium Data Protection 12.2 contains a TOCTOU (time-of-check to time-of-use) race condition vulnerability in the p |
| CVE-2026-152674 | 7.2 | 2026-12-17 | Incorrect authorization in the identity provider group mapping feature of Loom for AWS before version 1.8.2 might allow  |
| CVE-2026-152992 | 7.2 | 2026-12-17 | Authorization bypass through a user-controlled key in the resource group isolation feature of Loom for AWS before versio |
| CVE-2026-152993 | 7.6 | 2026-12-17 | Authorization bypass through a user-controlled key in the tool server credential storage feature of Loom for AWS before  |
| CVE-2026-152994 | 8.1 | 2026-12-17 | Incorrect authorization in multiple features of Loom for AWS before version 1.10.6 might allow an authenticated user to  |
| CVE-2026-152996 | 8.1 | 2026-12-17 | Cross-site scripting in the OAuth authorization endpoint handling of Loom for AWS before version 1.9.0 might allow a thi |
| CVE-2026-154223 | 7.5 | 2026-12-17 | Access of resource using incompatible type in the MQTT5 client in AWS aws-c-mqtt before 1.1.2 might allow a remote actor |
| CVE-2026-123793 | 9.8 | 2026-12-17 | An unauthenticated attacker can fully view and modify the device's network and Modbus configuration through unprotected  |
| CVE-2026-147536 | 9.8 | 2026-12-17 | In all versions of Crebri ERP, an unauthenticated attacker can access the password reset token for any user allowing the |
| CVE-2026-147700 | 7.4 | 2026-12-17 | The dsrcts_server service listens on TCP port 8887 without authentication. It accepts a port number and data from networ |
| CVE-2026-147701 | 9.1 | 2026-12-17 | The dsrcts_server service listens on TCP port 8887 and exposes critical file creation functionality without requiring au |
| CVE-2026-147761 | 8.8 | 2026-12-17 | The Tozed ZLT X300 5G CPE router contains an OS command injection vulnerability in the TR-069/CWMP client daemon. A spec |
| CVE-2026-109489 | 8.1 | 2026-12-17 | Reliance on untrusted inputs in a security decision in Microsoft Entra ID allows an authorized attacker to elevate privi |
| CVE-2026-116716 | 8.6 | 2026-12-17 | Missing authorization in Azure AI Foundry allows an unauthorized attacker to disclose information over a network. |
| CVE-2026-122186 | 9.3 | 2026-12-17 | Improper neutralization of special elements used in an sql command ('sql injection') in Microsoft Dataverse allows an un |
| CVE-2026-124115 | 8.6 | 2026-12-17 | Improper neutralization of special elements in M365 Copilot allows an unauthorized attacker to disclose information over |
| CVE-2026-124132 | 8.2 | 2026-12-17 | Improper neutralization of special elements used in a command ('command injection') in M365 Copilot allows an unauthoriz |
| CVE-2026-125148 | 9.8 | 2026-12-17 | Authentication bypass by spoofing in Microsoft Purview allows an unauthorized attacker to elevate privileges over a netw |
| CVE-2026-125457 | 8.1 | 2026-12-17 | Exposure of sensitive information to an unauthorized actor in M365 Copilot allows an unauthorized attacker to disclose i |
| CVE-2026-136560 | 7.4 | 2026-12-17 | Improper neutralization of input during web page generation ('cross-site scripting') in Azure Synapse allows an unauthor |
| CVE-2026-139928 | 7.5 | 2026-12-17 | Insufficient verification of data authenticity in Microsoft Exchange Online allows an unauthorized attacker to perform s |
| CVE-2026-155310 | 7.8 | 2026-12-17 | A security issue exists within Oxford Instruments Imaris Viewer due to an uninitialized pointer. An attacker could lever |
| CVE-2026-155311 | 7.8 | 2026-12-17 | A security issue exists within Oxford Instruments Imaris Viewer due to a memory corruption vulnerability. The vulnerabil |
| CVE-2026-155354 | 8.1 | 2026-12-17 | Stump before 0.1.15 contains an open redirect vulnerability in the OIDC login flow that allows unauthenticated attackers |
| CVE-2026-155357 | 7.2 | 2026-12-17 | Shelfmark 1.1.0 before 1.7.1 contains an insufficient session expiration vulnerability that allows demoted administrator |
| CVE-2026-155359 | 7.5 | 2026-12-17 | OpenGist before 1.16.0 contains an incorrect authorization vulnerability in the GitHttp handler that allows unauthentica |
| CVE-2026-155360 | 7.1 | 2026-12-17 | Floci 1.5.5 before 2.7.0 contains an authorization bypass vulnerability in disk-backed S3 storage that allows authentica |
| CVE-2026-155362 | 7.8 | 2026-12-17 | PyBioNetGen before 0.8.8 contains a code injection vulnerability in the SBML-to-BNGL atomizer that allows attackers to e |
| CVE-2026-155363 | 7.8 | 2026-12-17 | kafe2 through 2.11.0 contains an incomplete denylist vulnerability in _parse_function() in yaml_drepr.py that allows att |
| CVE-2026-155364 | 7.8 | 2026-12-17 | Ethoscopy before 3.0.1 contains a code injection vulnerability in load_ethoscope_metadata() and load_ethoscope_light_sch |
| CVE-2026-155365 | 7.8 | 2026-12-17 | ComfyUI-Apt_Preset before 9.2.11 contains an eval injection vulnerability in the math_calculate node, which passes the c |
| CVE-2026-155366 | 8.8 | 2026-12-17 | nonebot-plugin-calc24 before 1.3.15 contains an eval injection vulnerability in xj_calc24.calc_b_main() that allows chat |
| CVE-2026-155367 | 7.8 | 2026-12-17 | EleutherAI lm-evaluation-harness 0.4.7 through 0.4.13 contains a code injection vulnerability in the SCORE math grader,  |
| CVE-2026-155368 | 7.6 | 2026-12-17 | Prowler 5.8.0 through 5.55.0 contains a missing authorization vulnerability in Lighthouse AI viewsets that declare no re |
| CVE-2026-155369 | 7.1 | 2026-12-17 | Rocket.Chat before 9.0.0 contains a NoSQL injection vulnerability that allows authenticated users with manage-own integr |
| CVE-2026-134905 | 9.8 | 2026-12-18 | Tenda HG15 AX1500 Wi-Fi VoIP XPON ONT
ships with hard-coded credentials for the administrative interface, including the  |
| CVE-2026-142705 | 8.7 | 2026-12-18 | Release 0.77.4 added two gRPC methods for the remote filestore, FSWriteBuffer and FSDelete. Their permission check lists |
| CVE-2026-144285 | 10.0 | 2026-12-18 | Netis Systems MW5360 Router
 contains a hidden, undocumented function in its web management interface, which could allow |
| CVE-2026-146410 | 7.1 | 2026-12-18 | Tenda HG15 AX1500 Wi-Fi VoIP XPON ONT 

contains an undocumented pre-authentication backdoor that allows an unauthentica |
| CVE-2026-155178 | 9.9 | 2026-12-18 | A vulnerability was found in DrayTek Vigor2960 1.5.1.6. This vulnerability affects the function app_guest_export of the  |
| CVE-2026-94551 | 7.5 | 2026-12-18 | nfdump is a suite of tools for collecting, processing, and analyzing NetFlow, IPFIX, and sFlow data from network devices |
| CVE-2026-134906 | 7.5 | 2026-12-18 | DPS Telecom NetGuardian 832A G5 uses non-unique default administrative and SNMP credentials, stores and displays the adm |
| CVE-2026-134911 | 9.8 | 2026-12-18 | DPS Telecom NetGuardian 832A G5 associates web administrative authorization with the apparent source network address rat |
| CVE-2026-140328 | 8.2 | 2026-12-18 | DPS Telecom NetGuardian 832A G5 contains an out-of-bounds write in DCP message processing. An unauthenticated remote att |
| CVE-2026-140438 | 8.2 | 2026-12-18 | DPS Telecom NetGuardian 832A G5 does not authenticate DCP messages before processing critical device operations. An unau |
| CVE-2026-141678 | 7.5 | 2026-12-18 | DPS Telecom NetGuardian 832A G5 permits administrative credentials to be transmitted over an unencrypted HTTP connection |
| CVE-2026-142704 | 8.7 | 2026-12-18 | The VQL function collect_client() accepts org_id. When set, it calls SwitchDefaultOrg() on the query's shared ServerACLM |
| CVE-2026-144495 | 8.2 | 2026-12-18 | DPS Telecom NetGuardian 832A G5 contains a stack based buffer overflow in its HTTP request processing. An unauthenticate |
| CVE-2026-146742 | 7.5 | 2026-12-18 | DPS Telecom NetGuardian 832A G5 uses reversible XOR based obfuscation to protect stored configuration data. An attacker  |
| CVE-2026-146745 | 7.5 | 2026-12-18 | DPS Telecom NetGuardian 832A G5 firmware contains a nonunique TLS private key shared across multiple devices. An attacke |
| CVE-2026-147469 | 7.5 | 2026-12-18 | DPS Telecom NetGuardian 832A G5 firmware contains a hard coded cryptographic key shared across devices for the optional  |
| CVE-2026-147838 | 7.7 | 2026-12-18 | The fs and fs_sparse accessors need only READ_RESULTS. A deny list keeps VQL users out of /acl, /backups, /config, /orgs |
| CVE-2026-149190 | 8.8 | 2026-12-18 | DPS Telecom NetGuardian 832A G5 does not cryptographically verify the authenticity of firmware images before installatio |
| CVE-2026-155181 | 9.9 | 2026-12-18 | A vulnerability was identified in DrayTek Vigor2960 1.5.1.6. Impacted is the function doAPMUpload of the file mainfuncti |
| CVE-2026-155182 | 9.9 | 2026-12-18 | A security flaw has been discovered in DrayTek Vigor2960 1.5.1.6. The affected element is an unknown function of the fil |
| CVE-2026-155183 | 9.1 | 2026-12-18 | A weakness has been identified in DrayTek Vigor2960 up to 1.5.1.6. The impacted element is the function sub_14914 of the |
| CVE-2026-97392 | 9.4 | 2026-12-18 | Prism Coder provides persistent session memory for AI coding agents. Prior to version 19.2.5, the HTTP bridge forwards n |
| CVE-2026-142779 | 8.8 | 2026-12-18 | Authentication bypass using an alternate path or channel issue exists in Yamaha wireless LAN access points, which may al |
| CVE-2026-149932 | 10.0 | 2026-12-18 | TPDIN-SC48-20 V3 switch board firmware versions prior to 3.2.0 are vulnerable to missing authentication on administrativ |
| CVE-2026-149933 | 10.0 | 2026-12-18 | TPDIN-SC48-20 V3 switch board firmware versions prior to 3.2.0 are vulnerable to improper verification of firmware updat |
| CVE-2026-149934 | 10.0 | 2026-12-18 | TPDIN-SC48-20 V3 switch board firmware versions prior to 3.2.0 use hard-coded credentials for Telnet and SNMP access. Te |
| CVE-2026-149935 | 9.3 | 2026-12-18 | TPDIN-SC48-20 V3 switch board firmware versions prior to 3.2.0 are vulnerable to cross-site request forgery, performing  |
| CVE-2026-149936 | 9.1 | 2026-12-18 | TPDIN-SC48-20 V3 switch board firmware versions prior to 3.2.0 are vulnerable to improper authentication, accepting an e |
| CVE-2026-152143 | 7.5 | 2026-12-18 | The EasyFlow .NET developed by DigiWin has an Arbitrary File Read vulnerability. Unauthenticated remote attackers can ex |
| CVE-2026-152144 | 7.5 | 2026-12-18 | The EasyFlow .NET developed by DigiWin has a SQL Injection vulnerability. Unauthenticated remote attackers can inject ar |
| CVE-2026-152145 | 7.5 | 2026-12-18 | The EasyFlow .NET developed by DigiWin has a SQL Injection vulnerability. Unauthenticated remote attackers can inject ar |
| CVE-2026-152146 | 7.5 | 2026-12-18 | The EasyFlow .NET developed by DigiWin has a SQL Injection vulnerability. Unauthenticated remote attackers can inject ar |
| CVE-2026-152148 | 8.8 | 2026-12-18 | The EasyFlow .NET developed by DigiWin has an Arbitrary File Upload vulnerability. Authenticated remote attackers can up |
| CVE-2026-152150 | 7.5 | 2026-12-18 | The EasyFlow GP developed by DigiWin has a SQL Injection vulnerability. Unauthenticated remote attackers can inject arbi |
| CVE-2026-155190 | 7.3 | 2026-12-18 | A vulnerability was identified in Hippyll StaffManagementSystem up to e86f42664ccfff9bcc515503ae68de28d811b74f. This vul |
| CVE-2026-155439 | 7.5 | 2026-12-18 | In HAProxy 3.2 before 3.2.29, 3.3 before 3.3.20, 3.4 before 3.4.10 and 3.5 before 3.5.1, the QUIC multiplexer (mux-quic) |
| CVE-2026-155440 | 7.5 | 2026-12-18 | In HAProxy 3.4 before 3.4.10 and 3.5 before 3.5.1, the HTTP/2 multiplexer (mux-h2) does not reject a HEADERS frame recei |
| CVE-2026-155448 | 7.5 | 2026-12-18 | The serde_yaml crate through 0.9.34 for Rust has excessive memory consumption when deserializing YAML because an alias j |
| CVE-2026-151236 | 8.1 | 2026-12-18 | A **numeric truncation error** has been found in the _talloc_realloc_array function in talloc.c of the array allocator i |
| CVE-2026-105075 | 8.5 | 2026-12-18 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Webnus Inc. Modern |
| CVE-2026-155217 | 10.0 | 2026-12-18 | A security vulnerability has been detected in Tenda HG9 and HG10 3.3.0-250113. This affects the function generic_ate of  |
| CVE-2026-95802 | 8.1 | 2026-12-18 | A buffer overflow vulnerability in HPE NonStop SQL/MP Comp Agent T0246 could cause a man-in-the-middle attack. |
| CVE-2026-95803 | 8.1 | 2026-12-18 | A heap-based buffer overflow vulnerability in HPE NonStop SQL Compiler Agent on Windows may cause a man-in-the-middle at |
| CVE-2026-112841 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WebFactory Bulk De |
| CVE-2026-124419 | 8.6 | 2026-12-18 | Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability in Ninja Team FastDup fastd |
| CVE-2026-126688 | 7.5 | 2026-12-18 | Missing Authorization vulnerability in Monofor Yazılım A.Ş. Monofor Identity Client for Windows allows Authentication By |
| CVE-2026-136074 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in ColibriWP Colibri  |
| CVE-2026-137947 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Softaculous PageLa |
| CVE-2026-148736 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in ShortPixel ShortPi |
| CVE-2026-150554 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Easy Appointments  |
| CVE-2026-150885 | 7.3 | 2026-12-18 | Incorrect Privilege Assignment vulnerability in ACF Extended ACF Extended acf-extended allows Privilege Escalation.This  |
| CVE-2026-150936 | 8.8 | 2026-12-18 | Cross-Site Request Forgery (CSRF) vulnerability in WPDeveloper BetterLinks betterlinks allows Cross Site Request Forgery |
| CVE-2026-150997 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in A WP Life Contact  |
| CVE-2026-152304 | 8.8 | 2026-12-18 | Incorrect Privilege Assignment vulnerability in weDevs wePOS – Point Of Sale (POS) for WooCommerce wepos allows Privileg |
| CVE-2026-152306 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Nks Thumbnail caro |
| CVE-2026-152319 | 9.8 | 2026-12-18 | Incorrect Privilege Assignment vulnerability in Ali Qureshi JSON API User json-api-user allows Privilege Escalation.This |
| CVE-2026-152342 | 8.8 | 2026-12-18 | Cross-Site Request Forgery (CSRF) vulnerability in John Luke AIKTP aiktp allows Cross Site Request Forgery.This issue af |
| CVE-2026-152375 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in bobbingwide oik oi |
| CVE-2026-152413 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in AngelEye PayPal fo |
| CVE-2026-152431 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in bobbingwide oik oi |
| CVE-2026-152461 | 10.0 | 2026-12-18 | Unrestricted Upload of File with Dangerous Type vulnerability in HustleWP Ultra Addons for Contact Form 7 Pro ultimate-a |
| CVE-2026-152479 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in MembershipWorks Me |
| CVE-2026-152595 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Kings Plugins B2BK |
| CVE-2026-152596 | 7.5 | 2026-12-18 | Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability in Rocketgenius, Inc Gravit |
| CVE-2026-152597 | 9.3 | 2026-12-18 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Woostify Woostify  |
| CVE-2026-152598 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in United themes Broo |
| CVE-2026-155218 | 9.0 | 2026-12-18 | A vulnerability was detected in Tenda HG9 and HG10 56.1.1.11. This impacts the function formImportOMCIShell of the compo |
| CVE-2026-155219 | 9.1 | 2026-12-18 | A flaw has been found in Linksys LN1400, MBE7000 and MX6200 1.0.14. Affected is the function stopBlinkingNodeLed of the  |
| CVE-2026-155272 | 7.3 | 2026-12-18 | A security flaw has been discovered in fox1t qs-to-mongo up to 4.0.1. Impacted is the function convertToMongoOperators o |
| CVE-2026-94172 | 7.2 | 2026-12-18 | Deserialization of Untrusted Data vulnerability in Zephyr Project Manager Zephyr Project Manager zephyr-project-manager  |
| CVE-2026-104756 | 7.1 | 2026-12-18 | Use of Hard-coded Credentials vulnerability in Monofor Yazılım A.Ş. Monofor Identity Client for Windows allows Authentic |
| CVE-2026-150158 | 8.8 | 2026-12-18 | Cross-Site Request Forgery (CSRF) vulnerability in Blair Williams Shortlinks by Pretty Links pretty-link allows Cross Si |
| CVE-2026-150818 | 8.8 | 2026-12-18 | Cross-Site Request Forgery (CSRF) vulnerability in Acowebs Dynamic Pricing With Discount Rules for WooCommerce aco-woo-d |
| CVE-2026-150845 | 8.8 | 2026-12-18 | Cross-Site Request Forgery (CSRF) vulnerability in Mohamed Magdy Quill Forms quillforms allows Cross Site Request Forger |
| CVE-2026-150847 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Swings Ultimate |
| CVE-2026-150886 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in ACF Extended ACF E |
| CVE-2026-150961 | 8.8 | 2026-12-18 | Cross-Site Request Forgery (CSRF) vulnerability in weDevs WP ERP erp allows Cross Site Request Forgery.This issue affect |
| CVE-2026-150988 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in impleCode eCommerc |
| CVE-2026-155274 | 7.3 | 2026-12-18 | A security vulnerability has been detected in vadimdemedes video-thumb up to 0.0.3. The impacted element is the function |
| CVE-2026-155276 | 7.3 | 2026-12-18 | A flaw has been found in rishirajsinghjhelumi Restaurant-Management-Ordering-System up to 807a43068225b963758c5dcf2b2515 |
| CVE-2026-115335 | 8.8 | 2026-12-18 | In Progress Flowmon 12 versions prior to 12.5.12, 13.0 versions prior to 13.0.17, and 13.1 versions prior to 13.1.6, a v |
| CVE-2026-124677 | 7.2 | 2026-12-18 | In Progress Flowmon versions prior to 12.5.12, a vulnerability exists whereby an authenticated administrator may supply  |
| CVE-2026-142106 | 8.8 | 2026-12-18 | In Progress Flowmon 12 versions prior to 12.5.12, 13.0 versions prior to 13.0.17, and 13.1 versions prior to 13.1.6, a v |
| CVE-2026-144183 | 8.8 | 2026-12-18 | In Progress Flowmon 12 versions prior to 12.5.12, a vulnerability exists whereby an authenticated low-privileged user ma |
| CVE-2026-144184 | 8.8 | 2026-12-18 | In Progress Flowmon 12 versions prior to 12.5.12, 13.0 versions prior to 13.0.17, and 13.1 versions prior to 13.1.6, a v |
| CVE-2026-148688 | 7.2 | 2026-12-18 | In Progress Flowmon 12 versions prior to 12.5.12, 13.0 versions prior to 13.0.17, and 13.1 versions prior to 13.1.6, an  |
| CVE-2026-154903 | 9.9 | 2026-12-18 | A flaw was found in the Red Hat eBPF Manager Operator (bpfman). When the operator is installed through Operator Lifecycl |
| CVE-2026-155277 | 7.3 | 2026-12-18 | A vulnerability has been found in rishirajsinghjhelumi Restaurant-Management-Ordering-System up to 807a43068225b963758c5 |
| CVE-2026-142101 | 7.8 | 2026-12-18 | Incorrect Permission Assignment for Critical Resource vulnerability in Kriptek Kripto ve Bilişim Teknolojileri Sanayi ve |
| CVE-2026-148599 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WPMU DEV Hummingbi |
| CVE-2026-148715 | 8.8 | 2026-12-18 | Incorrect Authorization vulnerability in Apache Camel Karavan.



Incorrect Authorization vulnerability in Apache Camel  |
| CVE-2026-148728 | 9.3 | 2026-12-18 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in John-Michael L'All |
| CVE-2026-148744 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Weglot Translate T |
| CVE-2026-148754 | 7.5 | 2026-12-18 | Insertion of Sensitive Information Into Sent Data vulnerability in Crocoblock JetEngine jet-engine allows Retrieve Embed |
| CVE-2026-148785 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Payment Plugins St |
| CVE-2026-148807 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in PluginUs.Net HUSKY |
| CVE-2026-148814 | 8.8 | 2026-12-18 | Cross-Site Request Forgery (CSRF) vulnerability in Tyche software Abandoned Cart Lite for WooCommerce woocommerce-abando |
| CVE-2026-150823 | 8.5 | 2026-12-18 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Iqonic Design Kivi |
| CVE-2026-150828 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in CusRev Customer Re |
| CVE-2026-150834 | 9.8 | 2026-12-18 | Deserialization of Untrusted Data vulnerability in WPZOOM Social Icons Widget & Block by WPZOOM social-icons-widget-by-w |
| CVE-2026-150849 | 9.8 | 2026-12-18 | Deserialization of Untrusted Data vulnerability in Andy Moyle Church Admin church-admin allows Object Injection.This iss |
| CVE-2026-150907 | 9.3 | 2026-12-18 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in WP Travel Engine W |
| CVE-2026-150940 | 9.3 | 2026-12-18 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Christoph Vielgrad |
| CVE-2026-150953 | 7.5 | 2026-12-18 | Authentication Bypass by Alternate Name vulnerability in e4jvikwp VikBooking Hotel Booking Engine & PMS vikbooking allow |
| CVE-2026-150962 | 8.8 | 2026-12-18 | Cross-Site Request Forgery (CSRF) vulnerability in Zorem Advanced Local Pickup for WooCommerce advanced-local-pickup-for |
| CVE-2026-154579 | 7.1 | 2026-12-18 | A flaw was found in Red Hat Advanced Cluster Management for Kubernetes (RHACM) in the multiclusterhub-operator. During t |
| CVE-2026-155240 | 8.5 | 2026-12-18 | Source review identified potential unauthorized node-label changes through Node Feature Discovery Operator's NodeFeature |
| CVE-2026-155294 | 10.0 | 2026-12-18 | A weakness has been identified in TOTOLINK X6000R 9.4.0cu.1640_B20260528. This issue affects some unknown processing of  |
| CVE-2026-155295 | 10.0 | 2026-12-18 | A security vulnerability has been detected in TOTOLINK X6000R 9.4.0cu.1640_B20260528. Impacted is the function getVpnAcc |
| CVE-2026-138673 | 9.8 | 2026-12-18 | Missing authentication for critical function vulnerability in EticSoft Bilgi Teknolojileri Anonim Şirketi SanalPosPRO Pr |
| CVE-2026-150112 | 7.8 | 2026-12-18 | Rapid7 Insight Agent is vulnerable to an uncontrolled search path element vulnerability (CWE-427). To detect the install |
| CVE-2026-128971 | 9.8 | 2026-12-18 | The archive-file-system microservice of TrustLynx SignBox (DMSS) (Java package ee.digitalmind.dmssarchivefilesystem, art |
| CVE-2026-144039 | 9.8 | 2026-12-18 | Incorrect Privilege Assignment vulnerability in Marco van Wieren WPO365 wpo365-login allows Privilege Escalation.This is |
| CVE-2026-150890 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in CRM Perks Contact  |
| CVE-2026-150930 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WPDeveloper EmbedP |
| CVE-2026-150967 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Wp Directory Kit W |
| CVE-2026-150998 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in AsanaPlugins Produ |
| CVE-2026-150999 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Syed Balkhi Univer |
| CVE-2026-152365 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Ashok Dudhat WP Ev |
| CVE-2026-152387 | 7.1 | 2026-12-18 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Ashok Dudhat WP Ev |
| CVE-2026-155592 | 9.9 | 2026-12-18 | ZITADEL from 4.15.2 before 4.22.1 contains an authorization bypass vulnerability that allows organization administrators |
| CVE-2026-155593 | 7.5 | 2026-12-18 | ZITADEL from 4.0.0 before 4.20.8 contains an unauthenticated information disclosure vulnerability in the /saml/v2/attrib |
| CVE-2026-155594 | 9.9 | 2026-12-18 | ZITADEL 4.2.0 before 4.20.8 does not validate that admins[].roles values supplied to the Management API V1 project-creat |
| CVE-2026-155595 | 7.3 | 2026-12-18 | ZITADEL 4.0.0 before 4.20.8 contains an authorization bypass vulnerability in the User Service v2 password_reset endpoin |
| CVE-2026-155596 | 7.1 | 2026-12-18 | ZITADEL 4.0.0 before 4.20.8 contains an authorization bypass in the Management API UpdateUserGrant endpoint, which check |
| CVE-2026-155597 | 9.6 | 2026-12-18 | ZITADEL from 4.15.2 before 4.20.8 contains a privilege escalation vulnerability that allows organization administrators  |
| CVE-2026-155598 | 7.5 | 2026-12-18 | Dropwizard through 5.0.2 contains an uncontrolled resource consumption vulnerability that allows unauthenticated remote  |
| CVE-2026-155599 | 7.4 | 2026-12-18 | VoidAuth through 1.19.4 contains an authentication bypass vulnerability that allows attackers to skip TOTP multi-factor  |
| CVE-2026-155626 | 8.1 | 2026-12-18 | GoTrue through 1.0.1 contains an account pre-hijacking vulnerability in internalExternalProviderCallback that confirms u |
| CVE-2026-155627 | 7.2 | 2026-12-18 | GoTrue through 1.0.1 contains an authorization bypass vulnerability that allows role-based admins of one audience to man |
| CVE-2026-155648 | 8.8 | 2026-12-18 | large_image through 1.37.0 contains an insecure deserialization vulnerability in the girder-large-image plugin that allo |
| CVE-2026-155649 | 7.5 | 2026-12-18 | pdf-reader through 2.16.0 contains a denial of service vulnerability in XRef#load_xref_stream in lib/pdf/reader/xref.rb  |
| CVE-2026-155650 | 7.5 | 2026-12-18 | pdf-reader through 2.16.0 contains an infinite loop vulnerability in ObjectStream#offsets that allows attackers to hang  |
| CVE-2026-155651 | 7.5 | 2026-12-18 | pdf-reader through 2.16.0 contains an infinite loop vulnerability in PDF::Reader::Filter::Depredict#tiff_depredict that  |
| CVE-2026-155652 | 7.5 | 2026-12-18 | pdf-reader through 2.16.0 contains a memory allocation without limits vulnerability in PDF::Reader::CidWidths#parse_seco |
| CVE-2026-155655 | 7.2 | 2026-12-18 | RaspAP raspap-webgui through 3.6.0 contains an OS command injection vulnerability in saveDHCPConfig that allows authenti |
| CVE-2026-155660 | 8.8 | 2026-12-18 | Robusta before 0.55.0 contains a missing authentication vulnerability that allows network-adjacent attackers to invoke p |
| CVE-2026-155664 | 8.6 | 2026-12-18 | AstronRPA through 1.1.7 contains a missing authentication vulnerability in the astronverse-scheduler service, which bind |
| CVE-2026-155665 | 7.5 | 2026-12-18 | DeepWiki-Open through commit 327da97 contains an improper link resolution vulnerability in the repository indexer that a |
| CVE-2026-155668 | 8.5 | 2026-12-18 | Pangolin 1.25.0-rc.0 before 1.27.2 contains an incorrect authorization vulnerability in createRedirect and updateRedirec |
| CVE-2026-155670 | 7.2 | 2026-12-18 | Sharkey through 2025.4.8 contains an incorrect authorization vulnerability in the admin/reset-password endpoint that all |
| CVE-2026-78297 | 7.2 | 2026-12-18 | Authorization bypass through User-Controlled key vulnerability in Secomea GateManager allows Privilege Abuse.

This issu |
| CVE-2026-110515 | 9.9 | 2026-12-18 | Authorization bypass through User-Controlled key vulnerability in Secomea GateManager allows Accessing Functionality Not |
| CVE-2026-128897 | 10.0 | 2026-12-18 | Server-Side request forgery (SSRF) vulnerability in Secomea GateManager allows Server Side Request Forgery.

This issue  |
| CVE-2026-128898 | 7.5 | 2026-12-18 | Missing authentication for critical function vulnerability in Secomea GateManager allows Authentication Bypass.

This is |
| CVE-2026-128899 | 10.0 | 2026-12-18 | External control of file name or path vulnerability in Secomea GateManager allows File Manipulation.

This issue affects |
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

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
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
| CVE-2026-140097 | Vite / Vite | 2026-12-11 | 2026-12-14 | Unknown |

---

*Total entries in CISA KEV catalog: 1853*