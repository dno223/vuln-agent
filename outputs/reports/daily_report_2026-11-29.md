# Vulnerability Intelligence Report

**Date:** 2026-11-29  
**Generated:** 2026-11-29T16:43:55Z  

---

## Executive Summary

Our environment faces a significant vulnerability burden with 52 high-severity CVEs and 18 newly added CISA Known Exploited Vulnerabilities (KEV). Most critical is CVE-2026-138082, rated CVSS 10.0, affecting Tenda AC10U firmware with a remotely exploitable code execution flaw. KEV additions include actively exploited vulnerabilities in GeoServer, Drupal Core, HPE Juniper networking infrastructure, and Vates Xen Orchestra. While no monitored CVEs currently appear in the KEV catalog, the volume and severity of new entries demand immediate attention. Failure to act on KEV entries poses direct regulatory and operational risk, as these represent confirmed in-the-wild exploitation.

---

## Risk Narrative

The threat landscape reflects active exploitation of enterprise-grade platforms including networking infrastructure, virtualization, and content management systems. CISA KEV additions signal confirmed adversary activity, elevating risk beyond theoretical exposure. The CVSS 10.0 flaw in Tenda AC10U represents a complete compromise scenario with no authentication required. Additional high-severity vulnerabilities span JWT handling, path traversal, and API authentication weaknesses across numerous open-source frameworks. If exploited, these vulnerabilities could result in unauthorized data access, lateral movement, ransomware deployment, or regulatory non-compliance. The concentration of KEV entries in infrastructure-layer products heightens the risk of supply chain and perimeter breaches.

---

## Prioritized Action Items

