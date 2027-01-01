# Vulnerability Intelligence Report

**Date:** 2027-01-01  
**Generated:** 2027-01-01T16:22:38Z  

---

## Executive Summary

Our environment faces significant exposure from 106 high-severity CVEs, including two critical-rated vulnerabilities (CVSS 9.8) in Craft CMS and imagemagick-webui that enable unauthenticated remote code execution and authentication bypass. Additionally, 16 new entries were added to the CISA Known Exploited Vulnerabilities catalog in the past seven days, covering HaloPSA, Trellix HX Console, and VMware vCenter — all widely deployed enterprise platforms. While no monitored CVEs currently match the KEV catalog, the volume and severity of new disclosures indicate an elevated threat environment requiring immediate attention.

---

## Risk Narrative

The current threat landscape reflects a surge in remotely exploitable vulnerabilities targeting both enterprise software and network edge devices. The two CVSS 9.8 vulnerabilities allow unauthenticated attackers to fully compromise affected systems without credentials, representing the highest possible business risk — including data breach, ransomware deployment, and operational disruption. The addition of 16 KEV entries in seven days signals active exploitation in the wild across critical enterprise platforms. Tenda and TOTOLINK router vulnerabilities further expand the attack surface at the network perimeter. Collectively, these findings indicate that threat actors are actively targeting both infrastructure and application layers, increasing the likelihood of a successful breach if remediation is delayed.

---

## Prioritized Action Items

