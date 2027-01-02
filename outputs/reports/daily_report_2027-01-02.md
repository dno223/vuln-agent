# Vulnerability Intelligence Report

**Date:** 2027-01-02  
**Generated:** 2027-01-02T15:05:57Z  

---

## Executive Summary

Our environment faces significant exposure from 72 high-severity vulnerabilities, including a critical CVSS 9.8 authorization bypass in NocoBase and multiple remote code execution risks in calibre and huggingface_hub. Additionally, 16 new CISA Known Exploited Vulnerabilities were added in the past seven days, including actively exploited flaws in VMware vCenter, Trellix HX Console, and HaloPSA. While no monitored CVEs currently intersect the KEV catalog, the volume and severity of new disclosures demand immediate attention. Unpatched prototype pollution, insecure deserialization, and SSRF vulnerabilities collectively create pathways for data exfiltration, privilege escalation, and full system compromise.

---

## Risk Narrative

The current threat landscape reflects an escalating pattern of authentication bypasses, deserialization exploits, and injection vulnerabilities targeting widely deployed platforms. Active exploitation of VMware vCenter and Trellix HX Console, as confirmed by CISA, signals sophisticated threat actors targeting enterprise infrastructure. Business risks include unauthorized access to sensitive data, disruption of development pipelines via PostGIS SQL injection, and resource exhaustion from algorithmic complexity attacks. The concentration of high and critical CVSS scores across diverse technology stacks—from ERP systems to ML tooling—indicates broad attack surface exposure. Without rapid remediation, organizations risk regulatory penalties, operational downtime, and reputational damage from potential breaches.

---

## Prioritized Action Items