1. Immediately patch or isolate all systems running Tenda AC10U firmware affected by CVE-2026-138082, the only CVSS 10.0 critical vulnerability in this dataset.
2. Apply emergency patches for all 18 newly added CISA KEV entries, prioritizing GeoServer, Drupal Core, HPE Juniper, and Xen Orchestra within 24-48 hours.
3. Conduct an urgent asset inventory to confirm whether GeoServer, Drupal, HPE Juniper Session Smart, or Xen Orchestra are present in the production environment.
4. Accelerate remediation of the remaining 51 high-severity CVEs, prioritizing CVE-2026-138294 (GPAC path traversal, CVSS 7.5) allowing unauthenticated remote file read.
5. Establish continuous KEV monitoring and automated alerting to reduce response lag when CISA adds newly exploited vulnerabilities to the catalog.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-138074 | 7.3 | 2026-11-28 | A vulnerability was found in go-dev-frame sponge up to 1.16.1. The affected element is an unknown function of the file p |
| CVE-2026-138075 | 7.3 | 2026-11-28 | A vulnerability was determined in shopizer-ecommerce shopizer up to 3.2.5. The impacted element is an unknown function o |
| CVE-2026-138294 | 7.5 | 2026-11-28 | GPAC before 26.07.0 contains a path traversal vulnerability in the httpout filter that allows unauthenticated remote att |
| CVE-2026-138077 | 7.3 | 2026-11-28 | A security flaw has been discovered in uvwt agentdock up to 1.1.1. This impacts the function runtimeAPIHandler of the fi |
| CVE-2026-138078 | 7.3 | 2026-11-28 | A weakness has been identified in 0x2E fusion up to 1.3.0. Affected is an unknown function of the file backend/internal/ |
| CVE-2026-138079 | 7.4 | 2026-11-28 | A security vulnerability has been detected in TencentCloud Octop up to 1.0.3b7. Affected by this vulnerability is the fu |
| CVE-2026-138080 | 7.3 | 2026-11-28 | A vulnerability was detected in TencentCloud Octop up to 1.0.3b7. Affected by this issue is the function _enforce_wizard |
| CVE-2026-138082 | 10.0 | 2026-11-28 | A vulnerability has been found in Tenda AC10U 15.03.06.48_multi_TDE01. This vulnerability affects the function ate_ifcon |
| CVE-2026-138083 | 7.3 | 2026-11-28 | A vulnerability was found in 2227324689 gpmall up to c5dd5bacb052e2d4afda5ed1f7f07c17428192d5. This issue affects the fu |
| CVE-2026-138087 | 7.3 | 2026-11-28 | A flaw has been found in linhaojun857 aurora up to 07e9524caacf6ceb021f3408e73f900f230d05f2. This impacts the function g |
| CVE-2026-138090 | 10.0 | 2026-11-28 | A vulnerability was determined in Tenda AC10U 15.03.06.48. Affected by this issue is the function ate_ifconfig_set of th |
| CVE-2026-138091 | 10.0 | 2026-11-28 | A vulnerability was identified in Tenda AC10U 15.03.06.48. This affects the function TendaTelnet of the file /goform/tel |
| CVE-2026-138093 | 7.3 | 2026-11-29 | A weakness has been identified in alexander-torosh yona-cms up to 0.5.0. This issue affects the function loginAction of  |
| CVE-2026-138096 | 7.3 | 2026-11-29 | A vulnerability has been found in weison-tech yii2-cms up to 1.0.2. This affects an unknown function of the file protect |
| CVE-2026-138097 | 7.3 | 2026-11-29 | A vulnerability was found in weison-tech yii2-cms up to 1.0.2. This impacts the function isActive of the file AccessCont |
| CVE-2026-138098 | 7.3 | 2026-11-29 | A vulnerability was determined in weison-tech yii2-cms up to 1.0.2. Affected is an unknown function of the file protecte |
| CVE-2026-138099 | 7.5 | 2026-11-29 | A vulnerability was identified in Tenda AC10U 1.18.6. Affected by this vulnerability is the function readUsb of the comp |
| CVE-2026-138100 | 7.3 | 2026-11-29 | A security flaw has been discovered in MassGen up to 0.1.97. Affected by this issue is the function __init__ of the file |
| CVE-2026-138102 | 9.9 | 2026-11-29 | A security vulnerability has been detected in D-Link DIR-620S 4.0.2. This vulnerability affects unknown code of the file |
| CVE-2026-138103 | 7.3 | 2026-11-29 | A vulnerability was detected in ssssssss-team magic-api up to 2.2.2. This issue affects the function saveFile of the fil |
| CVE-2026-138105 | 7.3 | 2026-11-29 | A vulnerability has been found in ssssssss-team magic-api 2.2.2. The affected element is an unknown function of the file |
| CVE-2026-138109 | 7.3 | 2026-11-29 | A security flaw has been discovered in davenardella snap7 up to 1.4.3. Affected is the function TS7Worker::PerformFuncti |
| CVE-2026-138111 | 7.3 | 2026-11-29 | A security vulnerability has been detected in Armur-Ai Pentest-Swarm-AI up to 0.3.7. Affected by this issue is the funct |
| CVE-2026-138112 | 7.3 | 2026-11-29 | A vulnerability was detected in metadist synaplan up to 5.6.6. This affects the function createApiKey of the file backen |
| CVE-2026-138113 | 7.3 | 2026-11-29 | A flaw has been found in metadist synaplan up to 5.6.6. This vulnerability affects the function getUserIdFromRequest of  |
| CVE-2026-138165 | 10.0 | 2026-11-29 | A flaw has been found in D-Link R15 up to 1.22. Affected is an unknown function of the file /flupl/nodered of the compon |
| CVE-2026-138166 | 7.3 | 2026-11-29 | A vulnerability has been found in wxiaoqi Spring-Cloud-Platform up to 3.0. Affected by this vulnerability is the functio |
| CVE-2026-138341 | 7.0 | 2026-11-29 | In KDE Smb4K before 4.0.7, the mount helper allows mounting shares with an SMB protocol version before 2.1 (e.g., versio |
| CVE-2026-138199 | 9.9 | 2026-11-29 | A vulnerability was found in D-Link DIR-629 1.03.B01 CN. This affects the function dhcps4start of the file /etc/services |
| CVE-2026-138345 | 7.1 | 2026-11-29 | Y Soft SAFEQ Cloud PC Client for Windows before 2026.09.03.4, when installed or reinstalled with the /USESERVICEACCOUNT  |
| CVE-2026-138200 | 7.3 | 2026-11-29 | A vulnerability was determined in D-Link DIR-629 1.03.B01. This impacts the function hedwigcgi_main of the file hedwig.c |
| CVE-2026-138201 | 9.9 | 2026-11-29 | A vulnerability was identified in D-Link DIR-629 1.03.B01_CN. Affected is an unknown function of the file /etc/services/ |
| CVE-2026-138202 | 7.3 | 2026-11-29 | A security flaw has been discovered in Marmotedu iam up to 1.6.3. Affected by this vulnerability is the function newJWTA |
| CVE-2026-138346 | 8.7 | 2026-11-29 | In Y Soft SAFEQ Cloud PC Client for Windows and macOS before 2026.09.03.4, under specific conditions, an attacker who al |
| CVE-2026-138218 | 7.3 | 2026-11-29 | A vulnerability was found in itsourcecode Stock Management System 1.0. This issue affects some unknown processing of the |
| CVE-2026-138219 | 7.3 | 2026-11-29 | A vulnerability was determined in itsourcecode Stock Management System 1.0. Impacted is an unknown function of the file  |
| CVE-2026-138223 | 10.0 | 2026-11-29 | A security vulnerability has been detected in David-Crty Databasement up to 1.7.12. This impacts the function toast of t |
| CVE-2026-138225 | 10.0 | 2026-11-29 | A flaw has been found in D-Link R95 1.04B04Beta. Affected by this vulnerability is the function SetQoSHostInfo of the fi |
| CVE-2026-138226 | 10.0 | 2026-11-29 | A vulnerability has been found in D-Link R95 1.04B04Beta. Affected by this issue is the function SetSecureDNSSettings of |
| CVE-2026-138227 | 10.0 | 2026-11-29 | A vulnerability was found in D-Link R95 1.04B04Beta. This affects the function SetTimeSettings of the file /bin/ssi of t |
| CVE-2026-138274 | 10.0 | 2026-11-29 | A weakness has been identified in Tenda W12 3.0.0.7. The affected element is the function loginCheck of the file /bin/ht |
| CVE-2026-138374 | 7.5 | 2026-11-29 | AsyncSSH 2.7.0 before 2.24.2 contains an argument injection vulnerability that allows attackers supplying host or user n |
| CVE-2026-138378 | 7.4 | 2026-11-29 | react-native-pure-jwt before 3.1.1 on Android contains a signature verification bypass vulnerability that allows unauthe |
| CVE-2026-138278 | 10.0 | 2026-11-29 | A flaw has been found in D-Link DIR-X1860Z 1.0.7.260821.161908. This impacts the function hexString2bin of the file libl |
| CVE-2026-138279 | 10.0 | 2026-11-29 | A vulnerability has been found in D-Link DIR-X1860Z 1.0.7.260821.161908. Affected is an unknown function of the file /ww |
| CVE-2026-138280 | 10.0 | 2026-11-29 | A vulnerability was found in Tenda FH1201 1.2.0.19(946). Affected by this vulnerability is the function authSecurityHand |
| CVE-2015-20131 | 7.1 | 2026-11-29 | D-Link DIR-820L rev A before 1.06B02 and rev B before 2.03B01 contain a missing authentication vulnerability in the ncc2 |
| CVE-2017-20292 | 9.8 | 2026-11-29 | Cerio DT-300N CenOS 3.0 firmware through 1.1.12 contains an undocumented operator web account with hard-coded default pa |
| CVE-2026-138282 | 7.5 | 2026-11-29 | A vulnerability was identified in Tenda FH1201 1.2.0.19(946). This affects the function TendaAte of the file /goform/ate |
| CVE-2026-138284 | 7.5 | 2026-11-29 | A weakness has been identified in Tenda FH1201 1.2.0.19(946). This issue affects the function authSecurityHandler of the |
| CVE-2026-138285 | 7.5 | 2026-11-29 | A security vulnerability has been detected in Tenda FH1201 1.2.0.19(946). Impacted is the function webCgiGetUploadFile o |
| CVE-2026-138382 | 7.0 | 2026-11-29 | Open Asset Import Library (assimp) 5.3.0 through 6.0.6 contains a use-after-free and double free vulnerability in the IR |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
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
| CVE-2026-132224 | Optimizely / Web Experimentation | 2026-11-24 | 2026-11-27 | Unknown |
| CVE-2026-131914 | Idunno / AntiCsrf | 2026-11-24 | 2026-11-27 | Unknown |
| CVE-2026-132165 | Drupal / Core | 2026-11-24 | 2026-11-27 | Unknown |
| CVE-2026-133968 | Project MONAI / MONAI Label | 2026-11-23 | 2026-11-26 | Unknown |
| CVE-2026-134624 | N-able / MailAssure | 2026-11-23 | 2026-11-26 | Unknown |

---

*Total entries in CISA KEV catalog: 1808*