1. Immediately patch or isolate systems running Craft CMS and imagemagick-webui to remediate the two CVSS 9.8 unauthenticated attack vectors within 24 hours.
2. Audit your environment for HaloPSA, Trellix HX Console, and VMware vCenter deployments and apply CISA KEV-mandated patches within the required federal deadline.
3. Conduct an emergency scan of all internet-facing assets for the 106 high-severity CVEs, prioritizing network-accessible Tenda and TOTOLINK devices.
4. Implement compensating controls such as network segmentation and WAF rules for affected systems that cannot be immediately patched.
5. Establish continuous KEV catalog monitoring and automated alerting to ensure any future overlap with monitored CVEs triggers a same-day response workflow.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-162937 | 7.5 | 2026-12-31 | A vulnerability was identified in Tenda AC15 15.03.05.19. This affects the function formGetSysToolDDNS of the file /gofo |
| CVE-2026-162938 | 7.5 | 2026-12-31 | A security flaw has been discovered in Tenda AC15 15.03.05.19. This vulnerability affects the function formGetPortStatus |
| CVE-2026-162939 | 7.5 | 2026-12-31 | A weakness has been identified in TOTOLINK EX200 5.2.3c.7200_B20190524. This issue affects the function web_getData of t |
| CVE-2026-162941 | 7.3 | 2026-12-31 | A vulnerability was detected in macrozheng mall up to dcaa93b3150352e5044708d7211b5bed0af4509f. The affected element is  |
| CVE-2026-163604 | 9.8 | 2026-12-31 | In Craft CMS 5.12.8 and 6.0.0-beta.6, RelationArgumentHandler::getIds() passes the criteria of the relatedToEntries, rel |
| CVE-2026-163626 | 7.5 | 2026-12-31 | JimuBI 2.5.0 before 2.5.6 contains a missing authorization vulnerability that allows unauthenticated attackers to read d |
| CVE-2026-163629 | 7.1 | 2026-12-31 | Gameyfin 2.7.0 before 2.8.3 contains an improper authentication vulnerability in SSO account linking that allows authent |
| CVE-2026-163630 | 9.8 | 2026-12-31 | imagemagick-webui before 1.1.10 contains an authentication bypass vulnerability that allows unauthenticated attackers to |
| CVE-2026-163631 | 8.8 | 2026-12-31 | imagemagick-webui before 1.1.10 contains an incomplete blocklist in ImageMagickService._validate_raw_token() that allows |
| CVE-2026-163637 | 7.1 | 2026-12-31 | Warracker before 1.1.0 contains a missing authorization vulnerability in user_can_link_paperless_document() that allows  |
| CVE-2026-163641 | 7.5 | 2026-12-31 | bark-server 2.1.9 before 2.4.2 contains an uncaught exception vulnerability in Push() that allows unauthenticated attack |
| CVE-2026-163642 | 8.8 | 2026-12-31 | AnQiCMS before 3.9.2 contains a missing authorization vulnerability in LoginSubWebsite() that allows authenticated admin |
| CVE-2026-163643 | 8.1 | 2026-12-31 | AnQiCMS before 3.9.2 contains a path traversal vulnerability in UploadDesignZip() that allows authenticated administrato |
| CVE-2026-163644 | 7.5 | 2026-12-31 | AnQiCMS before 3.9.2 contains an authorization bypass vulnerability in ApiGetRetailerInfo() that allows unauthenticated  |
| CVE-2026-163645 | 8.8 | 2026-12-31 | Opik TypeScript SDK 2.2.123 before 2.5.13 contains a template injection vulnerability in renderJinja2Template() that all |
| CVE-2026-163647 | 7.3 | 2026-12-31 | Cloud Commander before 20.0.5 contains a stored cross-site scripting vulnerability in getMediaElement() that renders aud |
| CVE-2026-163648 | 7.3 | 2026-12-31 | Cloud Commander before 20.0.5 contains a stored cross-site scripting vulnerability that allows attackers to inject HTML  |
| CVE-2026-163652 | 7.5 | 2026-12-31 | jiuwenswarm through 0.2.11 contains an improper certificate validation vulnerability in jiuwenbox/docker/Dockerfile that |
| CVE-2026-163655 | 7.8 | 2026-12-31 | jiuwenswarm before 0.2.11 contains an incorrect default permissions vulnerability that allows local users to access the  |
| CVE-2026-163656 | 7.1 | 2026-12-31 | SiYuan through 3.9.1 contains a stored cross-site scripting vulnerability that allows attackers to inject script by embe |
| CVE-2026-163657 | 7.1 | 2026-12-31 | SiYuan through 3.9.1 contains a stored cross-site scripting vulnerability in importSY0() that preserves data-type, data- |
| CVE-2026-163658 | 7.5 | 2026-12-31 | aiortc aioquic before 1.11.0 contains an allocation of resources without limits vulnerability in QuicStreamReceiver.hand |
| CVE-2026-109880 | 8.8 | 2026-12-31 | Cross-Site Request Forgery (CSRF) vulnerability in Elementor Elementor Website Builder elementor allows Cross Site Reque |
| CVE-2026-162945 | 7.3 | 2026-12-31 | A vulnerability was determined in D-Link DIR-868L 2.05WWB02. Affected is an unknown function of the component HNAP1 SOAP |
| CVE-2026-162946 | 7.3 | 2026-12-31 | A vulnerability was identified in radzevich ffmpeg_mcp up to 461f97a1bca52f5c0805e3ca5df7ddb0e3d5dc2a. Affected by this  |
| CVE-2026-162947 | 7.3 | 2026-12-31 | A security flaw has been discovered in SourceCodester Patients Waiting Area Queue Management System 1.0. Affected by thi |
| CVE-2026-163672 | 9.8 | 2026-12-31 | Improper neutralization of special elements used in an SQL command ('SQL injection') vulnerability in eanygo SadernT.

T |
| CVE-2026-162948 | 7.3 | 2026-12-31 | A weakness has been identified in SourceCodester Patients Waiting Area Queue Management System 1.0. This affects the fun |
| CVE-2026-162950 | 9.9 | 2026-12-31 | A weakness has been identified in Tenda AC15 15.03.05.19. Affected by this vulnerability is the function fromSetWireless |
| CVE-2026-162952 | 9.1 | 2026-12-31 | A vulnerability was detected in D-Link DIR-868L 2.03b01/2.05WWB02. This affects the function SetSysEmailSettings of the  |
| CVE-2026-163674 | 8.8 | 2026-12-31 | Authorization bypass through User-Controlled key vulnerability in eanygo SadernT.

