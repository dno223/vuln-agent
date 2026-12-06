# Vulnerability Intelligence Report

**Date:** 2026-12-06  
**Generated:** 2026-12-06T16:49:12Z  

---

## Executive Summary

Our environment faces significant exposure from 64 high-severity CVEs, including three critical TOTOLINK router vulnerabilities scoring 9.9–10.0 that enable remote code execution. Additionally, six vulnerabilities were added to CISA's Known Exploited Vulnerabilities catalog this week, affecting widely deployed platforms including Microsoft Azure APIM, Ping Identity PingIDM, Acronis Backup, and TYPO3 CMS. While no monitored CVEs currently overlap with the KEV catalog, the volume and severity of new disclosures demands immediate prioritization. Command injection flaws in Dockhand and code injection in MONAI further expand the attack surface. Prompt patching and compensating controls are essential to reduce risk of active exploitation.

---

## Risk Narrative

Threat actors are actively exploiting vulnerabilities in enterprise platforms newly added to the CISA KEV catalog, including backup, identity, and API management systems that are high-value targets for ransomware and data exfiltration campaigns. Critical-severity flaws in network devices like TOTOLINK routers provide potential footholds for lateral movement. Command injection and code injection vulnerabilities in developer and AI tooling expand the attack surface to internal pipelines. The combination of remotely exploitable, high-CVSS flaws and confirmed active exploitation trends significantly elevates organizational risk, with potential business impacts including operational disruption, data breach, and regulatory liability.

---

## Prioritized Action Items

