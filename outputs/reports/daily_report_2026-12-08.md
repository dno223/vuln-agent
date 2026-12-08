# Vulnerability Intelligence Report

**Date:** 2026-12-08  
**Generated:** 2026-12-08T20:01:18Z  

---

## Executive Summary

Our environment faces significant cybersecurity exposure across two critical fronts. First, 1,123 high-severity CVEs have been identified, including several with near-perfect CVSS scores targeting authentication systems, storage infrastructure, and developer platforms. Second, five new vulnerabilities were added to CISA's Known Exploited Vulnerabilities catalog this week, affecting widely deployed enterprise products including Microsoft Exchange, Azure API Management, Ping Identity, and Acronis Backup. While no monitored CVEs currently intersect with the KEV catalog, the volume of high-severity findings and active exploitation of enterprise platforms demands immediate prioritized remediation action.

---

## Risk Narrative

The current threat landscape reflects a convergence of mass vulnerability exposure and confirmed active exploitation. Threat actors are actively leveraging flaws in enterprise staples like Microsoft Exchange and identity management platforms, lowering the barrier for initial access and lateral movement. High-severity vulnerabilities in AI compute frameworks, CMS platforms, and developer tooling expand the attack surface across both infrastructure and software supply chains. The presence of CVSS 9.8 and 9.6 scores indicates potential for unauthenticated remote compromise and privilege escalation. Without swift remediation, the organization risks data exfiltration, ransomware deployment, and regulatory non-compliance, particularly given the breadth of affected systems spanning cloud, on-premises, and third-party services.

---

## Prioritized Action Items

1. Immediately patch Microsoft Exchange Server and Azure API Management systems affected by newly added CISA KEV entries, as active exploitation is confirmed in the wild.
2. Upgrade Ping Identity PingIDM and Acronis Backup to vendor-recommended versions within 24-48 hours to address actively exploited KEV vulnerabilities.
3. Prioritize patching CVE-2026-64854 (CVSS 9.8) and CVE-2026-82401 (CVSS 9.6) in Versity Gateway and Gogs, as these critical flaws enable authentication bypass and remote code execution.
4. Conduct an emergency audit of all LDAP IAM configurations, S3 object storage deployments, and self-hosted Git services to identify and isolate vulnerable instances.
5. Establish a 30-day remediation sprint to address the remaining 1,100+ high-severity CVEs, prioritized by asset exposure, exploitability, and business criticality.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-64853 | 7.7 | 2026-12-07 | Versity Gateway is an S3 object storage server for filesystems. Prior to 1.7.0, the CopyObject and UploadPartCopy operat |
| CVE-2026-64854 | 9.8 | 2026-12-07 | Versity Gateway is an S3 object storage server for filesystems. Prior to 1.7.0, when LDAP IAM is configured through --ia |
| CVE-2026-95465 | 7.8 | 2026-12-07 | In send_cmd_thread_fn of drivers/edgetpu/edgetpu-ikv.c, there is a possible Logic error due to a logic error in the code |
| CVE-2026-104819 | 7.5 | 2026-12-07 | Excelize is a Go language library for reading and writing Microsoft Excel spreadsheets. From 2.6.0 until 2.11.1, the lar |
| CVE-2026-104883 | 8.8 | 2026-12-07 | Contao is an Open Source CMS. From 5.0.0 until 5.3.50 and 5.7.12, a non-admin back end user who can manage users or user |
| CVE-2026-115582 | 7.5 | 2026-12-07 | imgproxy is a server for resizing, processing, and converting images. From 3.15.0 to 3.31.4 and prior to 4.0.12 on the 4 |
| CVE-2026-126195 | 8.0 | 2026-12-07 | Ray is an AI compute engine. Prior to 2.57.0, the NumpyDatasource used by the public ray.data.read_numpy() API in python |
| CVE-2026-62375 | 7.5 | 2026-12-07 | OpenDJ is an LDAPv3 compliant directory service. Prior to 5.1.2, VLVRequestControl.decode accepts unchecked VLV by-offse |
| CVE-2026-62970 | 8.6 | 2026-12-07 | Nextcloud MCP Server is a production-ready MCP server that connects AI assistants to a Nextcloud instance. Prior to 0.12 |
| CVE-2026-82401 | 9.6 | 2026-12-07 | Gogs is an open source self-hosted Git service. Prior to 0.14.4-rc.1, an authenticated user with repository write access |
| CVE-2026-100282 | 7.3 | 2026-12-07 | A time-of-check time-of-use race condition in the installers (WDDriveUtilitiesSetup.exe and WDSecuritySetup.exe) of West |
| CVE-2026-146692 | 7.3 | 2026-12-08 | A vulnerability was determined in eosphoros-ai DB-GPT up to 0.8.2. This impacts the function list_tasks of the file pack |
| CVE-2026-144465 | 8.3 | 2026-12-08 | Payload 3.0.0 before 3.89.0 and 4.0.0-canary.0 before 4.0.0-canary.29 contains a missing authorization vulnerability in  |
| CVE-2026-146728 | 9.9 | 2026-12-08 | A security flaw has been discovered in D-Link DCS-931L 1.12.02/1.12.03. This impacts the function setSystemNetwork of th |
| CVE-2026-146836 | 7.8 | 2026-12-08 | GitKraken Desktop before 12.7.1 contains a code execution vulnerability that allows attackers to run commands by setting |
| CVE-2026-109792 | 7.5 | 2026-12-08 | SAP NetWeaver Application Server for ABAP does not sufficiently validate certain input processed by an underlying crypto |
| CVE-2026-120161 | 9.0 | 2026-12-08 | A memory corruption vulnerability in the Extended Passport Protocol (EPP) processing library also exists in SAP Web Disp |
| CVE-2026-120162 | 7.5 | 2026-12-08 | SAP Gateway does not properly initialize memory before including it in certain responses. An unauthenticated attacker co |
| CVE-2026-120166 | 9.6 | 2026-12-08 | The SAP Cloud SDK for JavaScript OpenAPI Generator contains a code injection vulnerability when processing specially cra |
| CVE-2026-120171 | 10.0 | 2026-12-08 | A configuration issue in affected SAP Commerce Cloud deployments resulted in unintended external access to a component w |
| CVE-2026-120172 | 9.1 | 2026-12-08 | SAP HANA allows an unauthenticated attacker with access to the SQL port(s) to leverage logical errors in memory manageme |
| CVE-2026-120174 | 7.5 | 2026-12-08 | The SAP Extended Passport library did not properly validate certain incoming requests. An unauthenticated attacker could |
| CVE-2026-120179 | 7.5 | 2026-12-08 | SAP NetWeaver (Message Server) does not perform authentication checks for certain functionality. An unauthenticated atta |
| CVE-2026-135833 | 7.4 | 2026-12-08 | SAP NetWeaver Application Server ABAP (CCMS Monitoring) does not perform sufficient authorization checks in certain moni |
| CVE-2026-146462 | 9.8 | 2026-12-08 | The Electronic Bulletin Board System developed by Excellent Infotek has a SQL Injection vulnerability. Unauthenticated r |
| CVE-2026-146729 | 9.9 | 2026-12-08 | A weakness has been identified in D-Link DCS931L and DCS932L 1.12.03/1.12.02. Affected is the function setSystemWireless |
| CVE-2026-146730 | 9.9 | 2026-12-08 | A security vulnerability has been detected in D-Link DCS-931L 1.12.03. Affected by this vulnerability is the function WE |
| CVE-2026-146731 | 10.0 | 2026-12-08 | A vulnerability was detected in D-Link DCS-931L 1.12.03. Affected by this issue is the function setSystemWizard of the f |
| CVE-2026-146732 | 9.9 | 2026-12-08 | A flaw has been found in D-Link DCS-931L up to 1.13.0. This affects the function setSystemCIFS of the file alphapd of th |
| CVE-2026-146839 | 7.3 | 2026-12-08 | coturn before 4.19.0 contains a use-after-free in the admin telnet CLI. run_cli_input() in src/apps/relay/turn_admin_ser |
| CVE-2026-66769 | 7.5 | 2026-12-08 | SAP CommonCryptoLib does not properly validate specially crafted input during the handling of certain cryptographic hand |
| CVE-2026-89109 | 8.1 | 2026-12-08 | SAP NetWeaver Application Server ABAP and ABAP Platform do not perform sufficient authorization checks within certain in |
| CVE-2026-89123 | 7.5 | 2026-12-08 | SAP NetWeaver Application Server for ABAP does not sufficiently validate certain input processed by an underlying crypto |
| CVE-2026-89132 | 7.5 | 2026-12-08 | SAP SNC does not sufficiently validate incoming requests. An unauthenticated attacker could send a specially crafted req |
| CVE-2026-146733 | 9.1 | 2026-12-08 | A vulnerability has been found in D-Link DCS-931L up to 1.13.0. This vulnerability affects the function setSystemUserMod |
| CVE-2026-129558 | 10.0 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management  |
| CVE-2026-129559 | 10.0 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management  |
| CVE-2026-129560 | 10.0 | 2026-12-08 | External Control of File Name or Path Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop M |
| CVE-2026-129561 | 10.0 | 2026-12-08 | SQL Injection Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager: f |
| CVE-2026-129562 | 9.8 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management  |
| CVE-2026-129563 | 9.8 | 2026-12-08 | Path Traversal Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager:  |
| CVE-2026-129564 | 9.8 | 2026-12-08 | Missing Authentication Vulnerability in JP1/IT Desktop Management 2.


This issue affects JP1/IT Desktop Management 2 -  |
| CVE-2026-129566 | 9.8 | 2026-12-08 | SQL Injection Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager: f |
| CVE-2026-129567 | 9.6 | 2026-12-08 | SQL Injection Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager: f |
| CVE-2026-129568 | 9.4 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management  |
| CVE-2026-129569 | 9.4 | 2026-12-08 | Out-of-bounds Write Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Mana |
| CVE-2026-129570 | 9.1 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management  |
| CVE-2026-129571 | 9.1 | 2026-12-08 | Path Traversal Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager:  |
| CVE-2026-129593 | 8.1 | 2026-12-08 | Race Condition Vulnerability in JP1/IT Desktop Management 2.


This issue affects JP1/IT Desktop Management 2 - Manager: |
| CVE-2026-129595 | 8.1 | 2026-12-08 | Out-of-bounds Write Vulnerability in JP1/IT Desktop Management 2.


This issue affects JP1/IT Desktop Management 2 - Man |
| CVE-2026-106636 | 8.1 | 2026-12-08 | Heap-based Buffer Overflow Vulnerability in HiRDB.

This issue affects HiRDB Server Version 10: from 10-00 before 10-12- |
| CVE-2026-106637 | 8.1 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in HiRDB.

This issue affects HiRDB Server Version 10: from 10-00 before 10-12 |
| CVE-2026-106638 | 8.1 | 2026-12-08 | Heap-based Buffer Overflow Vulnerability in HiRDB.

This issue affects HiRDB Server Version 10: from 10-00 before 10-12- |
| CVE-2026-107473 | 9.9 | 2026-12-08 | Server-Side Request Forgery Vulnerability in JP1/Integrated Management 3 - Manager and JP1/Integrated Management 2 - Man |
| CVE-2026-107475 | 9.6 | 2026-12-08 | URL Redirection to Untrusted Site Vulnerability in JP1/Integrated Management 3 - Manager and JP1/Integrated Management 2 |
| CVE-2026-109865 | 9.3 | 2026-12-08 | Cross-Site Request Forgery Vulnerability in JP1/Integrated Management 3 - Manager and JP1/Integrated Management 2 - Mana |
| CVE-2026-115310 | 7.8 | 2026-12-08 | Heap-based Buffer Overflow Vulnerability in JP1/Base.

This issue affects JP1/Base: from 11-00 before 12-50-71. |
| CVE-2026-115311 | 7.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in JP1 Products.

This issue affects JP1/Integrated Management 3 - Manager: from 13-00 |
| CVE-2026-115312 | 7.8 | 2026-12-08 | Improper Restriction of Communication Channel to Intended Endpoints Vulnerability in JP1 Products.

This issue affects J |
| CVE-2026-115313 | 7.3 | 2026-12-08 | Incorrect Permission Assignment for Critical Resource Vulnerability in JP1 Products.

This issue affects JP1/Integrated  |
| CVE-2026-115659 | 9.4 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1/Automatic Job Management System 3.

This issue affects JP1/Automatic Jo |
| CVE-2026-129565 | 9.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Mana |
| CVE-2026-129572 | 9.8 | 2026-12-08 | SQL Injection Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager: f |
| CVE-2026-129573 | 9.1 | 2026-12-08 | SQL Injection Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager: f |
| CVE-2026-129574 | 8.8 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management  |
| CVE-2026-129575 | 8.8 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management  |
| CVE-2026-129576 | 8.8 | 2026-12-08 | Integer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager |
| CVE-2026-129577 | 8.8 | 2026-12-08 | Path Traversal Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager:  |
| CVE-2026-129578 | 8.8 | 2026-12-08 | Path Traversal Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager:  |
| CVE-2026-129579 | 8.8 | 2026-12-08 | Missing Authentication Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - M |
| CVE-2026-129580 | 8.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Mana |
| CVE-2026-129581 | 8.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Mana |
| CVE-2026-129582 | 8.6 | 2026-12-08 | SQL Injection Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager: f |
| CVE-2026-129583 | 8.2 | 2026-12-08 | Path Traversal Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager:  |
| CVE-2026-129584 | 8.2 | 2026-12-08 | SQL Injection Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager: f |
| CVE-2026-129585 | 8.1 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management  |
| CVE-2026-129586 | 8.1 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management  |
| CVE-2026-129587 | 8.1 | 2026-12-08 | Heap-based Buffer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 |
| CVE-2026-129588 | 8.1 | 2026-12-08 | Path Traversal Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager:  |
| CVE-2026-129589 | 8.1 | 2026-12-08 | Path Traversal Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager:  |
| CVE-2026-129590 | 8.1 | 2026-12-08 | Path Traversal Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager:  |
| CVE-2026-129591 | 8.1 | 2026-12-08 | Path Traversal Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager:  |
| CVE-2026-129592 | 8.1 | 2026-12-08 | Missing Authentication Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - M |
| CVE-2026-129594 | 8.1 | 2026-12-08 | External Control of File Name or Path Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop M |
| CVE-2026-129596 | 8.1 | 2026-12-08 | SQL Injection Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager: f |
| CVE-2026-129597 | 7.8 | 2026-12-08 | Missing Authentication Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - M |
| CVE-2026-129598 | 7.7 | 2026-12-08 | Buffer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager: |
| CVE-2026-129599 | 7.7 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management  |
| CVE-2026-129600 | 7.7 | 2026-12-08 | Out-of-bounds Write Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Mana |
| CVE-2026-129601 | 7.5 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management  |
| CVE-2026-129602 | 7.5 | 2026-12-08 | Path Traversal Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager:  |
| CVE-2026-129603 | 7.5 | 2026-12-08 | Missing Authentication Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - M |
| CVE-2026-129604 | 7.5 | 2026-12-08 | External Control of File Name or Path Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop M |
| CVE-2026-129605 | 7.2 | 2026-12-08 | Buffer Overflow Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - Manager: |
| CVE-2026-8322 | 7.5 | 2026-12-08 | The wpDataTables – WordPress Data Table, Dynamic Tables & Table Charts (Premium) plugin for WordPress is vulnerable to S |
| CVE-2026-106639 | 8.1 | 2026-12-08 | Heap-based Buffer Overflow Vulnerability in HiRDB.

This issue affects HiRDB Developer's Suite Version 10: from 10-00 be |
| CVE-2026-106640 | 8.1 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in HiRDB.

This issue affects HiRDB Developer's Suite Version 10: from 10-00 b |
| CVE-2026-106641 | 7.3 | 2026-12-08 | Heap-based Buffer Overflow Vulnerability in HiRDB.

This issue affects HiRDB Server Version 10: from 10-00 before 10-12- |
| CVE-2026-106642 | 7.3 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in HiRDB.