This issue affects SadernT: 4.2.27.25 |
| CVE-2026-162953 | 7.3 | 2026-12-31 | A flaw has been found in code-projects Concert Management System 1.0. This vulnerability affects unknown code of the fil |
| CVE-2026-162954 | 7.3 | 2026-12-31 | A vulnerability has been found in code-projects Concert Management System 1.0. This issue affects some unknown processin |
| CVE-2026-162955 | 7.3 | 2026-12-31 | A vulnerability was found in code-projects Concert Management System 1.0. Impacted is an unknown function of the file vi |
| CVE-2026-163680 | 8.8 | 2026-12-31 | Blood before 0.0.27 contains an incorrect authorization vulnerability in @deriver capability ceiling enforcement that ig |
| CVE-2026-163681 | 7.5 | 2026-12-31 | Blood before 0.0.27 contains an inefficient algorithmic complexity vulnerability in bproto-generated protobuf decoders f |
| CVE-2026-163684 | 8.8 | 2026-12-31 | AgentBox before 0.39.0 contains an argument injection vulnerability in the relay's handleGitRpc() function that allows c |
| CVE-2026-163685 | 7.5 | 2026-12-31 | bincode-next through 3.2.1 contains a memory allocation with excessive size value vulnerability in the HashMap and HashS |
| CVE-2026-163686 | 7.7 | 2026-12-31 | sandboxd 0.1.0 before 0.3.1 contains an improper link resolution vulnerability in v1ListFiles(), v1FileContent() and v1E |
| CVE-2026-163694 | 8.8 | 2026-12-31 | Kilo CLI before 7.4.1 contains a hard-coded credentials vulnerability that allows attackers to authenticate to the backg |
| CVE-2026-163695 | 7.5 | 2026-12-31 | LabyMod Server API (labymod4-server-api) before 1.0.14 contains a denial of service vulnerability that allows connected  |
| CVE-2026-162958 | 7.3 | 2026-12-31 | A security flaw has been discovered in SourceCodester Employee Payslip Generator 1.2.0. This affects the function update |
| CVE-2026-162959 | 7.3 | 2026-12-31 | A weakness has been identified in SourceCodester School Management System 1.0. This impacts an unknown function of the f |
| CVE-2026-162960 | 10.0 | 2026-12-31 | A security vulnerability has been detected in Linksys RE6700 1.2.07.001. Affected is the function systemCommand/pingstar |
| CVE-2026-163700 | 8.8 | 2026-12-31 | LabyMod 4 4.0.0 before 4.4.12 on Windows contains a remote code execution vulnerability that allows malicious Minecraft  |
| CVE-2026-163708 | 7.1 | 2026-12-31 | @green-tea/core before 26.11.0-rc.2 accepts WebSocket upgrades from any Origin, which allows cross-site WebSocket hijack |
| CVE-2026-163718 | 7.5 | 2027-01-01 | evaluateControlChannel() in controlChannel/controlChannel.c (lines 102-131) in uFTP before 4.2.0 has a long loop because |
| CVE-2026-163719 | 7.5 | 2027-01-01 | evaluateControlChannel() in controlChannel/controlChannel.c in uFTP before 4.2.0 allows slot exhaustion. It calls checkC |
| CVE-2026-163720 | 7.5 | 2027-01-01 | handleThreadReuse() in library/serverHelpers.c in uFTP before 4.2.0 has a race condition. It joins a prior data-channel  |
| CVE-2026-163721 | 8.1 | 2027-01-01 | parseCommandSite() and setPermissions() in ftpCommandElaborate.c in uFTP through 4.2.0 allow traversal because they conc |
| CVE-2026-163723 | 8.1 | 2027-01-01 | my_realpath(), is_prefix(), and getSafePath() in ftpData.c in uFTP before 4.2.0 fail to confine FTP file operations to t |
| CVE-2026-163725 | 8.8 | 2027-01-01 | FILE_GetDirectoryInodeList() in library/fileManagement.c (invoked via writeListDataInfoToSocket() in ftpData.c) in uFTP  |
| CVE-2026-163730 | 7.1 | 2027-01-01 | In uFTP before 4.2.0, resetWorkerData() in ftpData.c initializes workerData.socketConnection and passiveListeningSocket  |
| CVE-2026-163731 | 7.5 | 2027-01-01 | parseCommandList() in ftpCommandElaborate.c in uFTP before 4.2.0 frees and reallocates the per-client dynamic string lis |
| CVE-2026-163733 | 8.8 | 2027-01-01 | The burn-ndarray crate before 0.22.0-pre.3 for Rust (of the Burn deep learning framework) constructs tensors from serial |
| CVE-2026-163734 | 8.1 | 2027-01-01 | The webbrowser crate before 1.22 for Rust (i.e., on Unix platforms handled by src/unix.rs) substitutes the caller-suppli |
| CVE-2026-163735 | 7.1 | 2027-01-01 | Krayin CRM before 2.2.9 contains an authorization bypass vulnerability in QuoteRepository::update() and LeadRepository:: |
| CVE-2026-163738 | 7.8 | 2027-01-01 | SModelS through 3.3.0 contains an eval injection vulnerability in getParticlesFromSLHA() that passes key and value token |
| CVE-2026-163740 | 9.8 | 2027-01-01 | Dolibarr ERP CRM 8.0.0 through 24.0.4 contains an authentication bypass vulnerability in check_user_password_ldap() that |
| CVE-2026-163741 | 9.1 | 2027-01-01 | OpenGRC before 1.1.0 contains a missing authentication vulnerability in the vendor portal survey access page that allows |
| CVE-2026-163742 | 7.1 | 2027-01-01 | MaxKB 2.0.0 through 2.10.11-lts and 3.0.0 before 3.1.0 contains an authorization bypass vulnerability that allows authen |
| CVE-2026-163743 | 7.5 | 2027-01-01 | RDoc 4.0.0 before 8.2.0 contains a path traversal vulnerability in RDoc::RI::Servlet#asset that allows unauthenticated r |
| CVE-2026-163744 | 7.5 | 2027-01-01 | Needle before 2.9.2 and 3.5.2 contains an uncaught exception in send_request() and StreamDecoder that allows malicious s |
| CVE-2026-163768 | 9.1 | 2027-01-01 | WGDashboard 4.3.0 before 4.3.5 contains an improper restriction of excessive authentication attempts vulnerability that  |
| CVE-2026-163770 | 7.5 | 2027-01-01 | fastavro before 1.16.0 contains an allocation of resources without limits vulnerability in read_array() that trusts the  |
| CVE-2026-111857 | 7.1 | 2027-01-01 | A stack-based buffer overflow in message_guid_decode in Cyrus IMAP 3.0.0 through 3.12.4 allows an authenticated remote u |
| CVE-2026-138584 | 8.6 | 2027-01-01 | Pexip Infinity before 42.2 is affected by improper input validation that allows a remote attacker to cause a denial of s |
| CVE-2026-156884 | 9.8 | 2027-01-01 | Pexip Infinity before 41.3, plus 42.0 and 42.1, is affected by improper input validation that allows a remote attacker t |
| CVE-2026-158615 | 7.4 | 2027-01-01 | In HAProxy 3.2.5 before 3.2.30, 3.3 before 3.3.21, 3.4 before 3.4.11, and 3.5 before 3.5.2, when data is fast-forwarded  |
| CVE-2027-1979 | 8.1 | 2027-01-01 | Postiz identifies a signed-in user by a session cookie. On installations served over HTTPS the cookie was marked to be s |
| CVE-2027-1980 | 8.1 | 2027-01-01 | Postiz uploads large media files to Cloudflare R2 in parts. The browser asks the backend to start an upload, to sign eac |
| CVE-2026-143988 | 7.1 | 2027-01-01 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in DAEXT Autolinks Ma |
| CVE-2026-144109 | 7.1 | 2027-01-01 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in tacticais Payment  |
| CVE-2026-159093 | 7.1 | 2027-01-01 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in YayCommerce YayExt |
| CVE-2026-159832 | 7.1 | 2027-01-01 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Smart Widgets B |
| CVE-2026-159883 | 7.5 | 2027-01-01 | Allocation of Resources Without Limits or Throttling vulnerability in Magepeople inc. Booking and Rental Manager booking |
| CVE-2026-159885 | 7.1 | 2027-01-01 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Magepeople inc. Wp |
| CVE-2026-159922 | 7.5 | 2027-01-01 | Allocation of Resources Without Limits or Throttling vulnerability in POSIMYTH Innovations Nexter Blocks the-plus-addons |
| CVE-2026-159974 | 7.7 | 2027-01-01 | Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability in WPFunnels Team WPFunnels |
| CVE-2026-159977 | 7.1 | 2027-01-01 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Techsupport ECPay  |
| CVE-2026-159979 | 7.1 | 2027-01-01 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in miniOrange WordPre |
| CVE-2026-159985 | 8.0 | 2027-01-01 | Improper Control of Generation of Code ('Code Injection') vulnerability in POSIMYTH Innovations WDesignkit wdesignkit al |
| CVE-2026-159995 | 8.8 | 2027-01-01 | Cross-Site Request Forgery (CSRF) vulnerability in Sublium Subscriptions for WooCommerce by Sublium sublium-subscription |
| CVE-2026-159999 | 8.8 | 2027-01-01 | Cross-Site Request Forgery (CSRF) vulnerability in Iqonic Design KiviCare kivicare-clinic-management-system allows Cross |
| CVE-2027-26722 | 8.5 | 2027-01-01 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in WebberZone Top 10  |
| CVE-2026-160013 | 9.9 | 2027-01-01 | Improper Control of Generation of Code ('Code Injection') vulnerability in Wasiliy Strecker Contest Gallery contest-gall |
| CVE-2026-163880 | 7.5 | 2027-01-01 | Countly Server before 24.05.53 and 25.03.0 before 25.03.53-LTS contains a prototype pollution vulnerability that allows  |
| CVE-2026-163885 | 7.7 | 2027-01-01 | Label Studio before 1.23.1 contains a server-side request forgery vulnerability that allows users with projects_change p |
| CVE-2026-163887 | 8.8 | 2027-01-01 | huggingface_hub 1.9.0 before 1.29.0 contains an insecure deserialization vulnerability in _load_sharded_checkpoint() tha |
| CVE-2026-163888 | 8.8 | 2027-01-01 | calibre before 9.22.0 contains an incomplete recipe filter in is_recipe_fmt() that allows authenticated Content server u |
| CVE-2026-163890 | 8.1 | 2027-01-01 | PGYER CodeFever before commit a698d5a contains an incorrect authorization vulnerability that allows disabled users to re |
| CVE-2026-163891 | 7.4 | 2027-01-01 | PGYER CodeFever before commit a698d5a contains a two-factor authentication bypass vulnerability that allows attackers wi |
| CVE-2026-163892 | 7.5 | 2027-01-01 | Aureus ERP before 1.8.1 contains an authorization bypass vulnerability in the AcceptInvitation Livewire component, which |
| CVE-2026-163899 | 7.5 | 2027-01-01 | bloodpdf before 1.7.0 contains an inefficient algorithmic complexity vulnerability that allows attackers to exhaust CPU  |
| CVE-2026-163904 | 8.0 | 2027-01-01 | PostGIS before 3.3.11, 3.4.7, 3.5.8, 3.6.5, and 3.7.1 contains a stored sql injection vulnerability in the postgis_topol |
| CVE-2026-163905 | 9.8 | 2027-01-01 | NocoBase before 2.2.59 contains an incorrect authorization vulnerability in the @nocobase/database Repository that allow |
| CVE-2026-163906 | 7.5 | 2027-01-01 | NocoBase before 2.2.57 contains a path traversal vulnerability in the @nocobase/server gateway that allows unauthenticat |
| CVE-2026-163907 | 7.5 | 2027-01-01 | HyScribe before 0.2.13 contains an inefficient algorithmic complexity vulnerability in parse_slug_list() that allows una |
| CVE-2027-26731 | 7.5 | 2027-01-01 | Phpscript-sgh through 1.5.0 contains an unauthenticated sql injection vulnerability in src/admin/transactions-ajax.php,  |
| CVE-2027-26732 | 8.1 | 2027-01-01 | DVC through 3.68.0 contains an improper link resolution vulnerability in the Output.is_in_repo check that allows attacke |
| CVE-2027-26734 | 7.8 | 2027-01-01 | BEIR through 2.2.0 contains an insecure deserialization vulnerability in pickle_load() that passes caller-supplied files |
| CVE-2027-26735 | 7.8 | 2027-01-01 | Sniffles 2.0.1 through 2.8.1 contains an insecure deserialization vulnerability in SNFileBase.unserialize_block() that p |
| CVE-2027-26736 | 7.8 | 2027-01-01 | DeepKE through 2.2.7 contains an insecure deserialization vulnerability in load_pkl() within ioUtils.py that calls pickl |
| CVE-2027-26737 | 7.8 | 2027-01-01 | GluonCV through 0.10.5.post0 contains an insecure deserialization vulnerability in load_pickle() that passes caller-supp |
| CVE-2027-26738 | 7.8 | 2027-01-01 | Spektral through 1.3.1 contains an insecure deserialization vulnerability in load_binary() that passes dataset files to  |
| CVE-2027-26739 | 8.8 | 2027-01-01 | DeskDuet 9.0.0 before 9.1.0 contains an authentication bypass vulnerability in vncd that allows agents with limited toke |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-160777 | Halo Service Solutions / HaloPSA | 2026-12-31 | 2027-01-03 | Unknown |
| CVE-2026-107105 | Trellix / Trellix HX Console | 2026-12-30 | 2027-01-02 | Unknown |
| CVE-2026-149566 | Broadcom / VMware vCenter | 2026-12-30 | 2027-01-02 | Unknown |
| CVE-2026-13403 | Trellix / Trellix HX Console | 2026-12-30 | 2027-01-02 | Unknown |
| CVE-2026-107101 | Trellix / Trellix HX Console | 2026-12-30 | 2027-01-02 | Unknown |
| CVE-2026-94182 | PaperCut / PaperCut NG/MF | 2026-12-30 | 2027-01-02 | Unknown |
| CVE-2026-160616 | PaperCut / PaperCut NG/MF | 2026-12-30 | 2027-01-13 | Unknown |
| CVE-2026-160618 | PaperCut / NG/MF | 2026-12-30 | 2027-01-13 | Unknown |
| CVE-2026-160619 | PaperCut / MF | 2026-12-30 | 2027-01-02 | Unknown |
| CVE-2026-161211 | Validator / Nu.Validator | 2026-12-29 | 2027-01-01 | Unknown |
| CVE-2026-52728 | pluginsGLPI / GenericObject | 2026-12-29 | 2027-01-01 | Unknown |
| CVE-2020-15175 | GLPI Project / Teclib / GLPI | 2026-12-29 | 2027-01-01 | Unknown |
| CVE-2026-149358 | CAREL / boss Supervisors | 2026-12-29 | 2027-01-01 | Unknown |
| CVE-2026-152654 | SonicWall / SMA1000 Appliances | 2026-12-28 | 2026-12-31 | Unknown |
| CVE-2026-139968 | Six Apart / Movable Type | 2026-12-28 | 2026-12-31 | Unknown |
| CVE-2026-155261 | Rocket Software / Rocket Terminal Emulator | 2026-12-28 | 2026-12-31 | Unknown |

---

*Total entries in CISA KEV catalog: 1883*