1. Immediately patch or isolate all TOTOLINK CA1200-PoE devices affected by CVE-2026-144994 (CVSS 10.0) and related critical CVEs to prevent remote code execution.
2. Apply vendor patches or mitigations for all six newly added CISA KEV entries — Microsoft Azure APIM, Ping Identity PingIDM, Acronis Backup, and TYPO3 CMS — within 24–72 hours per federal guidance.
3. Upgrade Dockhand to version 1.0.50 or later to remediate command injection and missing authorization vulnerabilities allowing privilege escalation by low-privilege users.
4. Update MONAI to 1.6.2 or later and SiYuan to 3.8.12 or later to address code injection and XSS vulnerabilities that could compromise data integrity and user sessions.
5. Establish continuous monitoring and automated alerting to detect any overlap between internal asset inventory and CISA KEV additions within hours of catalog updates.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-144991 | 9.9 | 2026-12-05 | A vulnerability was determined in TOTOLINK CA1200-PoE 5.9c.3994_B20190326. Affected is the function recvUpgradeNewFw in  |
| CVE-2026-144993 | 9.9 | 2026-12-05 | A vulnerability was identified in TOTOLINK CA1200-PoE 5.9c.3994_B20190326. Affected by this vulnerability is the functio |
| CVE-2026-144994 | 10.0 | 2026-12-05 | A security flaw has been discovered in TOTOLINK CA1200-PoE 5.9c.3994_B20190326. Affected by this issue is some unknown f |
| CVE-2026-145578 | 8.0 | 2026-12-06 | Dockhand from 1.0.18 before 1.0.50 contains a command injection vulnerability that allows non-administrator users to exe |
| CVE-2026-145581 | 8.8 | 2026-12-06 | Dockhand before 1.0.43 contains a missing authorization vulnerability in the server.js WebSocket terminal handler that a |
| CVE-2026-145589 | 7.5 | 2026-12-06 | Crawl4AI before 0.9.6 declares a brotli>=1.1.0 dependency that permits, and its Docker image ships, brotli versions affe |
| CVE-2026-145600 | 8.0 | 2026-12-06 | SiYuan before 3.8.12 contains an OAuth mix-up vulnerability in the MCP OAuth callback route that accepts state-valid aut |
| CVE-2026-145602 | 7.5 | 2026-12-06 | SiYuan from 3.8.10 before 3.8.12 contains a DOM-based cross-site scripting vulnerability in AgentSessionPanel.ts, where  |
| CVE-2026-145606 | 7.9 | 2026-12-06 | Contrast before 1.26.2 ships guest images with systemd-gpt-auto-generator enabled, which at boot mounts or activates pla |
| CVE-2026-145607 | 7.8 | 2026-12-06 | MONAI before 1.6.2 contains a code injection vulnerability in Auto3DSeg BundleAlgo.get_score() that evaluates the ckpt_p |
| CVE-2026-145608 | 7.8 | 2026-12-06 | MONAI from 1.0.0 before 1.6.2 contains a code injection vulnerability in Auto3DSeg BundleGen that allows attackers to ex |
| CVE-2026-145609 | 8.3 | 2026-12-06 | MONAI before 1.6.2 contains an unsafe class loading vulnerability in nnunet_bundle.py that allows attackers to invoke ar |
| CVE-2026-145610 | 7.8 | 2026-12-06 | MONAI before 1.6.2 contains a code injection vulnerability in monai.auto3dseg.utils.algo_from_json(), which copies _stat |
| CVE-2026-145611 | 7.5 | 2026-12-06 | MONAI before 1.6.2 contains a path traversal vulnerability in BundleAlgo.export_to_disk() that fails to verify that a ca |
| CVE-2026-145613 | 7.0 | 2026-12-06 | MONAI from 1.0.0 before 1.6.2 contains an OS command injection vulnerability in Auto3DSeg AutoRunner that allows attacke |
| CVE-2026-145614 | 8.8 | 2026-12-06 | MONAI before 1.6.2 contains an arbitrary code execution vulnerability in monai.apps.mmars.load_from_mmar(), which import |
| CVE-2026-145617 | 7.7 | 2026-12-06 | Snipe-IT before 8.8.0 contains an incorrect authorization vulnerability in BulkUsersController::destroy() that allows co |
| CVE-2026-145620 | 8.7 | 2026-12-06 | Snipe-IT before 8.8.0 contains a stored cross-site scripting vulnerability because uploaded-file notes are HTML-encoded  |
| CVE-2026-145625 | 7.4 | 2026-12-06 | Snipe-IT before 8.8.0 contains a stored CSS injection vulnerability that allows low-privileged users with statuslabels.c |
| CVE-2026-145627 | 8.7 | 2026-12-06 | Snipe-IT from 8.7.0 before 8.8.0 contains a CSS injection vulnerability that allows superusers to bypass the Custom CSS  |
| CVE-2026-145635 | 7.7 | 2026-12-06 | Snipe-IT before 8.8.0 contains an authorization bypass vulnerability that allows authenticated users with assets.edit pe |
| CVE-2026-145637 | 7.7 | 2026-12-06 | Snipe-IT before 8.8.0 contains an authorization bypass vulnerability that allows non-superusers with companies.edit perm |
| CVE-2026-145650 | 10.0 | 2026-12-06 | pnpm from 12.0.0 before 12.10.0 contains a path traversal vulnerability that allows malicious dependencies to write file |
| CVE-2026-145651 | 7.1 | 2026-12-06 | Obot before 0.28.2 contains a cross-site request forgery vulnerability that allows same-site attackers to perform action |
| CVE-2026-145653 | 8.7 | 2026-12-06 | Obot 0.8.0 before 0.28.2 does not verify that the user completing an OAuth sign-in to a remote MCP server is the user wh |
| CVE-2026-145654 | 9.6 | 2026-12-06 | Obot from 0.21.1 before 0.28.2 contains an authorization bypass vulnerability that allows authenticated users to skip MC |
| CVE-2026-145657 | 7.5 | 2026-12-06 | Trigger.dev before 4.7.4 contains an improper token revocation vulnerability in CLI sign-in that allows revoked CLI pers |
| CVE-2026-145659 | 9.8 | 2026-12-06 | ARTEX from 0.6.0 before 0.7.0 contains an IP pinning bypass vulnerability that lets proxy-routed requests skip the targe |
| CVE-2026-145661 | 8.8 | 2026-12-06 | ARTEX before 0.7.0 exposes the capture-proxy MITM CA private key because the workspace file API resolves paths under the |
| CVE-2026-145667 | 7.5 | 2026-12-06 | pyLoad (pyload-ng) before 0.5.0b3.dev102 preserves setuid/setgid mode bits on extracted regular files because UnTar._saf |
| CVE-2026-145668 | 8.1 | 2026-12-06 | pyLoad from 0.5.0b3.dev1 before 0.5.0b3.dev102 contains an improper authorization vulnerability that allows any authenti |
| CVE-2026-145671 | 7.7 | 2026-12-06 | BerriAI LiteLLM before 1.106.9, and later branches before 1.108.6, 1.109.1, and 1.110.0-rc.2, has an incomplete proxy re |
| CVE-2026-145672 | 10.0 | 2026-12-06 | BerriAI LiteLLM before 1.103.10, 1.104.x before 1.104.8, 1.105.x before 1.105.6, and 1.106.x before 1.106.5 contains an  |
| CVE-2026-145673 | 8.1 | 2026-12-06 | BerriAI LiteLLM before 1.88.6, 1.89.x before 1.89.7, 1.90.x before 1.90.7, 1.91.x before 1.91.5, 1.92.x before 1.92.2, 1 |
| CVE-2026-145676 | 8.1 | 2026-12-06 | LiteLLM before 1.83.0 contains an authentication bypass vulnerability that allows authenticated users to log in as other |
| CVE-2026-136104 | 8.8 | 2026-12-06 | Deserialization of Untrusted Data vulnerability in ServMask, Inc All-in-One WP Migration all-in-one-wp-migration allows  |
| CVE-2026-135978 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WPExperts Quick Co |
| CVE-2026-136102 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Extend Themes Kubi |
| CVE-2026-137890 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Extend Themes Vert |
| CVE-2026-137891 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Extend Themes Mist |
| CVE-2026-137892 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Extend Themes Rufo |
| CVE-2026-137983 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Extend Themes Telu |
| CVE-2026-137984 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Extend Themes Silv |
| CVE-2026-138323 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Arraytics WPCafe w |
| CVE-2026-141090 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Iulia Cazan Latest |
| CVE-2026-143993 | 7.7 | 2026-12-06 | Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability in WPFunnels Team Product F |
| CVE-2026-144002 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WPManageNinja Flue |
| CVE-2026-144007 | 8.8 | 2026-12-06 | Cross-Site Request Forgery (CSRF) vulnerability in EventPrime EventPrime eventprime-event-calendar-management allows Cro |
| CVE-2026-144008 | 8.8 | 2026-12-06 | Cross-Site Request Forgery (CSRF) vulnerability in Arraytics WPCafe wp-cafe allows Cross Site Request Forgery.This issue |
| CVE-2026-144009 | 8.8 | 2026-12-06 | Cross-Site Request Forgery (CSRF) vulnerability in ThemeAtelier Chat Help chat-help allows Cross Site Request Forgery.Th |
| CVE-2026-144016 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Pektsekye Simple P |
| CVE-2026-144021 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in weDevs Appsero Hel |
| CVE-2026-144026 | 8.8 | 2026-12-06 | Cross-Site Request Forgery (CSRF) vulnerability in WP Travel Engine WP Travel Engine wp-travel-engine allows Cross Site  |
| CVE-2026-144030 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in POSIMYTH Innovatio |
| CVE-2026-144031 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in POSIMYTH Innovatio |
| CVE-2026-144180 | 7.1 | 2026-12-06 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Fifu Featured Imag |
| CVE-2026-145604 | 7.1 | 2026-12-06 | Builderz Labs Mission Control 2.1.0 before 2.4.0 contains an authorization bypass vulnerability that allows agent API ke |
| CVE-2026-145649 | 7.4 | 2026-12-06 | JeecgBoot before 3.9.6 fails to limit verification attempts for the 6-digit SMS code in the anonymous password-reset flo |
| CVE-2026-145669 | 8.1 | 2026-12-06 | JeecgBoot before 3.9.6 contains a missing authorization vulnerability in OnlineBaseExtAPIController that allows low-priv |
| CVE-2026-145796 | 7.8 | 2026-12-06 | Lcapy through 1.26 contains a code injection vulnerability that allows attackers to execute Python code by supplying cra |
| CVE-2026-145797 | 7.2 | 2026-12-06 | Pi-hole FTL 6.8 with Pi-hole Core before 6.6 contains an SQL injection vulnerability that allows authenticated admins to |
| CVE-2026-145801 | 8.2 | 2026-12-06 | gensio 2.1.2 through 2.8.15 and 3.0.0 before 3.0.5 contains an integer underflow vulnerability in lib/gensio_mux.c that  |
| CVE-2026-107469 | 7.2 | 2026-12-06 | The LwM2M client in subsys/net/lib/lwm2m enforces authorization in handle_request() only against the path in the CoAP re |
| CVE-2026-93466 | 7.8 | 2026-12-06 | The BBRAM system call verifiers z_vrfy_bbram_read() and z_vrfy_bbram_write() in drivers/bbram/bbram_handlers.c validated |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-139934 | Microsoft / Azure API Management (APIM) | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-80325 | Ping Identity / PingIDM | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-80326 | Ping Identity / PingIDM | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-87887 | Acronis / Acronis Backup | 2026-12-03 | 2026-12-17 | Unknown |
| CVE-2026-125160 | TYPO3 / TYPO3 CMS | 2026-11-30 | 2026-12-14 | Unknown |
| CVE-2026-61500 | Rejetto / HTTP File Server (HFS) | 2026-11-30 | 2026-12-03 | Unknown |

---

*Total entries in CISA KEV catalog: 1814*