This issue affects HiRDB Server Version 10: from 10-00 before 10-12 |
| CVE-2026-106643 | 8.8 | 2026-12-08 | OS Command Injection Vulnerability in HiRDB.

This issue affects HiRDB Server Version 10: from 10-00 before 10-12-01; Hi |
| CVE-2026-106644 | 8.8 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in HiRDB.

This issue affects HiRDB Server Version 10: from 10-00 before 10-12 |
| CVE-2026-107106 | 7.3 | 2026-12-08 | Incorrect Permission Assignment for Critical Resource Vulnerability in JP1/Integrated Management 3 - Manager, JP1/Integr |
| CVE-2026-107438 | 9.8 | 2026-12-08 | OS Command Injection Vulnerability in JP1/Integrated Management 3 - Manager, JP1/Integrated Management 2 - Manager and J |
| CVE-2026-107439 | 9.8 | 2026-12-08 | Path Traversal Vulnerability in JP1/Integrated Management 3 - Manager, JP1/Integrated Management 2 - Manager and JP1/Int |
| CVE-2026-107440 | 9.1 | 2026-12-08 | Path Traversal Vulnerability in JP1/Integrated Management 3 - Manager, JP1/Integrated Management 2 - Manager and JP1/Int |
| CVE-2026-107476 | 8.1 | 2026-12-08 | SQL Injection Vulnerability in JP1/Integrated Management 3 - Manager.


This issue affects JP1/Integrated Management 3 - |
| CVE-2026-107480 | 8.8 | 2026-12-08 | OS Command Injection Vulnerability in JP1/Integrated Management 3 - Manager and JP1/Integrated Management 2 - Manager.

 |
| CVE-2026-107481 | 8.8 | 2026-12-08 | Missing Authorization Vulnerability in JP1/Integrated Management 3 - Manager and JP1/Integrated Management 2 - Manager.
 |
| CVE-2026-107482 | 7.5 | 2026-12-08 | Authentication Bypass by Spoofing Vulnerability in JP1/Integrated Management 3 - Manager and JP1/Integrated Management 2 |
| CVE-2026-107483 | 8.8 | 2026-12-08 | Incorrect Authorization Vulnerability in JP1/Integrated Management 3 - Manager and JP1/Integrated Management 2 - Manager |
| CVE-2026-110386 | 9.8 | 2026-12-08 | Heap-based Buffer Overflow Vulnerability in JP1/SNMP System Observer - Agent for Process.

This issue affects JP1/SNMP S |
| CVE-2026-110387 | 9.8 | 2026-12-08 | Improper Validation of Specified Quantity in Input Vulnerability in JP1/File Transmission Server/FTP.

This issue affect |
| CVE-2026-110388 | 9.8 | 2026-12-08 | Path Traversal Vulnerability in JP1/File Transmission Server/FTP.

This issue affects JP1/File Transmission Server/FTP:  |
| CVE-2026-110389 | 9.8 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1/SNMP System Observer.

This issue affects JP1/SNMP System Observer: fro |
| CVE-2026-120164 | 10.0 | 2026-12-08 | SAP Kyma API Gateway does not correctly enforce authorization rules when certain routing configurations overlap. An unau |
| CVE-2026-121788 | 8.2 | 2026-12-08 | OS Command Injection Vulnerability in JP1/Integrated Management 3 - Manager, JP1/Integrated Management 2 - Manager and J |
| CVE-2026-121789 | 7.6 | 2026-12-08 | Missing Authorization Vulnerability in JP1/Integrated Management 3 - Manager, JP1/Integrated Management 2 - Manager and  |
| CVE-2026-129608 | 9.8 | 2026-12-08 | Missing Authentication Vulnerability in JP1/IT Desktop Management 2.

This issue affects JP1/IT Desktop Management 2 - M |
| CVE-2026-114747 | 9.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114748 | 9.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114749 | 7.5 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114750 | 8.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114751 | 8.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database.

This issue affects Hitachi Advanced Database: from 06-0 |
| CVE-2026-114752 | 7.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114753 | 8.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114754 | 7.5 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database.

This issue affects Hitachi Advanced Database: from 06-0 |
| CVE-2026-114755 | 8.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114756 | 7.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114757 | 7.5 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114758 | 7.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114759 | 7.0 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114760 | 8.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114761 | 7.5 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114762 | 7.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114763 | 7.1 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114764 | 8.8 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114765 | 9.9 | 2026-12-08 | Out-of-bounds Write Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hit |
| CVE-2026-114766 | 9.6 | 2026-12-08 | Out-of-bounds Read Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hita |
| CVE-2026-114767 | 7.8 | 2026-12-08 | Out-of-bounds Read Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hita |
| CVE-2026-114768 | 7.5 | 2026-12-08 | Out-of-bounds Read Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hita |
| CVE-2026-114769 | 7.1 | 2026-12-08 | Out-of-bounds Read Vulnerability in Hitachi Advanced Database.

This issue affects Hitachi Advanced Database: from 06-00 |
| CVE-2026-114770 | 7.5 | 2026-12-08 | Out-of-bounds Read Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hita |
| CVE-2026-114771 | 9.8 | 2026-12-08 | Authentication Bypass Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects H |
| CVE-2026-114772 | 8.8 | 2026-12-08 | Authentication Bypass Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects H |
| CVE-2026-114773 | 8.8 | 2026-12-08 | Improper Authentication Information Validation Vulnerability in Hitachi Advanced Database.

This issue affects Hitachi A |
| CVE-2026-114774 | 7.4 | 2026-12-08 | Improper Authentication Information Validation Vulnerability in Hitachi Advanced Database.

This issue affects Hitachi A |
| CVE-2026-114775 | 8.8 | 2026-12-08 | Improper Authorization Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects  |
| CVE-2026-114776 | 7.7 | 2026-12-08 | Missing Authorization Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects H |
| CVE-2026-114777 | 7.5 | 2026-12-08 | Denial of Service Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hitac |
| CVE-2026-114778 | 7.1 | 2026-12-08 | OS Command Injection Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue affects Hi |
| CVE-2026-114779 | 8.8 | 2026-12-08 | Incorrect Permission Assignment Vulnerability in Hitachi Advanced Database and Hitachi Advanced Data Binder.

This issue |
| CVE-2026-114780 | 8.1 | 2026-12-08 | External Control of File Path Vulnerability in Hitachi Advanced Database.


This issue affects Hitachi Advanced Database |
| CVE-2026-115306 | 9.4 | 2026-12-08 | External Control of File Path Vulnerability in JP1 Products.

This issue affects JP1/Integrated Management 3 - Manager:  |
| CVE-2026-115307 | 8.1 | 2026-12-08 | Predictable from Observable State Vulnerability in JP1 Products.

This issue affects JP1/Integrated Management 3 - Manag |
| CVE-2026-115308 | 7.7 | 2026-12-08 | Heap-based Buffer Overflow Vulnerability in JP1 Products.

This issue affects JP1/Integrated Management 3 - Manager: fro |
| CVE-2026-115309 | 7.7 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1 Products.

This issue affects JP1/Integrated Management 3 - Manager: fr |
| CVE-2026-115660 | 7.6 | 2026-12-08 | Out-of-Bounds Write Vulnerability in JP1/Automatic Job Management System 3 - Manager.

This issue affects JP1/Automatic  |
| CVE-2026-115661 | 7.7 | 2026-12-08 | Heap-based Buffer Overflow Vulnerability in JP1/Automatic Job Management System 3 - Manager.

This issue affects JP1/Aut |
| CVE-2026-115662 | 7.3 | 2026-12-08 | Heap-based Buffer Overflow Vulnerability in JP1/Automatic Job Management System 3 - Manager.

This issue affects JP1/Aut |
| CVE-2026-115663 | 8.3 | 2026-12-08 | Heap-based Buffer Overflow Vulnerability in JP1/Automatic Job Management System 3 - Manager.

This issue affects JP1/Aut |
| CVE-2026-115664 | 7.5 | 2026-12-08 | NULL Pointer Dereference Vulnerability in JP1/Automatic Job Management System 3 - Manager.

This issue affects JP1/Autom |
| CVE-2026-115665 | 8.6 | 2026-12-08 | Out-of-Bounds Write Vulnerability in JP1/Automatic Job Management System 3 - Manager.

This issue affects JP1/Automatic  |
| CVE-2026-115666 | 9.4 | 2026-12-08 | Stack-based Buffer Overflow Vulnerability in JP1/Automatic Job Management System 3.

This issue affects JP1/Automatic Jo |
| CVE-2026-115667 | 7.5 | 2026-12-08 | Incorrect Permission Assignment Vulnerability in JP1/Automatic Job Management System 3.

This issue affects JP1/Automati |
| CVE-2026-115668 | 7.3 | 2026-12-08 | Heap-based Buffer Overflow Vulnerability in JP1/Automatic Job Management System 3 - Manager.

This issue affects JP1/Aut |
| CVE-2026-115669 | 7.3 | 2026-12-08 | Heap-based Buffer Overflow Vulnerability in JP1/Automatic Job Management System 3 - Manager.

This issue affects JP1/Aut |
| CVE-2026-115670 | 8.8 | 2026-12-08 | Reliance on Untrusted Inputs in a Security Decision Vulnerability in JP1/Automatic Job Management System 3 - Manager.

T |
| CVE-2026-115671 | 7.0 | 2026-12-08 | Uncontrolled Search Path Element Vulnerability in JP1/Automatic Job Management System 3 for Cloud Service Applications.
 |
| CVE-2026-115672 | 7.0 | 2026-12-08 | Uncontrolled Search Path Element Vulnerability in JP1/Automatic Job Management System 3 - Manager.