1. Immediately patch NocoBase to version 2.2.59 or later to remediate the CVSS 9.8 unauthorized data access vulnerability affecting all authenticated users.
2. Apply vendor patches for VMware vCenter, Trellix HX Console, and HaloPSA due to active exploitation confirmed by CISA KEV additions this week.
3. Update calibre to 9.22.0 and huggingface_hub to 1.29.0 to eliminate remote code execution risks from insecure deserialization and recipe filter bypass.
4. Remediate the prototype pollution vulnerability in Countly Server and the SSRF flaw in Label Studio to prevent unauthenticated lateral movement to internal services.
5. Audit PGYER CodeFever deployments for disabled accounts retaining access and enforce 2FA lockout policies to address the authorization and authentication bypass flaws.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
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
| CVE-2026-163919 | 9.1 | 2027-01-01 | jmal-cloud-server before 2.16.11 contains a path traversal vulnerability in MultipartUpload that allows attackers holdin |
| CVE-2026-163920 | 7.7 | 2027-01-01 | jmal-cloud-server before 2.16.11 contains a server-side request forgery vulnerability in MarkdownServiceImpl.uploadMarkd |
| CVE-2026-163922 | 8.8 | 2027-01-01 | jmal-cloud-server before 2.16.11 contains an authorization bypass vulnerability in UserServiceImpl.updatePass and resetP |
| CVE-2026-163923 | 8.8 | 2027-01-01 | jmal-cloud-server before 2.16.11 contains a mass assignment vulnerability in UserServiceImpl.update that allows authenti |
| CVE-2026-163924 | 8.1 | 2027-01-01 | jmal-cloud-server before 2.16.11 contains an authorization bypass vulnerability in OssController presign endpoints that  |
| CVE-2026-163930 | 8.1 | 2027-01-01 | Coderaiser restafary before 13.1.4 contains a path traversal vulnerability in remove() in server/fs/remove.js that fails |
| CVE-2026-163931 | 7.5 | 2027-01-01 | edward before 16.0.7 contains a path traversal vulnerability in staticFn() in server/index.js that allows remote attacke |
| CVE-2026-163932 | 7.5 | 2027-01-01 | dword before 16.0.7 contains a path traversal vulnerability in staticFn() in server/index.js that allows remote attacker |
| CVE-2026-163933 | 7.5 | 2027-01-01 | Deepword before 11.0.4 contains a path traversal vulnerability in staticFn() in server/index.js that allows remote attac |
| CVE-2026-163934 | 7.5 | 2027-01-01 | qword before 1.1.26 contains a path traversal vulnerability in staticFn() in server/index.js that fails to confine norma |
| CVE-2026-163935 | 8.8 | 2027-01-01 | @cloudcmd/fileop before 9.1.3 contains a path traversal vulnerability in socket.io copy, move, remove, pack and extract  |
| CVE-2026-163937 | 8.1 | 2027-01-01 | Cloud Commander before 19.25.2 contains an improper restriction of excessive authentication attempts vulnerability in se |
| CVE-2026-163938 | 7.3 | 2027-01-01 | Cloud Commander before 19.25.3 contains a stored cross-site scripting vulnerability in route() in server/route.js that s |
| CVE-2027-1983 | 8.8 | 2027-01-01 | Craft CMS let request params set an asset's stored filename when saving it through ElementsController::actionSave()(/act |
| CVE-2027-26730 | 9.8 | 2027-01-01 | Cozy-Nest through 2.4.4 contains a missing authentication vulnerability in the get_image and delete_image handlers that  |
| CVE-2027-26756 | 9.8 | 2027-01-01 | Jellyfin-MonWUI-Plugin (JMSFusion) through 3.7.0 contains a missing authentication vulnerability in JMSFusionApiControll |
| CVE-2026-163792 | 7.3 | 2027-01-01 | A flaw has been found in yorickchan mcp_youtube_dlp up to cd18f0fa996e7259af351473c1dacb2628830d9b. Affected is the func |
| CVE-2026-163951 | 9.1 | 2027-01-01 | HomeTube before 2.16.0 contains a path traversal vulnerability in app/main.py that allows unauthenticated remote attacke |
| CVE-2026-163952 | 7.8 | 2027-01-01 | Sozoro Bridge before 1.163.1 contains a command execution vulnerability that allows attackers to run shell commands via  |
| CVE-2026-163953 | 7.8 | 2027-01-01 | Sozoro Bridge 1.58.0 before 1.163.1 contains a missing authentication vulnerability in ManagedCodexAppServer that allows |
| CVE-2026-163954 | 7.5 | 2027-01-01 | Sozoro Bridge before 1.163.1 contains an uncaught exception vulnerability that allows unauthenticated attackers to crash |
| CVE-2026-163955 | 8.8 | 2027-01-01 | Sozoro Bridge before 1.162.2 contains a missing authentication vulnerability in GET /api/gallery that allows network pee |
| CVE-2026-163957 | 7.8 | 2027-01-01 | rumdl 0.1.12 before 0.5.0 contains a local command execution vulnerability that allows untrusted repositories to run com |
| CVE-2026-163960 | 7.7 | 2027-01-01 | MonitoRSS through 7.5.3 and 8.0.0-rc.1 before 8.0.0-rc.2 contains a server-side request forgery vulnerability in findOrF |
| CVE-2026-163961 | 7.3 | 2027-01-01 | TrailSnap before 0.23.1 contains a missing authentication vulnerability in the /tasks API router that allows unauthentic |
| CVE-2026-163962 | 7.4 | 2027-01-01 | TrailSnap before 0.23.1 contains an improper restriction of excessive authentication attempts vulnerability in the passw |
| CVE-2026-163973 | 9.8 | 2027-01-01 | Data-Analysis-Agent before 1.7.2 contains an unauthenticated remote code execution vulnerability that allows network att |
| CVE-2026-163975 | 9.1 | 2027-01-01 | OpenLearnX before 3.0.1 contains an authentication bypass vulnerability in the wallet_login() handler for POST /api/auth |
| CVE-2027-26759 | 8.1 | 2027-01-01 | AudioBookRequest before 2.0.4 contains a missing authentication vulnerability in the POST /init/hx-init setup endpoint t |
| CVE-2027-26760 | 9.8 | 2027-01-01 | drag-drop-content-types-strapi5 before 1.1.1 contains a missing authentication vulnerability that allows unauthenticated |
| CVE-2026-162599 | 7.1 | 2027-01-01 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Webful Creations R |
| CVE-2026-156503 | 9.8 | 2027-01-01 | The TranslatePress – Translate Multilingual sites with AI Translation plugin for WordPress is vulnerable to Sensitive In |
| CVE-2026-162597 | 7.5 | 2027-01-01 | Allocation of Resources Without Limits or Throttling vulnerability in Plugins360 Labs All-in-One Video Gallery all-in-on |
| CVE-2026-163799 | 9.9 | 2027-01-01 | A security vulnerability has been detected in D-Link DAP-1360 6.08b01/6.15E.UB01. The affected element is the function U |
| CVE-2026-163801 | 7.5 | 2027-01-01 | A flaw has been found in D-Link DAP-1360 6.15E.UB01. This affects an unknown function of the file /cgi-bin/webproc of th |
| CVE-2026-163802 | 10.0 | 2027-01-01 | A vulnerability has been found in D-Link DCS-932L 1.14.04. This impacts the function websKernalParameter of the file /bi |
| CVE-2026-163803 | 7.3 | 2027-01-01 | A vulnerability was identified in averygan ReClip up to 1d161d15a4fe93d9b3371377f0a421dc3e965b10. Affected by this issue |
| CVE-2026-163804 | 7.3 | 2027-01-01 | A security flaw has been discovered in code-projects Concert Hall 1.0. This affects an unknown part of the file ajax_php |
| CVE-2026-163805 | 7.3 | 2027-01-01 | A weakness has been identified in code-projects Concert Hall 1.0. This vulnerability affects unknown code of the file aj |
| CVE-2026-97727 | 8.6 | 2027-01-01 | ONLYOFFICE Document Server before 10.0.0 allows path traversal via insufficient validation of a user-controlled file pat |
| CVE-2025-70291 | 7.5 | 2027-01-02 | An issue was discovered in Denx U-Boot before 2026.04. An integer overflow and resultant heap-based buffer overflow vuln |
| CVE-2026-43923 | 7.0 | 2027-01-02 | The Hare standard library runtime before 0.26.0.1 on Linux does not ensure that file descriptors 0, 1, and 2 were open w |
| CVE-2026-52057 | 7.5 | 2027-01-02 | Cesanta Mongoose before 7.22 has unbounded recursion in mg_der_find_oid() in the builtin TLS stack. The function recursi |
| CVE-2026-52074 | 7.7 | 2027-01-02 | Cesanta Mongoose before 7.22 has an out-of-bounds write in cyw_sdio_poll() in the CYW Wi-Fi SDIO driver. The SDIO transf |
| CVE-2026-52076 | 7.0 | 2027-01-02 | Cesanta Mongoose before 7.22 has an out-of-bounds write in cyw_spi_tx() in the CYW Wi-Fi SPI driver. The alignment paddi |
| CVE-2026-163808 | 7.3 | 2027-01-02 | A flaw has been found in deic-dk user_group_admin up to 528ee7094ae4d70f2c021f72e660c5c9678adf93. The affected element i |
| CVE-2026-163811 | 7.3 | 2027-01-02 | A vulnerability was determined in deic-dk files_sharding up to 11f07802183a28f870d94b0a9d57f55ee8cb8692. This impacts th |
| CVE-2026-163999 | 7.1 | 2027-01-02 | Phase Console before 2.79.0 contains a server-side request forgery vulnerability in the GitHub Enterprise OAuth flow tha |
| CVE-2026-163814 | 9.9 | 2027-01-02 | A weakness has been identified in TRENDnet TEW-752DRU 1.03B01. Affected by this issue is some unknown functionality of t |
| CVE-2026-163815 | 9.9 | 2027-01-02 | A security vulnerability has been detected in TRENDnet TEW-752DRU 1.03B01. This affects an unknown part of the component |
| CVE-2026-163816 | 7.5 | 2027-01-02 | A vulnerability was detected in TRENDnet TEW-752DRU 1.03B01. This vulnerability affects unknown code of the file /htdocs |
| CVE-2026-164012 | 7.5 | 2027-01-02 | In Northstar Web Browser before 1.0.16, a page could set data-nd-file-path on a file input and consequently use input.fi |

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