This issue affects J |
| CVE-2026-137167 | 8.8 | 2026-12-08 | JMA Standard Receipt Software WebORCA On-Premises Edition provided by ORCA Management Organization Co., Ltd. contains an |
| CVE-2026-144158 | 8.8 | 2026-12-08 | Improper Control of Filename for Include/Require Statement in PHP Program ('PHP Remote File Inclusion') vulnerability in |
| CVE-2026-86557 | 8.1 | 2026-12-08 | ZTE SCP1.0 contains an improper interface access control vulnerability, posing a risk of device information leakage. |
| CVE-2026-141676 | 8.8 | 2026-12-08 | JMA Standard Receipt Software WebORCA On-Premises Edition provided by ORCA Management Organization Co., Ltd. contains an |
| CVE-2026-144487 | 8.1 | 2026-12-08 | Vendure before 3.7.3 contains an information exposure vulnerability in RequestContext.serialize() in packages/core/src/a |
| CVE-2026-113473 | 9.8 | 2026-12-08 | An SQL injection in the session-token validation of the websocket control back ends allows an unauthenticated remote att |
| CVE-2026-113476 | 7.4 | 2026-12-08 | The API accepts unencrypted HTTP connections and does not enforce HTTPS by default. An unauthenticated remote attacker i |
| CVE-2026-113477 | 8.8 | 2026-12-08 | The device database stores user passwords in a recoverable format encrypted with AES-128-ECB in addition to an unsalted  |
| CVE-2026-113479 | 9.8 | 2026-12-08 | The API compares an authentication hash using the loose equality operator instead of a strict, constant-time comparison. |
| CVE-2026-133354 | 9.9 | 2026-12-08 | A privilege escalation flaw was found in OpenShift Operator Lifecycle Manager (OLMv0). When a ClusterServiceVersion list |
| CVE-2026-144689 | 7.5 | 2026-12-08 | A heap-based buffer overflow exists in the DSA signature verification of RNP when it is built with the OpenSSL backend ( |
| CVE-2026-144690 | 7.5 | 2026-12-08 | When RNP decrypts a message whose session key is encrypted to a public key (a version 3 PKESK packet) and whose data use |
| CVE-2026-144697 | 7.5 | 2026-12-08 | The streaming decompressor `compressed_src_read()` in `src/librepgp/stream-parse.cpp` inflates Compressed Data packets ( |
| CVE-2026-86558 | 9.0 | 2026-12-08 | ZTE SCP1.0 contains an improper interface access control vulnerability, which may result in device token leakage and lea |
| CVE-2026-137830 | 9.8 | 2026-12-08 | HEOS (AIOS-6) firmware before 3.139.175 exposes a firmware update interface that does not require authentication. An una |
| CVE-2026-143944 | 9.8 | 2026-12-08 | HEOS (AIOS-6) firmware before 3.139.175 does not verify the authenticity of the root filesystem contained in firmware up |
| CVE-2026-144014 | 8.8 | 2026-12-08 | Improper Control of Filename for Include/Require Statement in PHP Program ('PHP Remote File Inclusion') vulnerability in |
| CVE-2026-101197 | 7.1 | 2026-12-08 | A vulnerability has been identified in SCALANCE LPE9403 (6GK5998-3GS00-2AC2) (All versions), SCALANCE LPE9423 (6GK5998-3 |
| CVE-2026-103862 | 8.8 | 2026-12-08 | A vulnerability has been identified in Polarion V2506 (All versions < V2506.2610). Affected application contains a path  |
| CVE-2026-121004 | 7.8 | 2026-12-08 | A vulnerability has been identified in Tecnomatix Plant Simulation V2504 (All versions < V2504.0021), Tecnomatix Plant S |
| CVE-2026-121005 | 7.8 | 2026-12-08 | A vulnerability has been identified in Tecnomatix Plant Simulation V2504 (All versions < V2504.0021), Tecnomatix Plant S |
| CVE-2026-121879 | 9.8 | 2026-12-08 | A vulnerability has been identified in SICAM FCM Configurator (All versions). Directory Path Traversal that allows an at |
| CVE-2026-133110 | 8.5 | 2026-12-08 | Affected products do not properly restrict file system access in the filebrowser of the previous web pages. This could a |
| CVE-2026-135681 | 8.1 | 2026-12-08 | The web server of the affected products does not implement sufficient request-origin verification for previous web pages |
| CVE-2026-136161 | 7.5 | 2026-12-08 | The PUT/GET service of the affected products does not properly validate incoming requests.  This could allow an attacker |
| CVE-2026-136162 | 7.5 | 2026-12-08 | The BRCV SFB of the affected products does not properly validate incoming data. This could allow a remote unauthenticate |
| CVE-2026-138155 | 7.5 | 2026-12-08 | chiaki-ng 1.7.1 before 1.10.1 contains a stack buffer overflow vulnerability in get_stun_servers() in lib/src/remote/hol |
| CVE-2026-138156 | 7.5 | 2026-12-08 | chiaki-ng 1.7.2 before 1.10.1 contains a stack buffer overflow vulnerability in get_stun_servers() in lib/src/remote/hol |
| CVE-2026-138157 | 7.5 | 2026-12-08 | chiaki-ng 1.7.1 before 1.10.1 contains a stack buffer overflow vulnerability in http_ps4_session_wakeup() that allows a  |
| CVE-2026-33859 | 7.5 | 2026-12-08 | A vulnerability has been identified in Polarion V2506 (All versions < V2506.2512). Affected application is vulnerable to |
| CVE-2026-33860 | 8.0 | 2026-12-08 | A vulnerability has been identified in Polarion V2506 (All versions < V2506.2610). Affected application is vulnerable to |
| CVE-2026-100964 | 8.8 | 2026-12-08 | NVIDIA NemoClaw for Linux contains a vulnerability where an attacker may cause an execution with unnecessary privileges. |
| CVE-2026-100966 | 8.8 | 2026-12-08 | NVIDIA NemoClaw for Linux contains a vulnerability where a user may cause an improper isolation or compartmentalization  |
| CVE-2026-100984 | 8.6 | 2026-12-08 | NVIDIA NemoClaw for Linux contains a vulnerability where an attacker may cause a missing authorization issue. A successf |
| CVE-2026-110341 | 8.4 | 2026-12-08 | NVIDIA NemoClaw for Linux contains a vulnerability where a user may cause a not failing securely issue. A successful exp |
| CVE-2026-110343 | 8.4 | 2026-12-08 | NVIDIA NemoClaw for Linux contains a vulnerability where a user may cause an initialization of a resource with insecure  |
| CVE-2026-110345 | 8.1 | 2026-12-08 | NVIDIA NemoClaw for Linux contains a vulnerability where an attacker may cause a use of hardcoded credentials issue. A s |
| CVE-2026-110346 | 7.5 | 2026-12-08 | NVIDIA NemoClaw for Linux contains a vulnerability where an attacker may cause a download of code without integrity chec |
| CVE-2026-110347 | 7.5 | 2026-12-08 | NVIDIA NemoClaw for Linux contains a vulnerability where an attacker may cause an allocation of resources without limits |
| CVE-2026-110348 | 7.5 | 2026-12-08 | NVIDIA NemoClaw for Linux contains a vulnerability where an attacker may cause a download of code without integrity chec |
| CVE-2026-110349 | 7.5 | 2026-12-08 | NVIDIA NemoClaw for Linux contains a vulnerability where an attacker may cause a download of code without integrity chec |
| CVE-2026-110350 | 7.1 | 2026-12-08 | NVIDIA NemoClaw for Linux contains a vulnerability where an attacker may cause a missing authentication for critical fun |
| CVE-2026-147027 | 8.8 | 2026-12-08 | Use-after-free in the SVG component. This vulnerability was fixed in Firefox 162, Firefox ESR 115.47, and Firefox ESR 15 |
| CVE-2026-147029 | 8.8 | 2026-12-08 | Use-after-free in the Layout component. This vulnerability was fixed in Firefox 162, Firefox ESR 115.47, and Firefox ESR |
| CVE-2026-147030 | 9.6 | 2026-12-08 | Sandbox escape due to use-after-free in the Networking: Cache component. This vulnerability was fixed in Firefox 162, Fi |
| CVE-2026-147032 | 8.8 | 2026-12-08 | Use-after-free in the SVG component. This vulnerability was fixed in Firefox 162, Firefox ESR 115.47, and Firefox ESR 15 |
| CVE-2026-147033 | 8.8 | 2026-12-08 | Use-after-free in the JavaScript Engine component. This vulnerability was fixed in Firefox 162, Firefox ESR 115.47, and  |
| CVE-2026-147035 | 8.8 | 2026-12-08 | Use-after-free in the Layout: Block and Inline component. This vulnerability was fixed in Firefox 162, Firefox ESR 115.4 |
| CVE-2026-147036 | 8.8 | 2026-12-08 | Use-after-free in the CSS Parsing and Computation component. This vulnerability was fixed in Firefox 162, Firefox ESR 11 |
| CVE-2026-147038 | 8.8 | 2026-12-08 | Use-after-free in the Layout component. This vulnerability was fixed in Firefox 162, Firefox ESR 115.47, and Firefox ESR |
| CVE-2026-147039 | 8.8 | 2026-12-08 | Use-after-free in the DOM: Service Workers component. This vulnerability was fixed in Firefox 162, Firefox ESR 115.47, a |
| CVE-2026-147040 | 8.8 | 2026-12-08 | Use-after-free in the CSS Parsing and Computation component. This vulnerability was fixed in Firefox 162, Firefox ESR 11 |
| CVE-2026-147046 | 8.8 | 2026-12-08 | Use-after-free in the Layout component. This vulnerability was fixed in Firefox 162, Firefox ESR 115.47, and Firefox ESR |
| CVE-2026-147048 | 8.8 | 2026-12-08 | Use-after-free in the Layout: Grid component. This vulnerability was fixed in Firefox 162, Firefox ESR 115.47, and Firef |
| CVE-2026-147050 | 8.8 | 2026-12-08 | Privilege escalation due to incorrect boundary conditions in the Networking: HTTP component. This vulnerability was fixe |
| CVE-2026-147051 | 8.8 | 2026-12-08 | Use-after-free in the DOM: Navigation component. This vulnerability was fixed in Firefox 162, Firefox ESR 115.47, and Fi |
| CVE-2026-147053 | 8.8 | 2026-12-08 | Use-after-free in the XSLT component. This vulnerability was fixed in Firefox 162, Firefox ESR 115.47, and Firefox ESR 1 |
| CVE-2026-147054 | 8.8 | 2026-12-08 | Privilege escalation in the Networking component. This vulnerability was fixed in Firefox 162, Firefox ESR 115.47, and F |
| CVE-2026-147056 | 8.8 | 2026-12-08 | Use-after-free in the Layout: Images, Video, and HTML Frames component. This vulnerability was fixed in Firefox 162, Fir |
| CVE-2026-147060 | 8.8 | 2026-12-08 | Use-after-free in the Graphics: WebRender component. This vulnerability was fixed in Firefox 162, Firefox ESR 115.47, an |
| CVE-2026-147061 | 8.8 | 2026-12-08 | Privilege escalation due to use-after-free in the Graphics: CanvasWebGL component. This vulnerability was fixed in Firef |
| CVE-2026-147065 | 9.6 | 2026-12-08 | Sandbox escape due to use-after-free in the Places component. This vulnerability was fixed in Firefox 162 and Firefox ES |
| CVE-2026-147066 | 8.8 | 2026-12-08 | Use-after-free in the DOM: Core & HTML component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147067 | 8.8 | 2026-12-08 | Use-after-free in the JavaScript: GC component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147068 | 9.6 | 2026-12-08 | Sandbox escape due to use-after-free in the IPC component. This vulnerability was fixed in Firefox 162 and Firefox ESR 1 |
| CVE-2026-147069 | 8.8 | 2026-12-08 | Use-after-free in the Layout component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147070 | 8.8 | 2026-12-08 | Privilege escalation in the Safe Browsing component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147071 | 8.8 | 2026-12-08 | Privilege escalation in the DOM: Navigation component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9 |
| CVE-2026-147072 | 8.8 | 2026-12-08 | Use-after-free in the JavaScript: GC component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147074 | 8.8 | 2026-12-08 | Use-after-free in the DOM: Core & HTML component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147075 | 8.8 | 2026-12-08 | Use-after-free in the Networking component. This vulnerability was fixed in Firefox 162. |
| CVE-2026-147076 | 8.8 | 2026-12-08 | Use-after-free in the Layout component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147078 | 8.8 | 2026-12-08 | Use-after-free in the Layout component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147079 | 8.8 | 2026-12-08 | Use-after-free in the Layout: Text and Fonts component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153. |
| CVE-2026-147080 | 8.8 | 2026-12-08 | Use-after-free in the Graphics: ImageLib component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147083 | 8.8 | 2026-12-08 | Use-after-free in the CSS Parsing and Computation component. This vulnerability was fixed in Firefox 162 and Firefox ESR |
| CVE-2026-147085 | 8.8 | 2026-12-08 | Use-after-free in the JavaScript: GC component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147086 | 8.8 | 2026-12-08 | Use-after-free in the Networking: HTTP component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147087 | 8.8 | 2026-12-08 | Privilege escalation in the Graphics: CanvasWebGL component. This vulnerability was fixed in Firefox 162 and Firefox ESR |
| CVE-2026-147090 | 8.8 | 2026-12-08 | Privilege escalation in the New Tab Page component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147092 | 8.8 | 2026-12-08 | Privilege escalation in the WebExtensions component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147094 | 8.8 | 2026-12-08 | Privilege escalation due to incorrect boundary conditions in the Audio/Video component. This vulnerability was fixed in  |
| CVE-2026-147095 | 8.8 | 2026-12-08 | Privilege escalation due to use-after-free in the Machine Learning: On Device component. This vulnerability was fixed in |
| CVE-2026-147109 | 8.8 | 2026-12-08 | Use-after-free in the Audio/Video component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147116 | 8.8 | 2026-12-08 | Use-after-free in the JavaScript Engine component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153.9. |
| CVE-2026-147118 | 8.8 | 2026-12-08 | Use-after-free in the CSS Parsing and Computation component. This vulnerability was fixed in Firefox 162 and Firefox ESR |
| CVE-2026-147137 | 8.8 | 2026-12-08 | Privilege escalation in the Request Handling component. This vulnerability was fixed in Firefox 162 and Firefox ESR 153. |
| CVE-2026-147139 | 8.8 | 2026-12-08 | Privilege escalation in the Machine Learning: General component. This vulnerability was fixed in Firefox ESR 153.9. |
| CVE-2026-147140 | 8.8 | 2026-12-08 | Use-after-free in the Audio/Video: cubeb component. This vulnerability was fixed in Firefox ESR 153.9. |
| CVE-2026-24219 | 7.8 | 2026-12-08 | NVIDIA Isaac Lab for all platforms contains a vulnerability where an attacker could cause code injection. A successful e |
| CVE-2026-24224 | 9.8 | 2026-12-08 | NVIDIA CUDA-Quantum contains a vulnerability where an attacker could cause an OS command injection. A successful exploit |
| CVE-2026-24230 | 7.8 | 2026-12-08 | NVIDIA NeMo Automodel for all platforms contains a vulnerability where an attacker may cause a deserialization of untrus |
| CVE-2026-126260 | 9.8 | 2026-12-08 | A server-side request forgery (ssrf) vulnerability in Fortinet FortiAnalyzer 8.0.0, FortiAnalyzer 7.6.0 through 7.6.7, F |
| CVE-2026-132179 | 7.2 | 2026-12-08 | In SmartOS 12.5.5.1 and prior versions, the write method from the /file JSON-RPC endpoint allows attackers with access t |
| CVE-2026-144222 | 8.1 | 2026-12-08 | A maliciously crafted script or add-in, when executed in the Autodesk Fusion desktop application, can trigger an Exposed |
| CVE-2026-144223 | 8.6 | 2026-12-08 | An unauthenticated local process, when accessing the embedded WebView debugging interface in the Autodesk Fusion desktop |
| CVE-2026-144308 | 8.0 | 2026-12-08 | A maliciously crafted webpage, when visited by a user with the Autodesk Fusion desktop application running, can trigger  |
| CVE-2026-147268 | 7.5 | 2026-12-08 | InternLM LMDeploy 0.12.3 through 0.18.0 contains an uncontrolled resource consumption vulnerability that allows remote a |
| CVE-2026-147269 | 7.5 | 2026-12-08 | InternLM LMDeploy 0.13.0 through 0.18.0 contains an uncontrolled resource consumption vulnerability that allows remote a |
| CVE-2026-147270 | 7.5 | 2026-12-08 | InternLM LMDeploy through 0.18.0 contains an uncontrolled resource consumption vulnerability in _load_http_url() that al |
| CVE-2026-147276 | 7.5 | 2026-12-08 | ProcessWire 3.0.166 before 3.0.260 contains an incorrect authorization vulnerability that allows requesters who can view |
| CVE-2026-147277 | 7.6 | 2026-12-08 | ProcessWire before 3.0.260 contains a stored cross-site scripting vulnerability in AdminThemeUikit main.js that lets aut |
| CVE-2026-147279 | 7.4 | 2026-12-08 | Atom through 7.0 contains an authorization bypass vulnerability in the Custom Components API that allows attackers to ac |
| CVE-2026-147283 | 8.1 | 2026-12-08 | Worklenz before 3.4.3 contains a missing authorization vulnerability that allows any authenticated user to delete arbitr |
| CVE-2026-147287 | 7.8 | 2026-12-08 | RT-Thread through 5.3.0 contains a use-after-free vulnerability in the DFS v2 file layer that allows local user processe |
| CVE-2026-147288 | 7.8 | 2026-12-08 | RT-Thread through 5.3.0 contains a type confusion vulnerability in mqueue.c that allows local RT-Smart user processes to |
| CVE-2026-147291 | 7.8 | 2026-12-08 | RT-Thread through 5.3.0 contains a use-after-free vulnerability in the Serial V2 driver where rt_serial_rx_disable() and |
| CVE-2026-147292 | 7.0 | 2026-12-08 | RT-Thread through 5.3.0 contains a use-after-free vulnerability in rt_mb_delete(), rt_mq_delete() and rt_mp_delete() tha |
| CVE-2026-147374 | 9.8 | 2026-12-08 | tgt through 1.0.99 contains a heap buffer overflow in iscsi_rx_handler()/do_recv() in usr/iscsi/iscsid.c that allows log |
| CVE-2026-147388 | 8.0 | 2026-12-08 | Psono Client browser extension versions 3.0.6 through 4.8.1 accepted WebAuthn request messages from arbitrary JavaScript |
| CVE-2026-147391 | 8.2 | 2026-12-08 | Psono App for Android versions 2.5.0 through 3.3.3 handled password and passkey provider requests in its exported MainAc |
| CVE-2026-147393 | 7.1 | 2026-12-08 | Psono App for Android versions 1.6.1 through 3.3.3 received SAML and OIDC callbacks through the custom com.psono.psono U |
| CVE-2026-147394 | 8.1 | 2026-12-08 | Psono Server Enterprise Edition versions 1.2.0 through 7.4.3 accepted arbitrary return_to_url values during SAML login i |
| CVE-2026-147395 | 8.1 | 2026-12-08 | Psono Server Enterprise Edition versions 1.8.0 through 7.4.3 could disclose OIDC login tokens through improperly validat |
| CVE-2026-147396 | 8.2 | 2026-12-08 | Psono App for Android versions 2.5.0 through 3.3.4 did not bind passkey response origins to the identity of the applicat |
| CVE-2026-147397 | 8.8 | 2026-12-08 | Psono Image Updater before commit 49c573f1817ebb3a4707f8377b3dab11045bedde passes the DEBUG environment variable directl |
| CVE-2026-119750 | 8.2 | 2026-12-08 | libcsp through 2.1, fixed in commits 0abf547 and d960ac5, contains an out-of-bounds write vulnerability in the ZeroMQ in |
| CVE-2026-126124 | 10.0 | 2026-12-08 | Deserialization of untrusted data in Ivanti IT Service Management before version 2026.3.1.3, and Ivanti IT Service Manag |
| CVE-2026-126125 | 8.8 | 2026-12-08 | SQL injection in Ivanti IT Service Management before version 2026.3.1.3, and Ivanti IT Service Management (On-Prem) befo |
| CVE-2026-126126 | 8.8 | 2026-12-08 | SQL injection in Ivanti IT Service Management before version 2026.3.1.3, and Ivanti IT Service Management (On-Prem) befo |
| CVE-2026-126127 | 8.8 | 2026-12-08 | SQL injection in Ivanti IT Service Management before version 2026.3.1.3, and Ivanti IT Service Management (On-Prem) befo |
| CVE-2026-141275 | 9.8 | 2026-12-08 | Missing authentication in Ivanti Virtual Traffic Manager before version 22.9R7 allows a remote unauthenticated attacker  |
| CVE-2026-142393 | 7.2 | 2026-12-08 | OS command injection in Ivanti Virtual Traffic Manager before version 22.9R7 allows a remote authenticated attacker with |
| CVE-2026-144411 | 7.2 | 2026-12-08 | Hermes Agent is an open-source autonomous AI agent built by Nous Research for running tool-using workflows across CLI, d |
| CVE-2026-146763 | 9.6 | 2026-12-08 | Incorrect authorization in user-account creation in the Flock Safety Platform, Flock's hosted platform, prior to 2026-11 |
| CVE-2026-146764 | 8.7 | 2026-12-08 | Incorrect authorization in user role updates in the Flock Safety Platform, Flock's hosted platform, prior to 2026-11-04, |
| CVE-2026-146765 | 9.9 | 2026-12-08 | OS command injection in data-preservation requests in the Flock Safety Platform, Flock's hosted platform, prior to 2026- |
| CVE-2026-146768 | 7.5 | 2026-12-08 | Allocation of resources without limits in request handling of the user management service in the Flock Safety Platform,  |
| CVE-2026-146769 | 8.2 | 2026-12-08 | Improper control of interaction frequency in event delivery in the Flock Safety Platform, Flock's hosted platform, prior |
| CVE-2026-146771 | 7.1 | 2026-12-08 | Missing authorization in Statement of Work document generation in the Flock Safety Platform's planning portal, prior to  |
| CVE-2026-146773 | 7.1 | 2026-12-08 | Authentication bypass by spoofing in account sign-in of Nova, Flock's hosted investigations product, from 2025-11-21 to  |
| CVE-2026-147438 | 7.5 | 2026-12-08 | Coroot through 1.30.0 contains a decompression bomb vulnerability in the collector /v1/logs and /v1/traces endpoints tha |
| CVE-2026-147440 | 8.0 | 2026-12-08 | ClearML Python SDK before 2.4.0 contains a path traversal vulnerability in StorageManager.download_file and download_fol |
| CVE-2026-21377 | 7.8 | 2026-12-08 | Memory corruption while processing video decryption in a trusted app. |
| CVE-2026-25296 | 7.3 | 2026-12-08 | Transient DOS while processing multiple concurrent client registration attempts in the trustzone. |
| CVE-2026-66120 | 7.8 | 2026-12-08 | Memory Corruption when processing AXI path data in camera driver due to insufficient validation of path data type leadin |
| CVE-2026-66121 | 7.8 | 2026-12-08 | Memory Corruption when destroying FastRPC contexts by client ID due to continued access of freed context entry during it |
| CVE-2026-66123 | 7.5 | 2026-12-08 | Transient DOS when processing malformed transmit power envelope information elements in WiFi beacon frames due to insuff |
| CVE-2026-66124 | 7.5 | 2026-12-08 | Transient DOS when processing a malformed UHR Operation information element with an undersized payload in a crafted mana |
| CVE-2026-66125 | 7.8 | 2026-12-08 | Memory Corruption when parsing XML configuration data with an unbounded number of configurations exceeding the maximum a |
| CVE-2026-66126 | 7.8 | 2026-12-08 | Memory Corruption when retrieving DSP attributes on a DMA buffer handle due to uninitialized domain file context causing |
| CVE-2026-66127 | 7.8 | 2026-12-08 | Memory Corruption when processing LTM configuration tables from an XML file with invalid table length values exceeding d |
| CVE-2026-66128 | 7.5 | 2026-12-08 | Transient DOS when unencrypted spoofed management messages are accepted from a man-in-the-middle over powerline network  |
| CVE-2026-66129 | 7.5 | 2026-12-08 | Transient DOS when processing a malformed sub-IE with an invalid content length inside a Non-Transmitting BSSID Profile  |
| CVE-2026-66130 | 7.5 | 2026-12-08 | Transient DOS when processing a malformed Transmit Power Envelope Information Element in beacon or probe response messag |
| CVE-2026-66131 | 7.8 | 2026-12-08 | Memory Corruption when processing socket connection requests due to use-after-free of DNS resolved address during networ |
| CVE-2026-66136 | 7.8 | 2026-12-08 | Memory Corruption when processing a block read IOCTL request due to missing validation of user-controlled data size fiel |
| CVE-2026-66137 | 7.8 | 2026-12-08 | Memory Corruption when processing command line input containing consecutive whitespace characters during display operati |
| CVE-2026-76112 | 9.9 | 2026-12-08 | Dell ObjectScale, versions prior to ObjectScale 4.4.0.2, contains an Improper Authentication vulnerability. An unauthent |
| CVE-2026-79997 | 7.0 | 2026-12-08 | Memory Corruption when processing FastRPC requests due to incorrect handle type being passed during buffer address updat |
| CVE-2026-79998 | 7.8 | 2026-12-08 | Memory Corruption when processing memory mapping requests with zero-size allocation during pool memory operations. |
| CVE-2026-80002 | 7.8 | 2026-12-08 | Memory Corruption when processing GPU memory entries during speculative page faults without holding the memory map lock. |
| CVE-2026-80004 | 7.8 | 2026-12-08 | Memory corruption while processing operations in KGSL driver. |
| CVE-2026-102285 | 7.5 | 2026-12-08 | Apollo Router Core is a configurable graph router written in Rust to run a federated supergraph using Apollo Federation  |
| CVE-2026-102287 | 7.5 | 2026-12-08 | Apollo Router is a configurable graph router written in Rust to run a federated supergraph using Apollo Federation 2. Fr |
| CVE-2026-142520 | 7.6 | 2026-12-08 | An authentication bypass vulnerability in the listed NETGEAR RAX30 firmware version allows an adjacent attacker authenti |
| CVE-2026-144208 | 7.6 | 2026-12-08 | An authentication bypass vulnerability in the listed NETGEAR D6400 router firmware allows an attacker authenticated to t |
| CVE-2026-147502 | 9.8 | 2026-12-08 | NFS-Ganesha V4.0 through V15.14 contains a heap buffer overflow vulnerability in xdr_setaclargs that allows unauthentica |
| CVE-2026-147505 | 7.5 | 2026-12-08 | jsdiff through 9.0.0 contains an uncontrolled recursion vulnerability in applyPatches() that allows attackers to exhaust |
| CVE-2026-147524 | 9.8 | 2026-12-08 | yt-dlp-web-ui through 4.0.0 contains an argument injection vulnerability in PlaylistDetect that allows unauthenticated a |
| CVE-2026-147561 | 7.2 | 2026-12-08 | HID Global Mercury EP1502 door controller firmware through 1.24.1 contains a format string vulnerability that allows aut |
| CVE-2026-76636 | 9.8 | 2026-12-08 | Diamond Key International Omega 5000 versions prior to 10.8.2, and versions prior to 10.11.0 on later release lines, con |
| CVE-2026-76637 | 8.8 | 2026-12-08 | Diamond Key International Omega 5000 versions prior to 10.8.2, and versions prior to 10.10.0 on later release lines, con |
| CVE-2026-76638 | 8.1 | 2026-12-08 | Diamond Key International Omega 5000 versions prior to 10.8.2, and versions prior to 10.11.0 on later release lines, con |
| CVE-2026-77576 | 8.2 | 2026-12-08 | pygeoapi is a Python server implementation of the OGC API suite of standards. From 0.23.0 until 0.23.5, the OGRProvider  |
| CVE-2026-85282 | 10.0 | 2026-12-08 | Enclave is a secure JavaScript sandbox designed for safe AI agent code execution. Prior to 2.15.0, createSecureProxy in  |
| CVE-2026-85283 | 10.0 | 2026-12-08 | Enclave is a secure JavaScript sandbox designed for safe AI agent code execution. Prior to 2.15.0, sanitizeValue in libs |
| CVE-2026-102681 | 7.5 | 2026-12-08 | eProsima Fast DDS is a C++ implementation of the DDS (Data Distribution Service) standard of the OMG (Object Management  |
| CVE-2026-103566 | 8.2 | 2026-12-08 | Stack-based buffer overflow in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-105555 | 7.0 | 2026-12-08 | Integer underflow (wrap or wraparound) in Windows Maps allows an authorized attacker to elevate privileges locally. |
| CVE-2026-105730 | 7.0 | 2026-12-08 | Use after free in Windows Subsystem for Linux allows an authorized attacker to elevate privileges locally. |
| CVE-2026-109458 | 7.0 | 2026-12-08 | Out-of-bounds read in Windows Parental Controls allows an authorized attacker to elevate privileges locally. |
| CVE-2026-109470 | 9.6 | 2026-12-08 | Trust boundary violation in Remote Desktop Client allows an unauthorized attacker to execute code over a network. |
| CVE-2026-116709 | 7.5 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-116711 | 8.2 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-116713 | 7.2 | 2026-12-08 | Null pointer dereference in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-118121 | 7.5 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-118155 | 8.8 | 2026-12-08 | Incorrect authorization in Microsoft Exchange Server allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-118158 | 9.8 | 2026-12-08 | Use after free in Microsoft Exchange Server allows an unauthorized attacker to execute code over a network. |
| CVE-2026-118281 | 8.2 | 2026-12-08 | Improper handling of length parameter inconsistency in Windows Hyper-V allows an authorized attacker to elevate privileg |
| CVE-2026-118284 | 7.5 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-119973 | 8.2 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-121666 | 8.1 | 2026-12-08 | Missing authentication for critical function in Azure CycleCloud allows an unauthorized attacker to elevate privileges o |
| CVE-2026-122185 | 7.4 | 2026-12-08 | Improper validation of certificate with host mismatch in Microsoft QUIC allows an unauthorized attacker to perform spoof |
| CVE-2026-122187 | 7.4 | 2026-12-08 | Improper certificate validation in Microsoft QUIC allows an unauthorized attacker to perform spoofing over a network. |
| CVE-2026-122195 | 7.2 | 2026-12-08 | Access of resource using incompatible type ('type confusion') in Microsoft Dynamics 365 (on-premises) allows an authoriz |
| CVE-2026-122199 | 8.1 | 2026-12-08 | Remote Code Execution in Windows Routing and Remote Access Service (RRAS) allows attacker to gain an unauthorized access |
| CVE-2026-122200 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-122201 | 7.8 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122202 | 7.5 | 2026-12-08 | Use after free in Windows Local Security Authority (LSA) allows an authorized attacker to execute code over a network. |
| CVE-2026-122203 | 7.5 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-122205 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Windows Codecs Library allows an unauthorized attacker to execute code over a ne |
| CVE-2026-122206 | 8.1 | 2026-12-08 | Use after free in Windows DNS allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122207 | 8.1 | 2026-12-08 | Use after free in Windows DNS allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122208 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Windows Remote Desktop allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122209 | 7.5 | 2026-12-08 | Release of invalid pointer or reference in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-122212 | 7.5 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-122213 | 7.5 | 2026-12-08 | Use after free in Windows Remote Desktop allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122214 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-122215 | 8.2 | 2026-12-08 | Double free in Windows Cryptographic Services allows an authorized attacker to execute code locally. |
| CVE-2026-122216 | 7.5 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Hyper-V allows an |
| CVE-2026-122217 | 8.1 | 2026-12-08 | Improper authentication in Windows Hyper-V allows an unauthorized attacker to elevate privileges over a network. |
| CVE-2026-122218 | 7.5 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-122219 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Windows GDI+ allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122272 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Hyper-V allows an |
| CVE-2026-122273 | 7.5 | 2026-12-08 | Use after free in Windows Remote Desktop allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122275 | 8.1 | 2026-12-08 | Heap-based buffer overflow in Windows Hyper-V allows an unauthorized attacker to elevate privileges over a network. |
| CVE-2026-122277 | 8.1 | 2026-12-08 | Use after free in Windows Hyper-V allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122278 | 7.5 | 2026-12-08 | Stack-based buffer overflow in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122280 | 7.8 | 2026-12-08 | Double free in Windows Encrypting File System (EFS) allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122283 | 8.1 | 2026-12-08 | Heap-based buffer overflow in Windows DNS allows an unauthorized attacker to elevate privileges over a network. |
| CVE-2026-122284 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Update Stack allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122294 | 7.0 | 2026-12-08 | Double free in Windows Encrypting File System (EFS) allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122295 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Management Instrumentation allows an authorized attacker to elevate privileges loc |
| CVE-2026-122478 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Microsoft Graphics Component allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122479 | 7.0 | 2026-12-08 | Use after free in Windows Push Notification Core allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122481 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Trace Data Helper allows an unauthorized attacker to execute code over a network |
| CVE-2026-122487 | 7.0 | 2026-12-08 | Use after free in Windows CD-ROM Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122490 | 7.0 | 2026-12-08 | Use after free in Windows Filtering Platform (WFP) allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122492 | 7.5 | 2026-12-08 | Use after free in Microsoft Graphics Component allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122497 | 7.0 | 2026-12-08 | Untrusted pointer dereference in Microsoft Bluetooth Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122499 | 7.0 | 2026-12-08 | Use after free in Windows Bluetooth Port Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122505 | 8.8 | 2026-12-08 | Double free in Windows EAP-TTLS allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122506 | 7.0 | 2026-12-08 | Use after free in Windows Mobile Device Management allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122510 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Graphics Kernel a |
| CVE-2026-122511 | 7.8 | 2026-12-08 | Protection mechanism failure in Windows Defender Application Control (WDAC) allows an authorized attacker to bypass a se |
| CVE-2026-122514 | 7.8 | 2026-12-08 | Untrusted pointer dereference in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122516 | 7.0 | 2026-12-08 | Stack-based buffer overflow in Windows DNS allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122517 | 7.8 | 2026-12-08 | Out-of-bounds read in Microsoft Graphics Component allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122519 | 7.5 | 2026-12-08 | Untrusted pointer dereference in Windows DNS allows an unauthorized attacker to disclose information over a network. |
| CVE-2026-122520 | 7.0 | 2026-12-08 | Use after free in Windows Mobile Device Management allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122528 | 7.0 | 2026-12-08 | Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122530 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Storage Port Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122535 | 7.8 | 2026-12-08 | Use after free in Windows Network Setup Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122537 | 7.0 | 2026-12-08 | Use after free in Windows NTFS allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122538 | 7.0 | 2026-12-08 | Use after free in Windows LUAFV allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122539 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Console Window Host allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122541 | 7.8 | 2026-12-08 | Double free in Windows Mobile Device Management allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122547 | 7.0 | 2026-12-08 | Use after free in Windows Management Instrumentation allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122549 | 7.0 | 2026-12-08 | Integer overflow or wraparound in Microsoft Graphics Component allows an authorized attacker to elevate privileges local |
| CVE-2026-122553 | 7.8 | 2026-12-08 | Use of uninitialized resource in Microsoft Office allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122555 | 7.0 | 2026-12-08 | Null pointer dereference in Microsoft Graphics Component allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122560 | 7.8 | 2026-12-08 | Use after free in Windows Host Guardian Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122563 | 7.8 | 2026-12-08 | Use after free in Windows MultiPoint Services allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122566 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows exFAT File System allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122572 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows GDI allows an aut |
| CVE-2026-122573 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Imaging Component allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122577 | 7.8 | 2026-12-08 | Use after free in Windows Services and Controller App allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122580 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows GDI allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122585 | 7.0 | 2026-12-08 | Use after free in Windows MIDI Service Module allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122588 | 7.0 | 2026-12-08 | Use after free in Windows MIDI Service Module allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122589 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Fast FAT Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122590 | 7.0 | 2026-12-08 | Use after free in Winlogon allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122591 | 7.0 | 2026-12-08 | Use after free in Windows exFAT File System allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122594 | 7.8 | 2026-12-08 | Stack-based buffer overflow in Windows Event Logging Service allows an authorized attacker to elevate privileges locally |
| CVE-2026-122597 | 8.8 | 2026-12-08 | Off-by-one error in Internet Explorer allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122599 | 8.8 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122600 | 8.8 | 2026-12-08 | Untrusted pointer dereference in Internet Explorer allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122612 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Windows Remote Desktop Licensing Service allows an authorized attacker to elevate privileg |
| CVE-2026-122613 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122614 | 7.8 | 2026-12-08 | Untrusted pointer dereference in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122615 | 7.0 | 2026-12-08 | Use after free in Windows Portable Device File System Driver allows an authorized attacker to elevate privileges locally |
| CVE-2026-122616 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows USB Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122618 | 8.8 | 2026-12-08 | Improper privilege management in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122622 | 7.5 | 2026-12-08 | Use after free in Windows Cred SSProvider Protocol allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-122626 | 7.0 | 2026-12-08 | Use after free in Windows Wireless Networking allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122630 | 8.8 | 2026-12-08 | Use after free in Windows Remote Assistance allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122632 | 8.2 | 2026-12-08 | Improper authorization in Console Window Host allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122636 | 7.8 | 2026-12-08 | Use of uninitialized resource in Windows DWM Core Library allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122638 | 7.0 | 2026-12-08 | Use after free in Windows PushToInstall Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122642 | 7.3 | 2026-12-08 | Heap-based buffer overflow in Windows AppX Deployment Service allows an authorized attacker to elevate privileges locall |
| CVE-2026-122643 | 7.0 | 2026-12-08 | Improper link resolution before file access ('link following') in Windows Connected User Experiences and Telemetry allow |
| CVE-2026-122645 | 7.8 | 2026-12-08 | Untrusted pointer dereference in Microsoft Graphics Component allows an authorized attacker to elevate privileges locall |
| CVE-2026-122649 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Wired AutoConfig Service allows an authorized attacker to execute code locally. |
| CVE-2026-122677 | 7.8 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122682 | 7.8 | 2026-12-08 | Use after free in Windows Web Platform Storage allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122683 | 7.8 | 2026-12-08 | Improper null termination in Windows COM+ Event System Service allows an authorized attacker to disclose information loc |
| CVE-2026-122687 | 7.5 | 2026-12-08 | Time-of-check time-of-use (toctou) race condition in Windows PowerShell allows an authorized attacker to elevate privile |
| CVE-2026-122688 | 7.8 | 2026-12-08 | Stack-based buffer overflow in Windows NTFS allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122690 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows PKU2U allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122694 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Kernel allows an  |
| CVE-2026-122696 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Audio Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122704 | 7.0 | 2026-12-08 | Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122705 | 7.8 | 2026-12-08 | Integer overflow or wraparound in Windows Graphics Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122706 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Autopilot allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122709 | 8.8 | 2026-12-08 | Use after free in Windows Media allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122711 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Win32K allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122713 | 7.0 | 2026-12-08 | Improper authorization in Microsoft ActiveX Installer Service allows an authorized attacker to elevate privileges locall |
| CVE-2026-122714 | 7.8 | 2026-12-08 | Untrusted pointer dereference in Windows Graphics Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122716 | 7.0 | 2026-12-08 | Use after free in Microsoft Windows Search Component allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122717 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Connected User Experiences and Telemetry allows an authorized attacker to elevate  |
| CVE-2026-122722 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Graphics Component allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122725 | 7.0 | 2026-12-08 | Use after free in Windows Installer allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122732 | 8.8 | 2026-12-08 | Relative path traversal in Visual Studio allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122737 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows User Manager Serv |
| CVE-2026-122738 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Fast FAT Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122739 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Win32K allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122742 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows CoreShell allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122743 | 7.0 | 2026-12-08 | Use after free in Windows Group Policy allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122744 | 8.8 | 2026-12-08 | Improper access control in Windows AppX Deployment Service allows an unauthorized attacker to bypass a security feature  |
| CVE-2026-122745 | 7.0 | 2026-12-08 | Improper input validation in Windows Shell allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122754 | 7.8 | 2026-12-08 | Out-of-bounds read in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122756 | 7.0 | 2026-12-08 | Integer underflow (wrap or wraparound) in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122762 | 7.0 | 2026-12-08 | Use after free in Windows Registry allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122767 | 8.8 | 2026-12-08 | Improper link resolution before file access ('link following') in Windows Hyper-V allows an authorized attacker to eleva |
| CVE-2026-122769 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122770 | 7.0 | 2026-12-08 | Use after free in Windows Connected User Experiences and Telemetry allows an authorized attacker to elevate privileges l |
| CVE-2026-122771 | 7.0 | 2026-12-08 | Untrusted pointer dereference in Windows DHCP Client allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122772 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Telnet Client allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122777 | 7.1 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows DHCP Server allow |
| CVE-2026-122779 | 7.0 | 2026-12-08 | Use after free in Windows Assigned Access allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122780 | 7.0 | 2026-12-08 | Use after free in Windows Compatibility Inventory Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122781 | 8.1 | 2026-12-08 | Use after free in Windows DHCP Server allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122783 | 8.0 | 2026-12-08 | Incorrect authorization in Microsoft Teams for Android allows an authorized attacker to elevate privileges over a networ |
| CVE-2026-122786 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122787 | 7.0 | 2026-12-08 | Integer overflow or wraparound in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122789 | 8.8 | 2026-12-08 | Improper control of generation of code ('code injection') in Visual Studio Code allows an unauthorized attacker to execu |
| CVE-2026-122791 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122793 | 7.5 | 2026-12-08 | Access of resource using incompatible type ('type confusion') in Windows DNS allows an unauthorized attacker to execute  |
| CVE-2026-122798 | 7.8 | 2026-12-08 | No cwe for this issue in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122801 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Win32K allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122802 | 7.0 | 2026-12-08 | Use after free in Windows Autopilot allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122804 | 7.8 | 2026-12-08 | Stack-based buffer overflow in Microsoft Office Visio allows an unauthorized attacker to execute code locally. |
| CVE-2026-122805 | 7.8 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-122810 | 7.0 | 2026-12-08 | Use after free in Windows Autopilot allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122813 | 7.0 | 2026-12-08 | Use after free in Windows Autopilot allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122819 | 7.8 | 2026-12-08 | Improper link resolution before file access ('link following') in Servicing Stack Updates allows an authorized attacker  |
| CVE-2026-122820 | 7.0 | 2026-12-08 | Use after free in Windows Autopilot allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122821 | 7.8 | 2026-12-08 | Integer underflow (wrap or wraparound) in Windows NTFS allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122823 | 7.0 | 2026-12-08 | Use after free in Windows Autopilot allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122825 | 7.5 | 2026-12-08 | Allocation of resources without limits or throttling in Windows HTTP Protocol Stack allows an unauthorized attacker to d |
| CVE-2026-122829 | 7.8 | 2026-12-08 | Use after free in Windows Autopilot allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122837 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122839 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Microsoft Graphics Component allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122840 | 7.0 | 2026-12-08 | Use after free in Windows Win32K allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122842 | 7.8 | 2026-12-08 | Untrusted pointer dereference in Windows Autopilot allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122843 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Remote Procedure Call allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122845 | 7.0 | 2026-12-08 | Time-of-check time-of-use (toctou) race condition in Servicing Stack Updates allows an authorized attacker to elevate pr |
| CVE-2026-122846 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows User Manager Serv |
| CVE-2026-122849 | 7.8 | 2026-12-08 | Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122851 | 9.8 | 2026-12-08 | Heap-based buffer overflow in Windows DNS allows an unauthorized attacker to elevate privileges over a network. |
| CVE-2026-122853 | 7.8 | 2026-12-08 | Untrusted pointer dereference in Windows exFAT File System allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122854 | 7.0 | 2026-12-08 | Use after free in Windows Autopilot allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122855 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Microsoft Bluetooth Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122857 | 7.5 | 2026-12-08 | Use after free in Windows DHCP Server allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122858 | 7.8 | 2026-12-08 | Stack-based buffer overflow in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122874 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122878 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122879 | 8.1 | 2026-12-08 | Out-of-bounds read in Windows DNS allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122883 | 7.5 | 2026-12-08 | Out-of-bounds read in Windows DNS allows an unauthorized attacker to disclose information over a network. |
| CVE-2026-122891 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Update Stack allo |
| CVE-2026-122894 | 7.0 | 2026-12-08 | Use after free in Application Virtualization allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122897 | 7.0 | 2026-12-08 | Integer overflow or wraparound in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122898 | 7.8 | 2026-12-08 | Off-by-one error in Application Information Services allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122899 | 8.8 | 2026-12-08 | Untrusted pointer dereference in Microsoft Windows Search Component allows an unauthorized attacker to execute code over |
| CVE-2026-122903 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows EAPHost Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122905 | 7.1 | 2026-12-08 | Missing authorization in Microsoft Office SharePoint allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-122906 | 7.5 | 2026-12-08 | Out-of-bounds read in Windows EAP-TTLS allows an unauthorized attacker to elevate privileges over a network. |
| CVE-2026-122907 | 8.8 | 2026-12-08 | Untrusted pointer dereference in Windows Shell allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122908 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Fast FAT Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122910 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122916 | 7.0 | 2026-12-08 | Untrusted pointer dereference in Windows Narrator allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122917 | 8.1 | 2026-12-08 | Use after free in Windows DHCP Server allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122920 | 7.8 | 2026-12-08 | Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122926 | 7.0 | 2026-12-08 | Improper restriction of communication channel to intended endpoints in Windows Mobile Device Management allows an author |
| CVE-2026-122929 | 7.3 | 2026-12-08 | Improper restriction of communication channel to intended endpoints in Windows Routing and Remote Access Service (RRAS)  |
| CVE-2026-122936 | 7.0 | 2026-12-08 | Access of resource using incompatible type ('type confusion') in Windows COM+ Event System Service allows an authorized  |
| CVE-2026-122937 | 7.8 | 2026-12-08 | Relative path traversal in Windows Encrypting File System (EFS) allows an authorized attacker to elevate privileges loca |
| CVE-2026-122940 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122941 | 8.1 | 2026-12-08 | Use after free in Windows DNS allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122942 | 7.0 | 2026-12-08 | Weak authentication in Push Message Routing Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122943 | 7.8 | 2026-12-08 | Improper restriction of communication channel to intended endpoints in Windows Storage Management Provider allows an aut |
| CVE-2026-122945 | 8.8 | 2026-12-08 | Double free in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122947 | 7.8 | 2026-12-08 | Use after free in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122949 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122951 | 7.0 | 2026-12-08 | Use after free in Windows exFAT File System allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122953 | 7.0 | 2026-12-08 | Out-of-bounds read in Application Virtualization allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122970 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122972 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122973 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows AppX Deployment Service allows an authorized attacker to elevate privileges locall |
| CVE-2026-122975 | 8.1 | 2026-12-08 | Null pointer dereference in Windows DNS allows an unauthorized attacker to execute code over a network. |
| CVE-2026-122978 | 7.2 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-122981 | 7.5 | 2026-12-08 | Deserialization of untrusted data in Microsoft Office SharePoint allows an authorized attacker to execute code over a ne |
| CVE-2026-123399 | 7.0 | 2026-12-08 | Use after free in Windows Diagnostic Policy Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124080 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Windows SNMP Service allows an authorized attacker to execute code over a network. |
| CVE-2026-124081 | 7.2 | 2026-12-08 | Buffer over-read in Windows DHCP Server allows an authorized attacker to execute code over a network. |
| CVE-2026-124083 | 7.0 | 2026-12-08 | Use after free in Windows Network Connection Broker allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124085 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Windows SNMP Service allows an authorized attacker to execute code over a network. |
| CVE-2026-124086 | 7.0 | 2026-12-08 | Untrusted pointer dereference in Windows Cloud Files Mini Filter Driver allows an authorized attacker to elevate privile |
| CVE-2026-124088 | 7.0 | 2026-12-08 | Use after free in Windows TCP/IP allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124090 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Camera Frame Server allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124095 | 8.8 | 2026-12-08 | Improper access control in Windows DNS allows an authorized attacker to perform spoofing over a network. |
| CVE-2026-124096 | 8.1 | 2026-12-08 | Heap-based buffer overflow in Microsoft Windows Search Component allows an unauthorized attacker to execute code over a  |
| CVE-2026-124100 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows SNMP Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124101 | 8.8 | 2026-12-08 | Deserialization of untrusted data in Microsoft Office SharePoint allows an authorized attacker to execute code over a ne |
| CVE-2026-124103 | 7.0 | 2026-12-08 | Use after free in Windows Network Setup Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124107 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Camera Frame Server allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124109 | 7.0 | 2026-12-08 | Stack-based buffer overflow in Windows Local Security Authority (LSA) allows an authorized attacker to elevate privilege |
| CVE-2026-124110 | 7.0 | 2026-12-08 | Use after free in Windows Diagnostic Policy Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124111 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Application Virtualization allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124117 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Application Virtualization allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124118 | 7.0 | 2026-12-08 | Double free in Windows Diagnostic Policy Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124119 | 7.8 | 2026-12-08 | Out-of-bounds read in Microsoft Windows Search Component allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124120 | 7.5 | 2026-12-08 | Use after free in Windows Event Logging Service allows an unauthorized attacker to elevate privileges over a network. |
| CVE-2026-124124 | 7.8 | 2026-12-08 | Access of resource using incompatible type ('type confusion') in Windows Frame Server Network Camera Source allows an au |
| CVE-2026-124127 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Connected Devices Platform Service allows an authorized attacker to elevate privil |
| CVE-2026-124128 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Application Virtualization allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124129 | 7.8 | 2026-12-08 | Integer overflow or wraparound in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124137 | 8.1 | 2026-12-08 | Use after free in Windows Deployment Services allows an unauthorized attacker to execute code over a network. |
| CVE-2026-124139 | 8.8 | 2026-12-08 | Stack-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-124154 | 7.8 | 2026-12-08 | Improper restriction of communication channel to intended endpoints in Windows Device Query Broker allows an authorized  |
| CVE-2026-124157 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Windows BitLocker allows an unauthorized attacker to execute code over a network. |
| CVE-2026-124162 | 7.5 | 2026-12-08 | Inconsistent interpretation of http requests ('http request/response smuggling') in Windows HTTP Protocol Stack allows a |
| CVE-2026-124169 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Sensor Data Servi |
| CVE-2026-124186 | 7.0 | 2026-12-08 | Improper restriction of communication channel to intended endpoints in Windows Performance Logs and Alerts Service allow |
| CVE-2026-124189 | 8.8 | 2026-12-08 | Missing authorization in Windows Web Account Manager allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124193 | 7.0 | 2026-12-08 | Use after free in Windows Task Scheduler allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124197 | 7.0 | 2026-12-08 | Double free in Windows Secure Socket Tunneling Protocol (SSTP) allows an authorized attacker to elevate privileges local |
| CVE-2026-124202 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Fast FAT Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-124203 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Management Instrumentation allows an authorized attacker to elevate privileges loc |
| CVE-2026-124208 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-124232 | 8.8 | 2026-12-08 | Improper control of generation of code ('code injection') in Microsoft Office SharePoint allows an authorized attacker t |
| CVE-2026-124234 | 8.8 | 2026-12-08 | Heap-based buffer overflow in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-124237 | 8.8 | 2026-12-08 | Out-of-bounds write in SQL Server allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-124238 | 7.2 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-124240 | 8.8 | 2026-12-08 | Use after free in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-124241 | 7.1 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-124242 | 8.8 | 2026-12-08 | Missing authentication for critical function in SQL Server allows an authorized attacker to elevate privileges over a ne |
| CVE-2026-124243 | 7.5 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-124246 | 7.1 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-124247 | 7.2 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-125133 | 7.5 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in Microsoft Office SharePoint allo |
| CVE-2026-125141 | 7.0 | 2026-12-08 | Time-of-check time-of-use (toctou) race condition in Windows Graphics Kernel allows an authorized attacker to elevate pr |
| CVE-2026-125145 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Windows Media Foundation allows an unauthorized attacker to execute code over a  |
| CVE-2026-125152 | 7.8 | 2026-12-08 | Use after free in Windows CoreShell allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125153 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-125156 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-125458 | 7.0 | 2026-12-08 | Use after free in Windows NetBIOS allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125464 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Windows Performance Counters allows an unauthorized attacker to execute code over a networ |
| CVE-2026-125471 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Management Instrumentation allows an authorized attacker to elevate privileges loc |
| CVE-2026-125473 | 7.8 | 2026-12-08 | Untrusted pointer dereference in Microsoft Windows Search Component allows an authorized attacker to elevate privileges  |
| CVE-2026-125475 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Windows Link Layer Topology Discovery Protocol allows an unauthorized attacker to execute  |
| CVE-2026-125478 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Color Management allows an unauthorized attacker to execute code locally. |
| CVE-2026-125480 | 7.0 | 2026-12-08 | Use after free in Windows Isolation Session Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125483 | 7.8 | 2026-12-08 | Access of resource using incompatible type ('type confusion') in Windows Management Instrumentation allows an authorized |
| CVE-2026-125486 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Internet Messaging API allows an authorized attacker to execute code locally. |
| CVE-2026-125488 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Windows Media Foundation allows an unauthorized attacker to execute code over a  |
| CVE-2026-125492 | 7.8 | 2026-12-08 | Out-of-bounds read in Windows NetBIOS allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125494 | 7.8 | 2026-12-08 | Out-of-bounds write in Windows AppX Deployment Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125495 | 7.0 | 2026-12-08 | Stack-based buffer overflow in Windows Group Policy Preference Client allows an authorized attacker to elevate privilege |
| CVE-2026-125497 | 7.8 | 2026-12-08 | Use after free in Microsoft Windows Codecs Library allows an unauthorized attacker to execute code locally. |
| CVE-2026-125499 | 7.8 | 2026-12-08 | Numeric truncation error in Windows Imaging Component allows an authorized attacker to execute code locally. |
| CVE-2026-125502 | 7.8 | 2026-12-08 | Double free in Application Information Services allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125505 | 7.0 | 2026-12-08 | Null pointer dereference in Microsoft Windows Search Component allows an authorized attacker to execute code locally. |
| CVE-2026-125513 | 7.8 | 2026-12-08 | Access of resource using incompatible type ('type confusion') in Windows Management Instrumentation allows an authorized |
| CVE-2026-125516 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows COM allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125524 | 7.8 | 2026-12-08 | Improper link resolution before file access ('link following') in Microsoft OneDrive allows an authorized attacker to el |
| CVE-2026-125526 | 7.0 | 2026-12-08 | Improper link resolution before file access ('link following') in Windows Shell allows an authorized attacker to elevate |
| CVE-2026-125527 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Win32K allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125529 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Management Instrumentation allows an authorized attacker to elevate privileges loc |
| CVE-2026-125530 | 7.0 | 2026-12-08 | Use after free in Desktop Window Manager allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125532 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows User Manager Serv |
| CVE-2026-125534 | 7.0 | 2026-12-08 | Use after free in Windows NetBIOS allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125539 | 7.0 | 2026-12-08 | Use of uninitialized resource in Windows Cloud Files Mini Filter Driver allows an authorized attacker to elevate privile |
| CVE-2026-125541 | 7.0 | 2026-12-08 | Use after free in Windows NetBIOS allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125546 | 7.8 | 2026-12-08 | Integer underflow (wrap or wraparound) in Microsoft User Experience Virtualization (UE-V) allows an authorized attacker  |
| CVE-2026-125547 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Management Instrumentation allows an authorized attacker to elevate privileges loc |
| CVE-2026-125548 | 8.1 | 2026-12-08 | Use after free in Windows Point of Service allows an unauthorized attacker to execute code over a network. |
| CVE-2026-125550 | 7.0 | 2026-12-08 | Use after free in Windows NetBIOS allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125553 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows NTFS allows an authorized attacker to execute code locally. |
| CVE-2026-125554 | 8.1 | 2026-12-08 | Heap-based buffer overflow in Windows NetBIOS allows an unauthorized attacker to execute code over a network. |
| CVE-2026-125555 | 8.8 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-125557 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Installer allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125558 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Windows PowerShell allows an unauthorized attacker to execute code over a network. |
| CVE-2026-125561 | 7.8 | 2026-12-08 | Out-of-bounds read in Windows Universal Disk Format File System Driver (UDFS) allows an authorized attacker to elevate p |
| CVE-2026-125562 | 7.8 | 2026-12-08 | Weak authentication in Windows Diagnostic Execution Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125567 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Windows PowerShell allows an unauthorized attacker to execute code over a network. |
| CVE-2026-125568 | 8.6 | 2026-12-08 | Uncontrolled recursion in Microsoft Defender for Identity allows an unauthorized attacker to deny service over a network |
| CVE-2026-125570 | 9.8 | 2026-12-08 | Stack-based buffer overflow in OpenSSH for Windows allows an unauthorized attacker to execute code over a network. |
| CVE-2026-125579 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Event Logging Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125581 | 7.0 | 2026-12-08 | Use after free in Windows Fast FAT Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125583 | 7.8 | 2026-12-08 | Double free in Windows Management Instrumentation allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125586 | 7.0 | 2026-12-08 | Double free in Windows CNG Key Isolation Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125587 | 7.0 | 2026-12-08 | Use after free in Windows Connected User Experiences and Telemetry allows an authorized attacker to elevate privileges l |
| CVE-2026-125590 | 7.8 | 2026-12-08 | Uncontrolled search path element in Azure CLI allows an unauthorized attacker to execute code locally. |
| CVE-2026-125593 | 7.5 | 2026-12-08 | Integer overflow or wraparound in Windows Management Instrumentation allows an unauthorized attacker to execute code ove |
| CVE-2026-125595 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Shell allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125596 | 7.0 | 2026-12-08 | Use after free in Windows Wi-Fi Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125597 | 7.0 | 2026-12-08 | Use after free in Windows Network Connectivity Assistant Service allows an authorized attacker to elevate privileges loc |
| CVE-2026-125600 | 7.5 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows TCP/IP allows an  |
| CVE-2026-125601 | 7.5 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125602 | 8.1 | 2026-12-08 | Remote Code Execution in Windows Routing and Remote Access Service (RRAS) allows attacker to gain an unauthorized access |
| CVE-2026-125604 | 7.5 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in DNS Server allows an auth |
| CVE-2026-125605 | 7.5 | 2026-12-08 | Off-by-one error in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-125608 | 7.8 | 2026-12-08 | Out-of-bounds write in Windows Graphics Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125609 | 7.2 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-125610 | 7.5 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-125611 | 7.0 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-126507 | 7.5 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Hyper-V allows an |
| CVE-2026-126509 | 7.0 | 2026-12-08 | Use after free in Windows Update Stack allows an authorized attacker to elevate privileges locally. |
| CVE-2026-126511 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Workstation Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-126514 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Update Stack allo |
| CVE-2026-126515 | 8.8 | 2026-12-08 | Use after free in Windows Imaging Component allows an unauthorized attacker to execute code over a network. |
| CVE-2026-126516 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Graphics Component allows an unauthorized attacker to execute code over a networ |
| CVE-2026-126517 | 7.5 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-126520 | 7.5 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-126521 | 7.8 | 2026-12-08 | Uncontrolled search path element in Azure Arc SQL Server allows an authorized attacker to elevate privileges locally. |
| CVE-2026-126522 | 7.8 | 2026-12-08 | Improper neutralization of argument delimiters in a command ('argument injection') in Azure CLI allows an unauthorized a |
| CVE-2026-126528 | 8.8 | 2026-12-08 | Improper control of generation of code ('code injection') in Microsoft Office SharePoint allows an authorized attacker t |
| CVE-2026-126530 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Smart Card allows an authorized attacker to execute code locally. |
| CVE-2026-126532 | 7.0 | 2026-12-08 | Null pointer dereference in Windows Overlay Filter allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127931 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows MIDI Service Modu |
| CVE-2026-127936 | 7.8 | 2026-12-08 | Untrusted pointer dereference in Windows NTFS allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127939 | 7.0 | 2026-12-08 | Release of invalid pointer or reference in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127949 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Fax Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127951 | 7.8 | 2026-12-08 | Improper authorization in Windows Process State Manager allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127953 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows iSCSI allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127954 | 7.8 | 2026-12-08 | Untrusted pointer dereference in Windows NTFS allows an unauthorized attacker to elevate privileges locally. |
| CVE-2026-127956 | 7.8 | 2026-12-08 | Use after free in Windows TCP/IP allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127961 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Windows SMB Client allows an unauthorized attacker to elevate privileges over a network. |
| CVE-2026-127962 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Kernel allows an  |
| CVE-2026-127963 | 7.4 | 2026-12-08 | Out-of-bounds write in Windows Failover Cluster allows an authorized attacker to elevate privileges over an adjacent net |
| CVE-2026-127966 | 7.0 | 2026-12-08 | Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127968 | 7.8 | 2026-12-08 | Use after free in Windows Routing and Remote Access Service (RRAS) allows an authorized attacker to elevate privileges l |
| CVE-2026-127971 | 7.0 | 2026-12-08 | Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127972 | 7.0 | 2026-12-08 | Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127976 | 7.0 | 2026-12-08 | Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127980 | 7.1 | 2026-12-08 | Heap-based buffer overflow in Windows NFC Class Extension allows an authorized attacker to elevate privileges over an ad |
| CVE-2026-127983 | 7.0 | 2026-12-08 | Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127984 | 8.8 | 2026-12-08 | Access of resource using incompatible type ('type confusion') in Windows Remote Desktop Services allows an authorized at |
| CVE-2026-127986 | 7.8 | 2026-12-08 | Incorrect type conversion or cast in Windows Management Instrumentation allows an authorized attacker to elevate privile |
| CVE-2026-127990 | 7.0 | 2026-12-08 | Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127991 | 7.0 | 2026-12-08 | Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127992 | 7.0 | 2026-12-08 | Out-of-bounds write in Windows Fax and Scan Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127993 | 7.8 | 2026-12-08 | Use after free in Internet Explorer allows an authorized attacker to elevate privileges locally. |
| CVE-2026-127997 | 7.0 | 2026-12-08 | Double free in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128000 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Kernel allows an  |
| CVE-2026-128005 | 8.1 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Network File Syst |
| CVE-2026-128008 | 8.1 | 2026-12-08 | Out-of-bounds read in Windows Internet Information Services allows an unauthorized attacker to execute code over a netwo |
| CVE-2026-128142 | 8.1 | 2026-12-08 | Heap-based buffer overflow in Windows Internet Information Services allows an unauthorized attacker to execute code over |
| CVE-2026-128145 | 7.5 | 2026-12-08 | Inefficient algorithmic complexity in .NET allows an unauthorized attacker to deny service over a network. |
| CVE-2026-128149 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Windows Storage Spaces Controller allows an unauthorized attacker to execute code over a n |
| CVE-2026-128151 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Telephony Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128153 | 7.8 | 2026-12-08 | Out-of-bounds read in Windows Projected File System allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128155 | 7.0 | 2026-12-08 | Use of uninitialized resource in Windows Routing and Remote Access Service (RRAS) allows an authorized attacker to eleva |
| CVE-2026-128160 | 8.0 | 2026-12-08 | Incorrect authorization in Windows Remote Assistance allows an authorized attacker to bypass a security feature over a n |
| CVE-2026-128163 | 7.0 | 2026-12-08 | Time-of-check time-of-use (toctou) race condition in Windows Encrypting File System (EFS) allows an authorized attacker  |
| CVE-2026-128164 | 7.1 | 2026-12-08 | Incorrect authorization in Windows Remote Assistance allows an authorized attacker to bypass a security feature over a n |
| CVE-2026-128168 | 7.8 | 2026-12-08 | Out-of-bounds read in Windows Configuration Manager allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128170 | 8.1 | 2026-12-08 | Heap-based buffer overflow in Windows Internet Information Services allows an unauthorized attacker to execute code over |
| CVE-2026-128171 | 7.8 | 2026-12-08 | Use after free in Windows Cloud Files Mini Filter Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128173 | 9.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Exchange Online allows an unauthorized attacker to execute code over a network. |
| CVE-2026-128180 | 7.0 | 2026-12-08 | Use after free in Windows Maps allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128183 | 7.5 | 2026-12-08 | Improper authorization in Windows IIS allows an authorized attacker to perform tampering over a network. |
| CVE-2026-128185 | 7.8 | 2026-12-08 | Access of resource using incompatible type ('type confusion') in Windows Universal Disk Format File System Driver (UDFS) |
| CVE-2026-128243 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Biometric Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128247 | 7.0 | 2026-12-08 | Integer overflow or wraparound in Windows Storage Spaces Controller allows an authorized attacker to elevate privileges  |
| CVE-2026-128248 | 7.0 | 2026-12-08 | Use after free in Windows Storage Management Provider allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128254 | 7.2 | 2026-12-08 | Out-of-bounds read in Windows Internet Information Services allows an authorized attacker to elevate privileges over a n |
| CVE-2026-128256 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Kernel Transaction Manager allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128268 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Distributed File System (DFS) allows an authorized attacker to elevate privileges  |
| CVE-2026-128272 | 7.5 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128276 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Servicing Stack Updates allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128280 | 7.2 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128282 | 7.7 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-128283 | 8.8 | 2026-12-08 | Integer overflow or wraparound in Microsoft Graphics Component allows an unauthorized attacker to execute code over a ne |
| CVE-2026-128284 | 7.0 | 2026-12-08 | Stack-based buffer overflow in Windows Resource Manager allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128287 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows SymCrypt allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128290 | 8.0 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-128292 | 7.0 | 2026-12-08 | Use after free in Kernel Transaction Manager allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128303 | 7.0 | 2026-12-08 | Time-of-check time-of-use (toctou) race condition in Windows Common Log File System Driver allows an authorized attacker |
| CVE-2026-128304 | 8.1 | 2026-12-08 | Heap-based buffer overflow in Windows Fax and Scan Service allows an unauthorized attacker to execute code over a networ |
| CVE-2026-128307 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Distributed File System (DFS) allows an authorized attacker to elevate privileges  |
| CVE-2026-128311 | 7.8 | 2026-12-08 | Heap-based buffer overflow in BranchCache allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128314 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Failover Cluster allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128315 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Failover Cluster allows an authorized attacker to elevate privileges locally. |
| CVE-2026-128319 | 7.0 | 2026-12-08 | Improper restriction of communication channel to intended endpoints in Windows Failover Cluster allows an authorized att |
| CVE-2026-129191 | 7.5 | 2026-12-08 | Use after free in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-129192 | 8.1 | 2026-12-08 | Heap-based buffer overflow in Line Printer Daemon Service (LPD) allows an unauthorized attacker to execute code over a n |
| CVE-2026-129193 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Console Window Host allows an authorized attacker to elevate privileges locally. |
| CVE-2026-129194 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Mobile Broadband allows an authorized attacker to elevate privileges locally. |
| CVE-2026-129196 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Remote Desktop Client allows an unauthorized attacker to execute code over a network. |
| CVE-2026-129197 | 7.5 | 2026-12-08 | No cwe for this issue in Windows Hyper-V allows an authorized attacker to execute code locally. |
| CVE-2026-129198 | 7.5 | 2026-12-08 | Use after free in Windows Connected User Experiences and Telemetry allows an authorized attacker to elevate privileges l |
| CVE-2026-129199 | 7.5 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-129200 | 8.8 | 2026-12-08 | Untrusted pointer dereference in Windows CNG Key Isolation Service allows an authorized attacker to elevate privileges l |
| CVE-2026-129203 | 8.8 | 2026-12-08 | Deserialization of untrusted data in Microsoft Office SharePoint allows an authorized attacker to execute code over a ne |
| CVE-2026-129204 | 8.8 | 2026-12-08 | Deserialization of untrusted data in Microsoft Office SharePoint allows an authorized attacker to elevate privileges ove |
| CVE-2026-129205 | 8.8 | 2026-12-08 | Double free in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-129207 | 8.8 | 2026-12-08 | Stack-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-129208 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-129209 | 8.8 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-129210 | 8.8 | 2026-12-08 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-129212 | 8.8 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-129213 | 8.1 | 2026-12-08 | Out-of-bounds read in Microsoft Office Visio allows an unauthorized attacker to execute code over a network. |
| CVE-2026-129214 | 8.8 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-129216 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130095 | 9.8 | 2026-12-08 | Use after free in Microsoft Office Visio allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130096 | 7.5 | 2026-12-08 | Stack-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130097 | 8.8 | 2026-12-08 | Stack-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130098 | 9.8 | 2026-12-08 | Use after free in Microsoft Office Visio allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130100 | 7.5 | 2026-12-08 | Exposure of sensitive information to an unauthorized actor in Microsoft Office Outlook allows an unauthorized attacker t |
| CVE-2026-130101 | 8.8 | 2026-12-08 | Stack-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130102 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130103 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130104 | 7.5 | 2026-12-08 | Use after free in Microsoft Office OneNote allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130105 | 8.8 | 2026-12-08 | Use after free in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130106 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130107 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130108 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130109 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office PowerPoint allows an unauthorized attacker to execute code over a network |
| CVE-2026-130110 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130112 | 7.5 | 2026-12-08 | Incorrect conversion between numeric types in Microsoft Office allows an unauthorized attacker to execute code over a ne |
| CVE-2026-130113 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130116 | 8.8 | 2026-12-08 | Stack-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130117 | 8.8 | 2026-12-08 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130119 | 8.8 | 2026-12-08 | Release of invalid pointer or reference in Microsoft Office Excel allows an unauthorized attacker to execute code over a |
| CVE-2026-130120 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Access allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130122 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130123 | 8.8 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130124 | 8.8 | 2026-12-08 | Stack-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130125 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130127 | 8.8 | 2026-12-08 | Untrusted pointer dereference in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130128 | 8.8 | 2026-12-08 | Stack-based buffer overflow in Microsoft Office Access allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130129 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130130 | 8.8 | 2026-12-08 | Stack-based buffer overflow in Microsoft Office Access allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130133 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office PowerPoint allows an unauthorized attacker to execute code over a network |
| CVE-2026-130134 | 9.8 | 2026-12-08 | Incorrect type conversion or cast in Microsoft Office Visio allows an unauthorized attacker to execute code over a netwo |
| CVE-2026-130135 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130136 | 7.5 | 2026-12-08 | Use after free in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130137 | 8.8 | 2026-12-08 | Untrusted pointer dereference in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130140 | 8.8 | 2026-12-08 | Use after free in Microsoft Office allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130141 | 7.3 | 2026-12-08 | Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Office SharePoint allo |
| CVE-2026-130142 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130143 | 7.5 | 2026-12-08 | Use after free in Microsoft Office PowerPoint allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130145 | 8.8 | 2026-12-08 | Double free in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130146 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130147 | 7.5 | 2026-12-08 | Deserialization of untrusted data in Microsoft Office SharePoint allows an authorized attacker to execute code over a ne |
| CVE-2026-130181 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130183 | 8.8 | 2026-12-08 | Null pointer dereference in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130185 | 7.5 | 2026-12-08 | Release of invalid pointer or reference in Microsoft Office Excel allows an unauthorized attacker to execute code over a |
| CVE-2026-130186 | 7.5 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130187 | 7.5 | 2026-12-08 | Double free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130188 | 7.5 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130189 | 8.8 | 2026-12-08 | Use after free in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130191 | 7.3 | 2026-12-08 | Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Office SharePoint allo |
| CVE-2026-130193 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130194 | 7.5 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130195 | 8.8 | 2026-12-08 | Incorrect authorization in Microsoft Office SharePoint allows an authorized attacker to elevate privileges over a networ |
| CVE-2026-130196 | 9.8 | 2026-12-08 | Deserialization of untrusted data in Microsoft Office SharePoint allows an unauthorized attacker to execute code over a  |
| CVE-2026-130197 | 8.8 | 2026-12-08 | Missing authorization in Microsoft Office SharePoint allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-130198 | 8.8 | 2026-12-08 | Untrusted pointer dereference in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130199 | 7.5 | 2026-12-08 | Improper access control in Microsoft Office SharePoint allows an authorized attacker to elevate privileges over a networ |
| CVE-2026-130201 | 7.3 | 2026-12-08 | Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Office SharePoint allo |
| CVE-2026-130202 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130204 | 8.8 | 2026-12-08 | Null pointer dereference in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130205 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130207 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130209 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130210 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130213 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130214 | 7.5 | 2026-12-08 | Double free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130215 | 8.8 | 2026-12-08 | Use of uninitialized resource in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130216 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130217 | 7.8 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code locally. |
| CVE-2026-130218 | 7.5 | 2026-12-08 | Out-of-bounds read in Microsoft Office Visio allows an unauthorized attacker to disclose information over a network. |
| CVE-2026-130219 | 8.8 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130220 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130222 | 8.8 | 2026-12-08 | Use after free in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130223 | 8.8 | 2026-12-08 | Incorrect privilege assignment in Azure DevOps Server allows an authorized attacker to elevate privileges over a network |
| CVE-2026-130224 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code locally. |
| CVE-2026-130225 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130227 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130228 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office PowerPoint allows an unauthorized attacker to execute code over a network |
| CVE-2026-130229 | 8.8 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130230 | 7.5 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130231 | 7.8 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code locally. |
| CVE-2026-130232 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130237 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office PowerPoint allows an unauthorized attacker to execute code over a network |
| CVE-2026-130238 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130239 | 8.8 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130240 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130241 | 7.0 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code locally. |
| CVE-2026-130244 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130245 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130246 | 8.8 | 2026-12-08 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130248 | 8.8 | 2026-12-08 | Double free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130249 | 8.8 | 2026-12-08 | Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130250 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130251 | 8.8 | 2026-12-08 | Double free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130252 | 8.8 | 2026-12-08 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130253 | 7.5 | 2026-12-08 | Integer overflow or wraparound in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130254 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130255 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130256 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130257 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130258 | 7.5 | 2026-12-08 | Numeric truncation error in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130259 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130260 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130261 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130262 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130265 | 8.8 | 2026-12-08 | Stack-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130266 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130267 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130268 | 8.8 | 2026-12-08 | Access of resource using incompatible type ('type confusion') in Microsoft Office Excel allows an unauthorized attacker  |
| CVE-2026-130269 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130270 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130271 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130272 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130273 | 8.1 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130274 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130275 | 8.8 | 2026-12-08 | Stack-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130277 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130278 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130279 | 8.8 | 2026-12-08 | Use after free in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130280 | 7.5 | 2026-12-08 | Integer overflow or wraparound in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130281 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130284 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130285 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130286 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130287 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130288 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130289 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130291 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130293 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130297 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Windows TCP/IP allows an authorized attacker to execute code locally. |
| CVE-2026-130298 | 7.6 | 2026-12-08 | Use after free in Windows Network Address Translation (NAT) allows an authorized attacker to elevate privileges over an  |
| CVE-2026-130314 | 8.8 | 2026-12-08 | Use of uninitialized resource in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-130316 | 7.8 | 2026-12-08 | Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to execute code locally. |
| CVE-2026-130532 | 7.8 | 2026-12-08 | InCopy is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context  |
| CVE-2026-130533 | 7.8 | 2026-12-08 | InCopy is affected by an out-of-bounds write vulnerability that could result in arbitrary code execution in the context  |
| CVE-2026-131659 | 7.8 | 2026-12-08 | Use after free in Microsoft Office Word allows an unauthorized attacker to execute code locally. |
| CVE-2026-131660 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Publisher allows an unauthorized attacker to execute code locally. |
| CVE-2026-131661 | 8.8 | 2026-12-08 | Integer underflow (wrap or wraparound) in Microsoft Office Excel allows an unauthorized attacker to execute code over a  |
| CVE-2026-131662 | 8.8 | 2026-12-08 | Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-131664 | 9.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Exchange Online allows an unauthorized attacker to execute code over a network. |
| CVE-2026-131669 | 7.8 | 2026-12-08 | Improper authorization in M365 Copilot allows an authorized attacker to elevate privileges locally. |
| CVE-2026-131670 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Windows Graphics Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-131672 | 7.0 | 2026-12-08 | Use after free in Windows Resilient File System (ReFS) Deduplication Service allows an authorized attacker to elevate pr |
| CVE-2026-131673 | 7.0 | 2026-12-08 | Use after free in Quality Windows Audio/Video Experience (QWAVE) service allows an authorized attacker to elevate privil |
| CVE-2026-131676 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Windows Remote Desktop Services allows an authorized attacker to elevate privileges locall |
| CVE-2026-131679 | 7.8 | 2026-12-08 | Improper access control in Windows Print Spooler Components allows an authorized attacker to elevate privileges locally. |
| CVE-2026-131681 | 7.0 | 2026-12-08 | Use after free in Quality Windows Audio/Video Experience (QWAVE) service allows an authorized attacker to elevate privil |
| CVE-2026-131683 | 7.8 | 2026-12-08 | Use after free in Windows Print Spooler Components allows an authorized attacker to elevate privileges locally. |
| CVE-2026-132563 | 7.0 | 2026-12-08 | Use after free in Windows Quality of Service (QoS) Packet Scheduler allows an authorized attacker to elevate privileges  |
| CVE-2026-132564 | 7.1 | 2026-12-08 | Out-of-bounds write in Windows EAP-TTLS allows an unauthorized attacker to execute code over an adjacent network. |
| CVE-2026-132565 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Wi-Fi Direct Serv |
| CVE-2026-132566 | 9.8 | 2026-12-08 | Out-of-bounds write in Windows Kerberos allows an unauthorized attacker to execute code over a network. |
| CVE-2026-132567 | 7.8 | 2026-12-08 | Uncontrolled search path element in Github Copilot allows an unauthorized attacker to execute code locally. |
| CVE-2026-132569 | 8.1 | 2026-12-08 | Heap-based buffer overflow in Microsoft Exchange Server allows an unauthorized attacker to execute code over a network. |
| CVE-2026-132572 | 8.1 | 2026-12-08 | Use after free in Microsoft Exchange Server allows an unauthorized attacker to execute code over a network. |
| CVE-2026-132573 | 9.3 | 2026-12-08 | Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Exchange Server allows |
| CVE-2026-132575 | 9.8 | 2026-12-08 | Use after free in Microsoft Exchange Server allows an unauthorized attacker to execute code over a network. |
| CVE-2026-132577 | 7.5 | 2026-12-08 | Allocation of resources without limits or throttling in Microsoft Exchange Server allows an unauthorized attacker to den |
| CVE-2026-132578 | 7.4 | 2026-12-08 | Improper certificate validation in Microsoft Exchange Server allows an unauthorized attacker to perform spoofing over a  |
| CVE-2026-132584 | 8.1 | 2026-12-08 | Unprotected alternate channel in Skype for Business allows an authorized attacker to perform spoofing over a network. |
| CVE-2026-132585 | 7.1 | 2026-12-08 | Authentication bypass by spoofing in Skype for Business allows an authorized attacker to perform spoofing over a network |
| CVE-2026-132586 | 7.5 | 2026-12-08 | Missing authorization in Skype for Business allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-132587 | 7.4 | 2026-12-08 | Improper verification of cryptographic signature in Skype for Business allows an unauthorized attacker to perform spoofi |
| CVE-2026-133277 | 7.5 | 2026-12-08 | Missing authentication for critical function in Skype for Business allows an unauthorized attacker to deny service over  |
| CVE-2026-133279 | 7.5 | 2026-12-08 | Function call with incorrectly specified argument value in Skype for Business allows an unauthorized attacker to disclos |
| CVE-2026-133280 | 7.2 | 2026-12-08 | Deserialization of untrusted data in Skype for Business allows an authorized attacker to execute code over a network. |
| CVE-2026-133284 | 7.4 | 2026-12-08 | Improper check for certificate revocation in .NET allows an unauthorized attacker to bypass a security feature over a ne |
| CVE-2026-133285 | 7.5 | 2026-12-08 | Improper handling of length parameter inconsistency in .NET allows an unauthorized attacker to deny service over a netwo |
| CVE-2026-133286 | 7.5 | 2026-12-08 | Inefficient algorithmic complexity in .NET allows an unauthorized attacker to deny service over a network. |
| CVE-2026-133289 | 7.5 | 2026-12-08 | Inefficient algorithmic complexity in ASP.NET Core allows an unauthorized attacker to deny service over a network. |
| CVE-2026-133290 | 7.5 | 2026-12-08 | Authentication bypass by spoofing in ASP.NET Core allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-133292 | 7.5 | 2026-12-08 | Inefficient algorithmic complexity in ASP.NET Core allows an unauthorized attacker to deny service over a network. |
| CVE-2026-133293 | 8.1 | 2026-12-08 | Use after free in .NET allows an unauthorized attacker to execute code over a network. |
| CVE-2026-133298 | 7.5 | 2026-12-08 | Allocation of resources without limits or throttling in ASP.NET Core allows an unauthorized attacker to deny service ove |
| CVE-2026-133373 | 8.8 | 2026-12-08 | Use after free in Microsoft Office allows an unauthorized attacker to execute code over a network. |
| CVE-2026-133375 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-133377 | 7.5 | 2026-12-08 | Incorrect authorization in SQL Server allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-133379 | 7.5 | 2026-12-08 | Improper privilege management in SQL Server allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-133380 | 8.8 | 2026-12-08 | Improper privilege management in SQL Server allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-133381 | 8.5 | 2026-12-08 | Heap-based buffer overflow in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-133382 | 8.0 | 2026-12-08 | Heap-based buffer overflow in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-133383 | 8.0 | 2026-12-08 | Heap-based buffer overflow in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-133384 | 8.8 | 2026-12-08 | Heap-based buffer overflow in SQL Server allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-133386 | 7.5 | 2026-12-08 | Heap-based buffer overflow in SQL Server allows an unauthorized attacker to execute code over a network. |
| CVE-2026-133387 | 7.5 | 2026-12-08 | Integer overflow or wraparound in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-133392 | 8.8 | 2026-12-08 | Integer overflow or wraparound in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-133394 | 7.5 | 2026-12-08 | Access of resource using incompatible type ('type confusion') in SQL Server allows an unauthorized attacker to deny serv |
| CVE-2026-134071 | 8.8 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-134076 | 8.8 | 2026-12-08 | Heap-based buffer overflow in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-134077 | 8.8 | 2026-12-08 | Heap-based buffer overflow in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-134078 | 7.1 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-134079 | 7.2 | 2026-12-08 | Heap-based buffer overflow in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-134081 | 8.8 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-134083 | 7.5 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in SQL Server allows an auth |
| CVE-2026-134091 | 7.0 | 2026-12-08 | Creation of temporary file in directory with insecure permissions in SQL Server allows an authorized attacker to elevate |
| CVE-2026-134093 | 7.5 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-134095 | 7.2 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-134096 | 8.8 | 2026-12-08 | Heap-based buffer overflow in SQL Server allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-134098 | 7.8 | 2026-12-08 | Use after free in Microsoft Office Click-To-Run allows an authorized attacker to elevate privileges locally. |
| CVE-2026-134100 | 8.8 | 2026-12-08 | Heap-based buffer overflow in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-134102 | 8.8 | 2026-12-08 | Heap-based buffer overflow in SQL Server allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-134103 | 8.8 | 2026-12-08 | Heap-based buffer overflow in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-134105 | 7.0 | 2026-12-08 | Deserialization of untrusted data in SQL Server allows an authorized attacker to elevate privileges locally. |
| CVE-2026-134107 | 7.5 | 2026-12-08 | Use after free in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-134108 | 7.7 | 2026-12-08 | Improper restriction of xml external entity reference ('xxe') in SQL Server allows an authorized attacker to disclose in |
| CVE-2026-134109 | 8.0 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-134110 | 7.1 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-134113 | 7.5 | 2026-12-08 | Use after free in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-134114 | 7.5 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-134115 | 8.8 | 2026-12-08 | Use after free in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-134121 | 8.8 | 2026-12-08 | Heap-based buffer overflow in SQL Server allows an authorized attacker to execute code over a network. |
| CVE-2026-134137 | 7.5 | 2026-12-08 | Access of resource using incompatible type ('type confusion') in SQL Server allows an unauthorized attacker to execute c |
| CVE-2026-134139 | 7.8 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-134140 | 7.2 | 2026-12-08 | Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized  |
| CVE-2026-134143 | 8.8 | 2026-12-08 | Deserialization of untrusted data in Microsoft Dynamics 365 (on-premises) allows an authorized attacker to execute code  |
| CVE-2026-134144 | 8.8 | 2026-12-08 | Deserialization of untrusted data in Microsoft Dynamics 365 (on-premises) allows an authorized attacker to execute code  |
| CVE-2026-134149 | 7.0 | 2026-12-08 | Use after free in Windows Server Gateway Health Monitoring Service allows an authorized attacker to elevate privileges l |
| CVE-2026-134152 | 7.0 | 2026-12-08 | Improper restriction of communication channel to intended endpoints in Windows Active Directory Lightweight Directory Se |
| CVE-2026-134158 | 7.8 | 2026-12-08 | Use after free in Windows Routing and Remote Access Service (RRAS) allows an authorized attacker to elevate privileges l |
| CVE-2026-134160 | 8.8 | 2026-12-08 | Use after free in Windows Storage Spaces Controller allows an unauthorized attacker to elevate privileges over a network |
| CVE-2026-135303 | 7.0 | 2026-12-08 | Use after free in Windows Universal Plug and Play (UPnP) Device Host allows an authorized attacker to elevate privileges |
| CVE-2026-135304 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows iSCSI allows an authorized attacker to elevate privileges locally. |
| CVE-2026-135305 | 7.8 | 2026-12-08 | Use after free in Windows Fax and Scan Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-135306 | 7.8 | 2026-12-08 | Access of resource using incompatible type ('type confusion') in Windows iSCSI allows an authorized attacker to elevate  |
| CVE-2026-135308 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-135309 | 7.5 | 2026-12-08 | Out-of-bounds read in Windows Fax and Scan Service allows an unauthorized attacker to deny service over a network. |
| CVE-2026-135313 | 7.5 | 2026-12-08 | Out-of-bounds read in Windows Message Queuing allows an unauthorized attacker to deny service over a network. |
| CVE-2026-135314 | 8.8 | 2026-12-08 | Untrusted pointer dereference in Windows Storage Spaces Controller allows an unauthorized attacker to execute code over  |
| CVE-2026-135315 | 7.8 | 2026-12-08 | Out-of-bounds read in Windows Storage Port Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-135321 | 7.0 | 2026-12-08 | Improper neutralization of special elements used in a command ('command injection') in Windows File Server Resource Mana |
| CVE-2026-135322 | 7.0 | 2026-12-08 | Use after free in Windows Routing and Remote Access Service (RRAS) allows an authorized attacker to elevate privileges l |
| CVE-2026-135326 | 7.8 | 2026-12-08 | Use after free in Windows Device Association Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-135327 | 7.8 | 2026-12-08 | Use after free in Windows Hyper-V allows an authorized attacker to elevate privileges locally. |
| CVE-2026-135332 | 9.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Defender allows an unauthorized attacker to execute code over a network. |
| CVE-2026-135336 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-135338 | 8.8 | 2026-12-08 | Access of resource using incompatible type ('type confusion') in Microsoft Office PowerPoint allows an unauthorized atta |
| CVE-2026-135342 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. |
| CVE-2026-135344 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-135347 | 7.8 | 2026-12-08 | Use after free in Windows PowerShell allows an unauthorized attacker to execute code locally. |
| CVE-2026-135349 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows Server Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-135351 | 7.5 | 2026-12-08 | Use after free in Universal Plug and Play (upnp.dll) allows an unauthorized attacker to execute code over an adjacent ne |
| CVE-2026-135352 | 9.8 | 2026-12-08 | Use after free in Microsoft QUIC allows an unauthorized attacker to execute code over a network. |
| CVE-2026-135353 | 9.8 | 2026-12-08 | Out-of-bounds write in Windows OLE allows an unauthorized attacker to execute code over a network. |
| CVE-2026-135354 | 8.8 | 2026-12-08 | Use after free in Windows Storage Spaces Controller allows an unauthorized attacker to elevate privileges over a network |
| CVE-2026-136270 | 7.8 | 2026-12-08 | The OUTPUT_CHARSET environment variable is not sanitized and is passed to AT_SECURE programs in the GNU C Library versio |
| CVE-2026-136557 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Windows EAPHost Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-136558 | 9.9 | 2026-12-08 | Incorrect authorization in Microsoft Azure Kubernetes Service allows an authorized attacker to elevate privileges over a |
| CVE-2026-136561 | 9.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office SharePoint allows an unauthorized attacker to execute code over a network |
| CVE-2026-136562 | 9.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office SharePoint allows an unauthorized attacker to execute code over a network |
| CVE-2026-136563 | 7.0 | 2026-12-08 | Use after free in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-136564 | 7.0 | 2026-12-08 | Use after free in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-136565 | 7.0 | 2026-12-08 | Use after free in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-136567 | 7.5 | 2026-12-08 | External control of file name or path in NuGet Client allows an unauthorized attacker to execute code over a network. |
| CVE-2026-136568 | 7.5 | 2026-12-08 | Inefficient algorithmic complexity in ASP.NET Core allows an unauthorized attacker to deny service over a network. |
| CVE-2026-136569 | 7.0 | 2026-12-08 | Use after free in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-136570 | 7.5 | 2026-12-08 | Allocation of resources without limits or throttling in .NET allows an unauthorized attacker to deny service over a netw |
| CVE-2026-136571 | 7.0 | 2026-12-08 | Use after free in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-136572 | 7.5 | 2026-12-08 | Allocation of resources without limits or throttling in ASP.NET Core allows an unauthorized attacker to deny service ove |
| CVE-2026-136573 | 7.0 | 2026-12-08 | Use after free in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-136574 | 7.0 | 2026-12-08 | Double free in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-136575 | 7.0 | 2026-12-08 | Time-of-check time-of-use (toctou) race condition in Visual Studio allows an authorized attacker to elevate privileges l |
| CVE-2026-136576 | 8.8 | 2026-12-08 | Absolute path traversal in Visual Studio allows an unauthorized attacker to execute code over a network. |
| CVE-2026-136577 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Visual Studio allows an a |
| CVE-2026-136578 | 7.0 | 2026-12-08 | Use after free in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-136579 | 7.0 | 2026-12-08 | Use after free in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-136580 | 7.5 | 2026-12-08 | Use after free in ASP.NET Core allows an unauthorized attacker to deny service over a network. |
| CVE-2026-136582 | 7.0 | 2026-12-08 | Improper access control in Windows Installer allows an authorized attacker to elevate privileges locally. |
| CVE-2026-137207 | 8.1 | 2026-12-08 | Use after free in Windows Distributed Transaction Coordinator allows an unauthorized attacker to execute code over a net |
| CVE-2026-137210 | 7.0 | 2026-12-08 | Use after free in Quality Windows Audio/Video Experience (QWAVE) service allows an authorized attacker to elevate privil |
| CVE-2026-137211 | 7.8 | 2026-12-08 | Stack-based buffer overflow in Windows Work Folder Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-137213 | 7.8 | 2026-12-08 | Double free in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-137217 | 7.8 | 2026-12-08 | Improper link resolution before file access ('link following') in Servicing Stack Updates allows an authorized attacker  |
| CVE-2026-137222 | 7.0 | 2026-12-08 | Use after free in Windows Network Diagnostics allows an authorized attacker to elevate privileges locally. |
| CVE-2026-137223 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Remote Access Con |
| CVE-2026-137225 | 7.0 | 2026-12-08 | Use after free in Windows Background Intelligent Transfer Service (BITS) allows an authorized attacker to elevate privil |
| CVE-2026-137226 | 7.8 | 2026-12-08 | Incorrect check of function return value in Windows Storage allows an authorized attacker to elevate privileges locally. |
| CVE-2026-137227 | 7.5 | 2026-12-08 | Use after free in Windows NVMe over Fabrics allows an unauthorized attacker to execute code over a network. |
| CVE-2026-139915 | 8.8 | 2026-12-08 | Integer overflow or wraparound in Microsoft Management Infrastructure allows an unauthorized attacker to execute code ov |
| CVE-2026-139917 | 7.4 | 2026-12-08 | Improper certificate validation in Microsoft Exchange Server allows an unauthorized attacker to elevate privileges over  |
| CVE-2026-139920 | 8.5 | 2026-12-08 | Server-side request forgery (ssrf) in Microsoft Teams SDK allows an authorized attacker to disclose information over a n |
| CVE-2026-139922 | 8.1 | 2026-12-08 | Use after free in Microsoft QUIC allows an unauthorized attacker to execute code over a network. |
| CVE-2026-139924 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-139925 | 8.8 | 2026-12-08 | Stack-based buffer overflow in Visual Studio allows an unauthorized attacker to execute code over a network. |
| CVE-2026-139926 | 7.8 | 2026-12-08 | Stack-based buffer overflow in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-139927 | 7.8 | 2026-12-08 | Stack-based buffer overflow in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-139929 | 7.8 | 2026-12-08 | Improper neutralization of special elements used in an os command ('os command injection') in Visual Studio Code allows  |
| CVE-2026-139930 | 7.0 | 2026-12-08 | Incorrect authorization in Visual Studio Code allows an unauthorized attacker to bypass a security feature locally. |
| CVE-2026-139931 | 8.8 | 2026-12-08 | Improper control of generation of code ('code injection') in Visual Studio Code allows an unauthorized attacker to execu |
| CVE-2026-139932 | 8.2 | 2026-12-08 | Incomplete comparison with missing factors in Visual Studio Code allows an unauthorized attacker to bypass a security fe |
| CVE-2026-141373 | 9.9 | 2026-12-08 | A flaw was found in Red Hat OpenShift's Operator Lifecycle Manager. The k8s.io/client-go metadata client used by the OLM |
| CVE-2026-141565 | 7.0 | 2026-12-08 | Double free in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-141566 | 7.0 | 2026-12-08 | Use after free in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-141567 | 7.0 | 2026-12-08 | Use after free in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-141568 | 7.0 | 2026-12-08 | Use after free in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-141569 | 7.0 | 2026-12-08 | Use after free in Visual Studio allows an authorized attacker to elevate privileges locally. |
| CVE-2026-141570 | 7.8 | 2026-12-08 | Use after free in Microsoft Office allows an authorized attacker to elevate privileges locally. |
| CVE-2026-141571 | 8.8 | 2026-12-08 | Deserialization of untrusted data in Microsoft Office SharePoint allows an authorized attacker to execute code over a ne |
| CVE-2026-141572 | 8.1 | 2026-12-08 | Authentication bypass using an alternate path or channel in Microsoft Office SharePoint allows an authorized attacker to |
| CVE-2026-141574 | 7.8 | 2026-12-08 | Use after free in Microsoft Office allows an authorized attacker to elevate privileges locally. |
| CVE-2026-141575 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Microsoft Graphics Component allows an authorized attacker to execute code locally. |
| CVE-2026-141576 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Graphics Component allows an authorized attacker to execute code locally. |
| CVE-2026-141577 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Graphics Component allows an authorized attacker to execute code locally. |
| CVE-2026-141578 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Graphics Component allows an authorized attacker to execute code locally. |
| CVE-2026-141579 | 7.0 | 2026-12-08 | Null pointer dereference in Microsoft Graphics Component allows an authorized attacker to execute code locally. |
| CVE-2026-141580 | 7.8 | 2026-12-08 | Untrusted pointer dereference in Microsoft Graphics Component allows an authorized attacker to execute code locally. |
| CVE-2026-141581 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141582 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141583 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141584 | 7.0 | 2026-12-08 | Heap-based buffer overflow in Microsoft Graphics Component allows an authorized attacker to execute code locally. |
| CVE-2026-141586 | 8.8 | 2026-12-08 | Double free in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141649 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141650 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141651 | 7.8 | 2026-12-08 | Missing authorization in Microsoft Office allows an authorized attacker to elevate privileges locally. |
| CVE-2026-141652 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141653 | 8.8 | 2026-12-08 | Stack-based buffer overflow in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141654 | 7.5 | 2026-12-08 | Out-of-bounds read in Microsoft Office Outlook allows an unauthorized attacker to disclose information over a network. |
| CVE-2026-141655 | 7.5 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141656 | 8.8 | 2026-12-08 | Integer overflow or wraparound in Microsoft Office Outlook allows an unauthorized attacker to execute code over a networ |
| CVE-2026-141657 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141659 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office PowerPoint allows an unauthorized attacker to execute code over a network |
| CVE-2026-141660 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office Excel allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141661 | 8.8 | 2026-12-08 | Out-of-bounds write in Microsoft Office Visio allows an authorized attacker to execute code over a network. |
| CVE-2026-141662 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office PowerPoint allows an unauthorized attacker to execute code over a network |
| CVE-2026-141664 | 8.8 | 2026-12-08 | Double free in Microsoft Office Word allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141665 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office PowerPoint allows an unauthorized attacker to execute code over a network |
| CVE-2026-141666 | 9.8 | 2026-12-08 | Heap-based buffer overflow in Windows Imaging Component allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141667 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Windows Imaging Component allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141668 | 8.8 | 2026-12-08 | Use after free in Windows Imaging Component allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141669 | 7.8 | 2026-12-08 | Numeric truncation error in Windows Imaging Component allows an authorized attacker to execute code locally. |
| CVE-2026-141670 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Windows Imaging Component allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141671 | 8.8 | 2026-12-08 | Integer overflow or wraparound in Windows Text Shaping allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141672 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Microsoft Office allows an unauthorized attacker to execute code over a network. |
| CVE-2026-141674 | 8.8 | 2026-12-08 | Improper isolation or compartmentalization in Microsoft PowerShell allows an authorized attacker to bypass a security fe |
| CVE-2026-142657 | 8.8 | 2026-12-08 | Improper control of generation of code ('code injection') in Microsoft PowerShell allows an authorized attacker to bypas |
| CVE-2026-142658 | 8.8 | 2026-12-08 | Improper input validation in Microsoft PowerShell allows an unauthorized attacker to execute code over a network. |
| CVE-2026-142659 | 8.8 | 2026-12-08 | Time-of-check time-of-use (toctou) race condition in Microsoft PowerShell allows an authorized attacker to elevate privi |
| CVE-2026-142662 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows MIDI Service Modu |
| CVE-2026-142663 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Fax and Scan Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-142664 | 7.0 | 2026-12-08 | Use after free in Windows Overlay Filter allows an authorized attacker to elevate privileges locally. |
| CVE-2026-142671 | 7.8 | 2026-12-08 | Use after free in Windows Universal Disk Format File System Driver (UDFS) allows an authorized attacker to elevate privi |
| CVE-2026-142672 | 7.0 | 2026-12-08 | Use after free in Windows NetBIOS allows an authorized attacker to elevate privileges locally. |
| CVE-2026-142674 | 7.0 | 2026-12-08 | Improper link resolution before file access ('link following') in Application Virtualization allows an authorized attack |
| CVE-2026-142675 | 7.0 | 2026-12-08 | Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally. |
| CVE-2026-142676 | 7.0 | 2026-12-08 | Use after free in Windows Bind Filter Driver allows an authorized attacker to elevate privileges locally. |
| CVE-2026-142678 | 7.0 | 2026-12-08 | Double free in Windows Defender Firewall Service allows an authorized attacker to elevate privileges locally. |
| CVE-2026-142679 | 7.8 | 2026-12-08 | Heap-based buffer overflow in Windows Print Spooler Components allows an authorized attacker to elevate privileges local |
| CVE-2026-142681 | 7.0 | 2026-12-08 | Use after free in Windows Print Spooler Components allows an authorized attacker to elevate privileges locally. |
| CVE-2026-142712 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Windows Failover Cluster allows an unauthorized attacker to execute code over a network. |
| CVE-2026-142713 | 8.8 | 2026-12-08 | Heap-based buffer overflow in Windows Failover Cluster allows an unauthorized attacker to execute code over a network. |
| CVE-2026-142714 | 7.0 | 2026-12-08 | Use after free in Windows Cryptographic Services allows an authorized attacker to elevate privileges locally. |
| CVE-2026-142718 | 7.0 | 2026-12-08 | Use after free in Windows NetBIOS allows an authorized attacker to elevate privileges locally. |
| CVE-2026-142719 | 7.0 | 2026-12-08 | An elevation of privilege vulnerability exists in the Network Driver Interface Specification (NDIS) when ndis.sys fails  |
| CVE-2026-142721 | 7.0 | 2026-12-08 | Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Cloud Files Mini  |
| CVE-2026-142722 | 7.8 | 2026-12-08 | Use after free in Windows TPM allows an authorized attacker to elevate privileges locally. |
| CVE-2026-142724 | 7.0 | 2026-12-08 | Use after free in Windows exFAT File System allows an authorized attacker to elevate privileges locally. |
| CVE-2026-142726 | 7.0 | 2026-12-08 | Use after free in Windows Active Directory allows an authorized attacker to elevate privileges locally. |
| CVE-2026-142727 | 7.5 | 2026-12-08 | Use after free in Windows DHCP Server allows an unauthorized attacker to execute code over a network. |
| CVE-2026-142728 | 7.0 | 2026-12-08 | Use after free in Windows Fast FAT Driver allows an authorized attacker to elevate privileges locally. |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-145693 | Microsoft / Exchange Server | 2026-12-07 | 2026-12-10 | Unknown |
| CVE-2026-139934 | Microsoft / Azure API Management (APIM) | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-80325 | Ping Identity / PingIDM | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-80326 | Ping Identity / PingIDM | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-87887 | Acronis / Acronis Backup | 2026-12-03 | 2026-12-17 | Unknown |

---

*Total entries in CISA KEV catalog: 1815*