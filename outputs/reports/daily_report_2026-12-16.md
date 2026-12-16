# Vulnerability Intelligence Report

**Date:** 2026-12-16  
**Generated:** 2026-12-16T18:39:33Z  

---

## Executive Summary

Our environment faces critical exposure across 441 high-severity vulnerabilities, including a CVSS 9.9 privilege escalation in the Compliance Operator and a CVSS 9.8 server-side request forgery in MistServer. Thirty-four new entries were added to CISA's Known Exploited Vulnerabilities catalog this week, and one monitored CVE affecting Cisco ASA and FTD firewall software has an imminent remediation deadline of December 19, 2026. Attackers are actively exploiting vulnerabilities across Apple, Google Chrome, SAP, and Cisco platforms. Immediate action is required to prevent unauthorized privilege escalation, data exfiltration, and network perimeter compromise.

---

## Risk Narrative

The current threat landscape reflects active exploitation of vulnerabilities across enterprise-grade platforms including Cisco firewalls, SAP ERP systems, and Microsoft Windows components. The addition of 34 CVEs to the CISA KEV catalog in a single week signals accelerated attacker activity. Critical-severity flaws enabling unauthenticated SSRF and privilege escalation represent direct pathways to full environment compromise. Broken access controls in identity and security management tools amplify the blast radius of any breach. With a monitored Cisco firewall CVE already under active exploitation and facing an imminent deadline, failure to act swiftly risks network perimeter failure, regulatory non-compliance, and potential data loss impacting business continuity and customer trust.

---

## Prioritized Action Items

1. Patch CVE-2026-131524 in Cisco ASA and FTD software immediately, as the CISA KEV remediation deadline is December 19, 2026.
2. Remediate CVE-2026-152697 (CVSS 9.9) in the Compliance Operator to eliminate the critical privilege escalation risk posed by malicious custom resources.
3. Address CVE-2026-143980 (CVSS 9.8) in MistServer by upgrading to version 3.13.1 or later to close the unauthenticated SSRF attack vector.
4. Apply patches for all five newly added CISA KEV entries, prioritizing CVE-2026-120017 in SAP NetWeaver and CVE-2025-29927 in Vercel Next.js due to broad enterprise deployment.
5. Remediate CVE-2026-145711 and CVE-2026-151562 to address privilege escalation in Windows Admin Center and broken access control in Cognito user pool configurations.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-127241 | 7.7 | 2026-12-15 | SolarWinds Observability Kubernetes collector was affected by an information disclosure vulnerability. A specific pod co |
| CVE-2026-151562 | 8.8 | 2026-12-15 | Improperly controlled modification of user attributes in the Cognito user pool configuration in Media Resource Manager b |
| CVE-2026-152697 | 9.9 | 2026-12-15 | A privilege escalation flaw was found in the Compliance Operator. A user with permission to create or modify certain Com |
| CVE-2026-152760 | 7.7 | 2026-12-15 | A flaw was found in org.jgroups:jgroups. The X509Token authentication protocol uses a shared Cipher instance without syn |
| CVE-2026-127240 | 7.3 | 2026-12-15 | SolarWinds Application Performance Monitor python library was affected by a local privilege escalation vulnerability. Th |
| CVE-2026-136597 | 8.1 | 2026-12-15 | SuiteCRM 7.15.2 contains a broken access control vulnerability in the SecurityGroups module where the MassAssign action  |
| CVE-2026-139850 | 8.1 | 2026-12-15 | A flaw was found in Flight Control (flightctl), where bearer and refresh tokens are parsed without restricting the accep |
| CVE-2026-143980 | 9.8 | 2026-12-15 | MistServer before 3.13.1 contains a server-side request forgery vulnerability in the RTMP output handler that allows una |
| CVE-2026-145711 | 8.8 | 2026-12-15 | Relative path traversal in Windows Admin Center allows an authorized attacker to elevate privileges over a network. |
| CVE-2026-145712 | 7.8 | 2026-12-15 | Out-of-bounds read in Windows Distributed File System (DFS) allows an authorized attacker to elevate privileges locally. |
| CVE-2026-145713 | 7.0 | 2026-12-15 | Relative path traversal in Microsoft AutoUpdate (MAU) allows an authorized attacker to elevate privileges locally. |
| CVE-2026-150231 | 7.0 | 2026-12-15 | context-mode before 2.0.0 contains an untrusted search path vulnerability in its code execution runtime that allows a ma |
| CVE-2026-152803 | 9.8 | 2026-12-15 | Improper verification of cryptographic signature in the API authorizer in Media Resource Manager before 1.0.4 might allo |
| CVE-2026-152804 | 8.8 | 2026-12-15 | Missing authorization in the API request handlers in Media Resource Manager before 1.0.4 might allow an authenticated re |
| CVE-2026-152863 | 7.5 | 2026-12-15 | pdfminer.six through 20260107 contains an inefficient regular expression vulnerability in ascii85decode that allows remo |
| CVE-2026-152864 | 7.5 | 2026-12-15 | pdfminer.six through 20260107 contains a denial of service vulnerability in LZWDecoder.run that allows attackers to exha |
| CVE-2026-152867 | 7.5 | 2026-12-15 | Dompdf through 3.1.6 contains a path traversal vulnerability in Dompdf::loadHtmlFile() that allows attackers to bypass c |
| CVE-2026-152868 | 7.5 | 2026-12-15 | MJML through 5.4.1 contains a regular expression denial of service vulnerability in buildFontsTags() that interpolates u |
| CVE-2026-152869 | 7.8 | 2026-12-15 | Logseq through 2.0.4 contains an OS command injection vulnerability in its CLI on Windows that allows attackers to execu |
| CVE-2026-152871 | 7.4 | 2026-12-15 | python3-saml through 1.16.0 contains a metadata signature wrapping vulnerability in OneLogin_Saml2_Utils.validate_metada |
| CVE-2026-152877 | 7.5 | 2026-12-15 | lighttpd through 1.4.85 contains an infinite loop vulnerability in mod_webdav_lock() that allows unauthenticated attacke |
| CVE-2023-54427 | 9.8 | 2026-12-15 | One-api through 0.6.11-preview.7 contains a use of default credentials vulnerability that allows unauthenticated remote  |
| CVE-2024-10303 | 7.1 | 2026-12-15 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in FARAZFRANK Marin m |
| CVE-2024-23509 | 7.1 | 2026-12-15 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in FARAZFRANK Crypto  |
| CVE-2026-114922 | 8.8 | 2026-12-15 | Vulnerability in the Enterprise Manager for Miscellaneous Plug-ins product of Oracle Enterprise Manager (component: WebS |
| CVE-2026-114936 | 8.8 | 2026-12-15 | Vulnerability in the Enterprise Manager for Miscellaneous Plug-ins product of Oracle Enterprise Manager (component: JBos |
| CVE-2026-115045 | 7.8 | 2026-12-15 | Vulnerability in the Enterprise Manager for Miscellaneous Plug-ins product of Oracle Enterprise Manager (component: Apac |
| CVE-2026-115121 | 7.5 | 2026-12-15 | Vulnerability in the Helidon product of Oracle Fusion Middleware (component: helidon-webserver-static-content).  Support |
| CVE-2026-119380 | 7.1 | 2026-12-15 | A flaw was found in pulpcore. GroupUserViewSet.create() expands the full request body into User.objects.get(), allowing  |
| CVE-2026-127430 | 9.9 | 2026-12-15 | Vulnerability in the Service Delivery Platform product of Oracle Fusion Middleware (component: Messaging Enabler).  Supp |
| CVE-2026-127432 | 8.6 | 2026-12-15 | Vulnerability in the Service Delivery Platform product of Oracle Fusion Middleware (component: Messaging Enabler).  Supp |
| CVE-2026-127433 | 7.9 | 2026-12-15 | Vulnerability in the Service Delivery Platform product of Oracle Fusion Middleware (component: Messaging Enabler).  Supp |
| CVE-2026-127434 | 9.6 | 2026-12-15 | Vulnerability in the Oracle Business Process Management Suite product of Oracle Fusion Middleware (component: Human Work |
| CVE-2026-127435 | 8.6 | 2026-12-15 | Vulnerability in the Oracle SOA Suite product of Oracle Fusion Middleware (component: Fabric Layer).  Supported versions |
| CVE-2026-127436 | 9.0 | 2026-12-15 | Vulnerability in the Oracle Business Process Management Suite product of Oracle Fusion Middleware (component: BPM Compos |
| CVE-2026-127437 | 8.8 | 2026-12-15 | Vulnerability in the Oracle SOA Suite product of Oracle Fusion Middleware (component: Enterprise Scheduling System).  Su |
| CVE-2026-127438 | 9.8 | 2026-12-15 | Vulnerability in the Oracle Managed File Transfer product of Oracle Fusion Middleware (component: MFT Runtime Server).   |
| CVE-2026-127440 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Business Process Management Suite product of Oracle Fusion Middleware (component: BPM Compos |
| CVE-2026-127441 | 7.1 | 2026-12-15 | Vulnerability in the Oracle SOA Suite product of Oracle Fusion Middleware (component: Fabric Layer).  Supported versions |
| CVE-2026-127442 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Business Process Management Suite product of Oracle Fusion Middleware (component: Human Work |
| CVE-2026-127443 | 8.5 | 2026-12-15 | Vulnerability in the Oracle Business Process Management Suite product of Oracle Fusion Middleware (component: Human Work |
| CVE-2026-127444 | 7.1 | 2026-12-15 | Vulnerability in the Oracle Business Process Management Suite product of Oracle Fusion Middleware (component: Human Work |
| CVE-2026-127445 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127446 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127448 | 9.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127449 | 8.2 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127450 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127451 | 9.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127452 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127453 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127454 | 9.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127455 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127456 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127457 | 9.1 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID Replication Server).  |
| CVE-2026-127458 | 8.5 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127459 | 8.2 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: ODSM Web Console).  Suppo |
| CVE-2026-127460 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127461 | 7.2 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127462 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127463 | 9.8 | 2026-12-15 | Vulnerability in the Oracle Internet Directory product of Oracle Fusion Middleware (component: OID LDAP Server).  Suppor |
| CVE-2026-127467 | 7.5 | 2026-12-15 | Vulnerability in the Oracle Forms product of Oracle Fusion Middleware (component: Forms Services, C/S, Charmode).  Suppo |
| CVE-2026-127468 | 9.8 | 2026-12-15 | Vulnerability in the Oracle Forms product of Oracle Fusion Middleware (component: Forms Services, C/S, Charmode).  Suppo |
| CVE-2026-127469 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Forms product of Oracle Fusion Middleware (component: Forms Services, C/S, Charmode).  Suppo |
| CVE-2026-127470 | 9.9 | 2026-12-15 | Vulnerability in the Oracle Forms product of Oracle Fusion Middleware (component: Forms Services, C/S, Charmode).  Suppo |
| CVE-2026-127471 | 8.8 | 2026-12-15 | Vulnerability in the Enterprise Manager for Miscellaneous Plug-ins product of Oracle Enterprise Manager (component: Apac |
| CVE-2026-127482 | 8.2 | 2026-12-15 | Vulnerability in the Oracle Business Process Management Suite product of Oracle Fusion Middleware (component: BPM Compos |
| CVE-2026-127484 | 8.8 | 2026-12-15 | Vulnerability in the Enterprise Manager for Fusion Middleware product of Oracle Enterprise Manager (component: Weblogic  |
| CVE-2026-127489 | 7.5 | 2026-12-15 | Vulnerability in the Oracle Business Intelligence Enterprise Edition product of Oracle Analytics (component: Analytics S |
| CVE-2026-127492 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Business Intelligence Enterprise Edition product of Oracle Analytics (component: BI Platform |
| CVE-2026-127495 | 7.8 | 2026-12-15 | Vulnerability in the Oracle Business Intelligence Enterprise Edition product of Oracle Analytics (component: BI Platform |
| CVE-2026-127501 | 7.8 | 2026-12-15 | Vulnerability in the Oracle Business Intelligence Enterprise Edition product of Oracle Analytics (component: Analytics A |
| CVE-2026-127505 | 9.1 | 2026-12-15 | Vulnerability in the Oracle Autonomous Database Serverless product of Oracle Autonomous Database Serverless  (component: |
| CVE-2026-127506 | 9.9 | 2026-12-15 | Vulnerability in the Oracle Text component of Oracle Database Server.  Supported versions that are affected are 19.3-19. |
| CVE-2026-127507 | 9.8 | 2026-12-15 | Vulnerability in the XML Database component of Oracle Database Server.  Supported versions that are affected are 19.3-19 |
| CVE-2026-127508 | 7.1 | 2026-12-15 | Vulnerability in the XML Database component of Oracle Database Server.  Supported versions that are affected are 23.4.0- |
| CVE-2026-127510 | 7.5 | 2026-12-15 | Vulnerability in the Oracle Financial Services Enterprise Case Management product of Oracle Financial Services Applicati |
| CVE-2026-127511 | 7.5 | 2026-12-15 | Vulnerability in the Oracle Business Intelligence Enterprise Edition product of Oracle Analytics (component: Analytics S |
| CVE-2026-127512 | 7.4 | 2026-12-15 | Vulnerability in the Application Testing Suite product of Oracle Application Testing Suite (component: Load Testing for  |
| CVE-2026-127513 | 8.8 | 2026-12-15 | Vulnerability in the Application Testing Suite product of Oracle Application Testing Suite (component: Load Testing for  |
| CVE-2026-127514 | 8.1 | 2026-12-15 | Vulnerability in the Application Testing Suite product of Oracle Application Testing Suite (component: OpenScript).   Th |
| CVE-2026-127515 | 7.8 | 2026-12-15 | Vulnerability in the Application Testing Suite product of Oracle Application Testing Suite (component: OpenScript).   Th |
| CVE-2026-127516 | 7.8 | 2026-12-15 | Vulnerability in the Application Testing Suite product of Oracle Application Testing Suite (component: OpenScript).   Th |
| CVE-2026-127517 | 7.5 | 2026-12-15 | Vulnerability in the Oracle Commerce Guided Search / Oracle Commerce Experience Manager product of Oracle Commerce (comp |
| CVE-2026-127520 | 8.7 | 2026-12-15 | Vulnerability in the Document Management and Collaboration product of Oracle E-Business Suite (component: Attachments).  |
| CVE-2026-127521 | 8.6 | 2026-12-15 | Vulnerability in the Oracle Customer Support product of Oracle E-Business Suite (component: Update Service Request).  Su |
| CVE-2026-127523 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Teleservice product of Oracle E-Business Suite (component: Rel Only - Internal Operations).  |
| CVE-2026-127524 | 7.2 | 2026-12-15 | Vulnerability in the Oracle Manufacturing Operations Center product of Oracle E-Business Suite (component: Internal Oper |
| CVE-2026-127525 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Field Service product of Oracle E-Business Suite (component: HTML Dispatch Center).  Support |
| CVE-2026-127527 | 7.5 | 2026-12-15 | Vulnerability in the Oracle Partner Management product of Oracle E-Business Suite (component: Internal Operations).  Sup |
| CVE-2026-127528 | 7.2 | 2026-12-15 | Vulnerability in the Oracle Lease and Finance Management product of Oracle E-Business Suite (component: Internal Operati |
| CVE-2026-127529 | 8.2 | 2026-12-15 | Vulnerability in the Oracle Customer Care product of Oracle E-Business Suite (component: Internal Operations).  Supporte |
| CVE-2026-127530 | 7.5 | 2026-12-15 | Vulnerability in the Oracle SDP Number Portability product of Oracle E-Business Suite (component: Internal Operations).  |
| CVE-2026-127531 | 7.2 | 2026-12-15 | Vulnerability in the Oracle SDP Number Portability product of Oracle E-Business Suite (component: Internal Operations).  |
| CVE-2026-127532 | 7.7 | 2026-12-15 | Vulnerability in the Oracle Email Center product of Oracle E-Business Suite (component: Message Component).  Supported v |
| CVE-2026-127533 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Universal Work Queue product of Oracle E-Business Suite (component: Work Provider Site Level |
| CVE-2026-127534 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Application Object Library product of Oracle E-Business Suite (component: AOL function/data  |
| CVE-2026-127536 | 8.5 | 2026-12-15 | Vulnerability in the Oracle CRM Technical Foundation product of Oracle E-Business Suite (component: Application Framewor |
| CVE-2026-127537 | 7.1 | 2026-12-15 | Vulnerability in the Oracle Common Applications Calendar product of Oracle E-Business Suite (component: Applications Cal |
| CVE-2026-127539 | 7.7 | 2026-12-15 | Vulnerability in the Oracle Application Object Library product of Oracle E-Business Suite (component: Core).  Supported  |
| CVE-2026-127540 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Web Applications Desktop Integrator product of Oracle E-Business Suite (component: File down |
| CVE-2026-127541 | 7.2 | 2026-12-15 | Vulnerability in the Oracle Web Applications Desktop Integrator product of Oracle E-Business Suite (component: File down |
| CVE-2026-127542 | 7.2 | 2026-12-15 | Vulnerability in the Oracle Web Applications Desktop Integrator product of Oracle E-Business Suite (component: File down |
| CVE-2026-127543 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Report Manager product of Oracle E-Business Suite (component: Security).  Supported versions |
| CVE-2026-127544 | 7.2 | 2026-12-15 | Vulnerability in the Oracle Lease and Finance Management product of Oracle E-Business Suite (component: Internal Operati |
| CVE-2026-127551 | 7.1 | 2026-12-15 | Vulnerability in the PeopleSoft Enterprise PeopleTools product of Oracle PeopleSoft (component: Ren Server).  Supported  |
| CVE-2026-127556 | 8.1 | 2026-12-15 | Vulnerability in the Siebel CRM Deployment product of Oracle Siebel CRM (component: Siebel Management Console).  Support |
| CVE-2026-127566 | 9.1 | 2026-12-15 | Vulnerability in the Oracle Business Intelligence Enterprise Edition product of Oracle Analytics (component: BI Platform |
| CVE-2026-127572 | 7.5 | 2026-12-15 | Vulnerability in the Oracle VM VirtualBox product of Oracle Virtualization (component: Core).   The supported version th |
| CVE-2026-127573 | 8.2 | 2026-12-15 | Vulnerability in the Oracle VM VirtualBox product of Oracle Virtualization (component: Core).   The supported version th |
| CVE-2026-127580 | 8.1 | 2026-12-15 | Vulnerability in the Oracle Hospitality OPERA 5 Property Services product of Oracle Hospitality Applications (component: |
| CVE-2026-127581 | 9.0 | 2026-12-15 | Vulnerability in the Oracle Hospitality OPERA 5 Property Services product of Oracle Hospitality Applications (component: |
| CVE-2026-127582 | 8.8 | 2026-12-15 | Vulnerability in the Oracle Hyperion Financial Data Quality Management, Enterprise Edition product of Oracle Hyperion (c |
| CVE-2026-127583 | 9.9 | 2026-12-15 | Vulnerability in the Oracle Hyperion Calculation Manager product of Oracle Hyperion (component: Rules).   The supported  |
| CVE-2026-140285 | 7.1 | 2026-12-15 | With WISE enabled, ARKIME_ALLOW_WISE_GUI_CONFIG=true set, and the example PIN left unchanged, an attacker who can reach  |
| CVE-2026-140309 | 7.1 | 2026-12-15 | A local attacker pre-creates a symbolic link at a predictable path (e.g. /tmp/malcolm.answer) pointing at a target file  |
| CVE-2026-140310 | 7.1 | 2026-12-15 | An attacker supplies, or convinces an administrator to import, a Malcolm configuration file (via `--import-malcolm-confi |
| CVE-2026-140311 | 8.7 | 2026-12-15 | An authenticated user with upload access submits an HTML file containing an inline script through FilePond’s process ste |
| CVE-2026-142554 | 7.7 | 2026-12-15 | A flaw was found in pulpcore. Azure Domain storage settings for sas_token, connection_string, and token_credential are n |
| CVE-2026-151629 | 7.8 | 2026-12-15 | Uncontrolled search path element in the update command in AWS CLI v2 versions 2.36.0 through 2.39.0 on Windows might all |
| CVE-2026-151630 | 8.8 | 2026-12-15 | Improper preservation of permissions in the Gen1 to Gen2 migration storage generator in AWS Amplify CLI before 14.6.0 mi |
| CVE-2026-152944 | 7.5 | 2026-12-15 | mcp-atlassian before 0.24.5 contains a denial of service vulnerability that allows users with write access to stall the  |
| CVE-2026-152945 | 7.5 | 2026-12-15 | mcp-atlassian before 0.24.5 contains a denial of service vulnerability that allows remote callers to stall HTTP transpor |
| CVE-2026-152946 | 7.5 | 2026-12-15 | mcp-atlassian before 0.24.5 contains a DNS rebinding vulnerability that allows malicious web pages to use the operator's |
| CVE-2026-152949 | 7.5 | 2026-12-15 | mcp-atlassian before 0.24.5 contains a path traversal vulnerability because several tools insert caller-supplied IDs int |
| CVE-2026-152952 | 9.6 | 2026-12-15 | mcp-atlassian before 0.24.1 contains a path injection and SSRF vulnerability that allows tool callers to make authentica |
| CVE-2026-152962 | 7.5 | 2026-12-15 | mcp-atlassian before 0.24.1 contains a credential disclosure vulnerability in its Jira and Confluence attachment downloa |
| CVE-2026-152963 | 7.1 | 2026-12-15 | mcp-atlassian from 0.22.1 before 0.24.1 contains a server-side request forgery vulnerability in SsrfPinningAdapter that  |
| CVE-2026-152966 | 7.2 | 2026-12-15 | mcp-atlassian from 0.22.0 before 0.24.1, when run with the streamable-http or sse transport, contains a server-side requ |
| CVE-2026-152967 | 7.5 | 2026-12-15 | mcp-atlassian from 0.22.0 before 0.24.0 contains an information disclosure vulnerability in jira_add_comment that silent |
| CVE-2026-152968 | 7.5 | 2026-12-15 | mcp-atlassian from 0.22.0 before 0.24.1 contains a missing path restriction in the ConfluenceFetcher download_attachment |
| CVE-2026-152975 | 8.1 | 2026-12-15 | mcp-atlassian before 0.24.1 contains an authorization bypass vulnerability that allows restricted users to escape JIRA_P |
| CVE-2026-152979 | 10.0 | 2026-12-15 | mcp-atlassian from 0.22.0 before 0.23.1 contains an authentication bypass vulnerability that allows unauthenticated atta |
| CVE-2026-3127 | 8.0 | 2026-12-15 | A flaw was found in realmd. A network attacker can exploit this vulnerability by impersonating an Active Directory (AD)  |
| CVE-2026-71516 | 7.8 | 2026-12-15 | minizip-ng 4.2.2 contains a heap-based buffer overflow in mz_path_is_symlink_target_safe() in mz_os.c that allows an att |
| CVE-2026-153073 | 7.2 | 2026-12-15 | Improper neutralization of special elements in the Windows patch deployment script generator of Cyberwatch Vulnerability |
| CVE-2026-153080 | 7.0 | 2026-12-15 | Uncontrolled search path element in the fr.cyberwatch.agent.pkg LaunchDaemon of the Cyberwatch agent for macOS 3.0 befor |
| CVE-2026-153081 | 7.8 | 2026-12-15 | Uncontrolled search path element in the optional Linux applicative packages scan of Cyberwatch Vulnerability Manager and |
| CVE-2026-153082 | 7.8 | 2026-12-15 | Uncontrolled search path element in the optional Linux Log4j, Spring4Shell and Apache Commons Text scans of Cyberwatch V |
| CVE-2026-152981 | 7.4 | 2026-12-16 | libEtPan through 2.0.1 contains an improper certificate validation vulnerability in mailstream_openssl.c that fails to v |
| CVE-2026-152982 | 7.4 | 2026-12-16 | libEtPan through 2.0.1 contains an improper certificate validation vulnerability in the GnuTLS backend that accepts any  |
| CVE-2026-153096 | 8.8 | 2026-12-16 | Type confusion in V8 in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-153097 | 8.3 | 2026-12-16 | Use after free in UI in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the renderer |
| CVE-2026-153098 | 8.3 | 2026-12-16 | Use after free in Bluetooth in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the r |
| CVE-2026-153099 | 8.8 | 2026-12-16 | Use after free in Ruby in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insi |
| CVE-2026-153100 | 9.6 | 2026-12-16 | Use after free in BFCache in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arbi |
| CVE-2026-153101 | 8.8 | 2026-12-16 | Use after free in CSS in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153102 | 9.6 | 2026-12-16 | Use after free in Contextual Tasks in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially exe |
| CVE-2026-153103 | 8.8 | 2026-12-16 | Use after free in PDF in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153104 | 8.8 | 2026-12-16 | Use after free in Parser in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153105 | 9.6 | 2026-12-16 | Use after free in Views in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-153107 | 9.6 | 2026-12-16 | Use after free in ServiceWorker in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social eng |
| CVE-2026-153108 | 7.5 | 2026-12-16 | Race condition in V8 in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-153110 | 8.3 | 2026-12-16 | Use after free in WebUI in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the rende |
| CVE-2026-153111 | 8.3 | 2026-12-16 | Concurrent execution using shared resource with improper synchronization in FileSystem in Google Chrome prior to 159.0.8 |
| CVE-2026-153112 | 8.8 | 2026-12-16 | Use after free in CSS in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153113 | 8.8 | 2026-12-16 | Use after free in DOM in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153114 | 8.8 | 2026-12-16 | Integer overflow in Core in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153115 | 9.6 | 2026-12-16 | Use after free in Views in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arbitr |
| CVE-2026-153116 | 8.3 | 2026-12-16 | Use after free in Core in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the render |
| CVE-2026-153117 | 9.6 | 2026-12-16 | Use after free in WebAppInstalls in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary |
| CVE-2026-153118 | 8.8 | 2026-12-16 | Concurrent execution using shared resource with improper synchronization in CacheStorage in Google Chrome prior to 159.0 |
| CVE-2026-153119 | 9.6 | 2026-12-16 | Use after free in Navigation in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary cod |
| CVE-2026-153120 | 9.6 | 2026-12-16 | Use after free in Downloads in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social enginee |
| CVE-2026-153122 | 8.8 | 2026-12-16 | Use after free in Scroll in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153123 | 8.3 | 2026-12-16 | Use after free in WebAppInstalls in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised  |
| CVE-2026-153124 | 8.8 | 2026-12-16 | Use after free in Layout in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153125 | 8.3 | 2026-12-16 | Use after free in Serial in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the rend |
| CVE-2026-153126 | 9.6 | 2026-12-16 | Use after free in Downloads in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social enginee |
| CVE-2026-153128 | 9.6 | 2026-12-16 | Use after free in SidePanel in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social enginee |
| CVE-2026-153129 | 8.8 | 2026-12-16 | Type confusion in V8 in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-153130 | 8.8 | 2026-12-16 | Use after free in Paint in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arbitr |
| CVE-2026-153131 | 8.1 | 2026-12-16 | Concurrent execution using shared resource with improper synchronization in Core in Google Chrome on on Windows prior to |
| CVE-2026-153132 | 8.8 | 2026-12-16 | Use after free in MediaStream in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary co |
| CVE-2026-153133 | 8.8 | 2026-12-16 | Integer overflow in Workers in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code |
| CVE-2026-153134 | 9.6 | 2026-12-16 | Use after free in Tint in Google Chrome on on Android prior to 159.0.8154.107 allowed a remote attacker to potentially e |
| CVE-2026-153137 | 8.8 | 2026-12-16 | Use after free in Preload in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-153138 | 8.8 | 2026-12-16 | Use after free in Loader in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153139 | 8.8 | 2026-12-16 | Use after free in SVG in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153140 | 9.6 | 2026-12-16 | Use after free in Safebrowsing in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engi |
| CVE-2026-153141 | 8.8 | 2026-12-16 | Use after free in PDF in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engineering t |
| CVE-2026-153142 | 8.8 | 2026-12-16 | Buffer overflow in PDFium in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-153143 | 9.6 | 2026-12-16 | Use after free in WebGL in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arbitr |
| CVE-2026-153144 | 8.8 | 2026-12-16 | Use after free in Fullscreen in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary cod |
| CVE-2026-153146 | 8.3 | 2026-12-16 | Out of bounds write in ANGLE in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the  |
| CVE-2026-153147 | 8.8 | 2026-12-16 | Type confusion in V8 in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-153150 | 8.8 | 2026-12-16 | Use after free in Preload in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-153151 | 8.8 | 2026-12-16 | Use after free in DOM in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153152 | 9.6 | 2026-12-16 | Use after free in Views in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-153153 | 9.6 | 2026-12-16 | Use after free in Sessions in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engineer |
| CVE-2026-153154 | 9.6 | 2026-12-16 | Use after free in Browser in Google Chrome on on Windows prior to 159.0.8154.107 allowed a remote attacker leveraging so |
| CVE-2026-153158 | 9.6 | 2026-12-16 | Out of bounds write in Media in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute a |
| CVE-2026-153159 | 7.8 | 2026-12-16 | Use after free in Extensions in Google Chrome on on Windows prior to 159.0.8154.107 allowed a local attacker to execute  |
| CVE-2026-153162 | 8.8 | 2026-12-16 | Use after free in XML in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153163 | 7.5 | 2026-12-16 | Race condition in V8 in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-153164 | 8.8 | 2026-12-16 | Use after free in Input in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-153165 | 7.8 | 2026-12-16 | Use after free in WebUI in Google Chrome prior to 159.0.8154.107 allowed a local attacker to potentially execute arbitra |
| CVE-2026-153166 | 8.8 | 2026-12-16 | Out of bounds read in CacheStorage in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially exe |
| CVE-2026-153167 | 8.3 | 2026-12-16 | Use after free in Autofill in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the re |
| CVE-2026-153168 | 8.8 | 2026-12-16 | Use after free in Grid in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insi |
| CVE-2026-153169 | 8.8 | 2026-12-16 | Use after free in CSS in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153170 | 8.3 | 2026-12-16 | Use after free in Ozone in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the rende |
| CVE-2026-153171 | 9.6 | 2026-12-16 | Out of bounds write in Dawn in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute ar |
| CVE-2026-153172 | 9.6 | 2026-12-16 | Use after free in Navigation in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary cod |
| CVE-2026-153173 | 7.4 | 2026-12-16 | Use after free in CustomTabs in Google Chrome on on Android prior to 159.0.8154.107 allowed a local attacker leveraging  |
| CVE-2026-153174 | 8.8 | 2026-12-16 | Use after free in Inline in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153175 | 9.6 | 2026-12-16 | Use after free in Model in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-153176 | 8.8 | 2026-12-16 | Use after free in Layout in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153177 | 8.3 | 2026-12-16 | Use after free in Input in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the rende |
| CVE-2026-153178 | 8.8 | 2026-12-16 | Use after free in ViewTransitions in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrar |
| CVE-2026-153179 | 8.8 | 2026-12-16 | Use after free in CSS in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153181 | 8.3 | 2026-12-16 | Use after free in WebAppInstalls in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised  |
| CVE-2026-153182 | 8.8 | 2026-12-16 | Use after free in XML in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153183 | 8.8 | 2026-12-16 | Use after free in CSS in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153184 | 8.3 | 2026-12-16 | Incorrect authorization in Headless in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromis |
| CVE-2026-153187 | 8.8 | 2026-12-16 | Use after free in Inline in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153188 | 8.8 | 2026-12-16 | Use after free in CSS in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153189 | 8.8 | 2026-12-16 | Use after free in CSS in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153190 | 8.8 | 2026-12-16 | Use after free in Ruby in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insi |
| CVE-2026-153191 | 9.6 | 2026-12-16 | Use after free in Auth in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code outs |
| CVE-2026-153192 | 8.8 | 2026-12-16 | Type confusion in V8 in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-153193 | 9.6 | 2026-12-16 | Use after free in Auth in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engineering  |
| CVE-2026-153194 | 8.8 | 2026-12-16 | Use after free in File in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arbitra |
| CVE-2026-153195 | 8.8 | 2026-12-16 | Concurrent execution using shared resource with improper synchronization in V8 in Google Chrome prior to 159.0.8154.107  |
| CVE-2026-153196 | 8.3 | 2026-12-16 | Use after free in WebUI in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the rende |
| CVE-2026-153197 | 8.8 | 2026-12-16 | Use after free in Layout in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arbit |
| CVE-2026-153198 | 8.8 | 2026-12-16 | Use after free in Messaging in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code |
| CVE-2026-153199 | 8.3 | 2026-12-16 | Use after free in Skia in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the render |
| CVE-2026-153200 | 8.8 | 2026-12-16 | Use after free in Ruby in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insi |
| CVE-2026-153202 | 8.8 | 2026-12-16 | Use after free in DOM in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arbitrar |
| CVE-2026-153203 | 8.8 | 2026-12-16 | Use after free in Loader in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153204 | 8.8 | 2026-12-16 | Use after free in Geometry in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arb |
| CVE-2026-153206 | 8.3 | 2026-12-16 | Incorrect authorization in FileSystem in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had comprom |
| CVE-2026-153207 | 9.6 | 2026-12-16 | Use after free in Tint in Google Chrome on on Android prior to 159.0.8154.107 allowed a remote attacker to execute arbit |
| CVE-2026-153208 | 8.3 | 2026-12-16 | Use after free in Fullscreen in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the  |
| CVE-2026-153211 | 8.8 | 2026-12-16 | Use after free in ViewTransitions in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrar |
| CVE-2026-153215 | 8.8 | 2026-12-16 | Use after free in Grid in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insi |
| CVE-2026-153216 | 9.6 | 2026-12-16 | Use after free in Web Authentication (Passkeys & Security Keys) in Google Chrome prior to 159.0.8154.107 allowed a remot |
| CVE-2026-153217 | 8.8 | 2026-12-16 | Use after free in DOMStorage in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary cod |
| CVE-2026-153219 | 8.8 | 2026-12-16 | Use after free in Frames in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153220 | 9.6 | 2026-12-16 | Use after free in TabStrip in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engineer |
| CVE-2026-153221 | 9.6 | 2026-12-16 | Use after free in Translate in Google Chrome on on Android prior to 159.0.8154.107 allowed a remote attacker to potentia |
| CVE-2026-153222 | 8.8 | 2026-12-16 | Type confusion in Workers in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arbi |
| CVE-2026-153224 | 7.5 | 2026-12-16 | Race condition in Turbolev in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code  |
| CVE-2026-153225 | 9.6 | 2026-12-16 | Use after free in Media in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arbitr |
| CVE-2026-153226 | 9.6 | 2026-12-16 | Buffer overflow in Dawn in Google Chrome on on Android prior to 159.0.8154.107 allowed a remote attacker to execute arbi |
| CVE-2026-153227 | 9.6 | 2026-12-16 | Expired pointer dereference in Tint in Google Chrome on on Android prior to 159.0.8154.107 allowed a remote attacker to  |
| CVE-2026-153228 | 9.6 | 2026-12-16 | Use after free in Safebrowsing in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute |
| CVE-2026-153229 | 9.6 | 2026-12-16 | Use after free in WebGL in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arbitr |
| CVE-2026-153230 | 8.8 | 2026-12-16 | Use after free in Blink in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-153232 | 9.6 | 2026-12-16 | Buffer overflow in Tint in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code out |
| CVE-2026-153233 | 8.8 | 2026-12-16 | Use after free in Canvas in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153235 | 8.8 | 2026-12-16 | Use after free in DOM in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153236 | 9.6 | 2026-12-16 | Use after free in Safebrowsing in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engi |
| CVE-2026-153237 | 8.3 | 2026-12-16 | Concurrent execution using shared resource with improper synchronization in V8 in Google Chrome prior to 159.0.8154.107  |
| CVE-2026-153238 | 8.8 | 2026-12-16 | Use after free in Paint in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-153239 | 8.3 | 2026-12-16 | Buffer overflow in Device in Google Chrome prior to 159.0.8154.107 allowed an adjacent attacker to execute arbitrary cod |
| CVE-2026-153241 | 9.6 | 2026-12-16 | Buffer overflow in Tint in Google Chrome on on Android prior to 159.0.8154.107 allowed a remote attacker to potentially  |
| CVE-2026-153242 | 8.8 | 2026-12-16 | Use after free in Layout in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arbit |
| CVE-2026-153243 | 9.6 | 2026-12-16 | Use after free in Permissions in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engin |
| CVE-2026-153244 | 8.8 | 2026-12-16 | Buffer overflow in V8 in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153245 | 9.6 | 2026-12-16 | Use after free in Omnibox in Google Chrome on on Windows prior to 159.0.8154.107 allowed a remote attacker to potentiall |
| CVE-2026-153247 | 8.8 | 2026-12-16 | Use after free in Inline in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153248 | 8.8 | 2026-12-16 | Use after free in Animation in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute ar |
| CVE-2026-153249 | 8.8 | 2026-12-16 | Type confusion in V8 in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-153250 | 8.8 | 2026-12-16 | Use after free in DOM in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153251 | 8.3 | 2026-12-16 | Use after free in Desktop in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the ren |
| CVE-2026-153252 | 8.8 | 2026-12-16 | Use after free in Editing in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-153253 | 8.3 | 2026-12-16 | Race condition in V8 in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the renderer |
| CVE-2026-153255 | 9.6 | 2026-12-16 | Use after free in FileSystem in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute a |
| CVE-2026-153256 | 9.6 | 2026-12-16 | Use after free in TabStrip in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engineer |
| CVE-2026-153258 | 8.8 | 2026-12-16 | Free of non-heap memory in XML in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute |
| CVE-2026-153260 | 9.6 | 2026-12-16 | Use after free in Core in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code outs |
| CVE-2026-153261 | 7.5 | 2026-12-16 | Race condition in V8 in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-153263 | 9.0 | 2026-12-16 | Incorrect reference resolution in Desktop in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had com |
| CVE-2026-153265 | 8.8 | 2026-12-16 | Buffer overflow in V8 in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153266 | 8.8 | 2026-12-16 | Type confusion in Turbolev in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code  |
| CVE-2026-153268 | 9.6 | 2026-12-16 | Use after free in Network in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arbi |
| CVE-2026-153269 | 8.8 | 2026-12-16 | Use after free in Workers in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-153270 | 8.8 | 2026-12-16 | Use after free in SVG in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153271 | 9.6 | 2026-12-16 | Use after free in Sessions in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engineer |
| CVE-2026-153273 | 8.8 | 2026-12-16 | Use after free in Selection in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social enginee |
| CVE-2026-153274 | 9.6 | 2026-12-16 | Use after free in Input in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-153275 | 8.8 | 2026-12-16 | Use after free in Editing in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-153278 | 8.8 | 2026-12-16 | Use after free in WebCodecs in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code |
| CVE-2026-153279 | 9.6 | 2026-12-16 | Use after free in Input in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engineering |
| CVE-2026-153280 | 9.6 | 2026-12-16 | Use after free in BFCache in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code o |
| CVE-2026-153281 | 9.6 | 2026-12-16 | Use after free in Navigation in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary cod |
| CVE-2026-153282 | 8.8 | 2026-12-16 | Use after free in Media in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-153283 | 9.6 | 2026-12-16 | Use after free in Autofill in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code  |
| CVE-2026-153284 | 9.6 | 2026-12-16 | Use after free in SiteIsolation in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary  |
| CVE-2026-153285 | 9.6 | 2026-12-16 | Use after free in Navigation in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary cod |
| CVE-2026-153286 | 8.3 | 2026-12-16 | Use after free in Accessibility in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised t |
| CVE-2026-153287 | 9.6 | 2026-12-16 | Use after free in ServiceWorker in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary  |
| CVE-2026-153289 | 8.8 | 2026-12-16 | Out of bounds write in V8 in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-153291 | 9.6 | 2026-12-16 | Use after free in PictureInPicture in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social  |
| CVE-2026-153292 | 8.8 | 2026-12-16 | Use after free in Canvas in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153294 | 8.8 | 2026-12-16 | Memory corruption in ShapeDetection in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially ex |
| CVE-2026-153296 | 8.3 | 2026-12-16 | Use after free in Navigation in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the  |
| CVE-2026-153297 | 9.6 | 2026-12-16 | Buffer overflow in Tint in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arbitr |
| CVE-2026-153299 | 9.6 | 2026-12-16 | Use after free in Tint in Google Chrome on on Android prior to 159.0.8154.107 allowed a remote attacker to execute arbit |
| CVE-2026-153300 | 8.3 | 2026-12-16 | Use after free in AppManifest in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the |
| CVE-2026-153301 | 8.8 | 2026-12-16 | Type confusion in V8 in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code inside |
| CVE-2026-153302 | 8.3 | 2026-12-16 | Incorrect authorization in SiteIsolation in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had comp |
| CVE-2026-153303 | 8.8 | 2026-12-16 | Use after free in MediaStream in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary co |
| CVE-2026-153306 | 8.8 | 2026-12-16 | Use after free in Loader in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153308 | 8.8 | 2026-12-16 | Buffer overflow in ThreadPool in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary co |
| CVE-2026-153314 | 8.3 | 2026-12-16 | Use after free in MediaCapture in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised th |
| CVE-2026-153315 | 8.8 | 2026-12-16 | Use after free in Paint in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code ins |
| CVE-2026-153316 | 9.6 | 2026-12-16 | Use after free in PageInfo in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engineer |
| CVE-2026-153318 | 9.6 | 2026-12-16 | Use after free in OptimizationGuide in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitr |
| CVE-2026-153320 | 8.8 | 2026-12-16 | Use after free in Layout in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code in |
| CVE-2026-153321 | 9.6 | 2026-12-16 | Use after free in Workers in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to potentially execute arbi |
| CVE-2026-153322 | 8.3 | 2026-12-16 | Use after free in Bluetooth in Google Chrome prior to 159.0.8154.107 allowed a remote attacker who had compromised the r |
| CVE-2026-153323 | 8.8 | 2026-12-16 | Use after free in Fieldset in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code  |
| CVE-2026-153325 | 8.8 | 2026-12-16 | Use after free in CSS in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code insid |
| CVE-2026-153326 | 9.6 | 2026-12-16 | Use after free in SidePanel in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social enginee |
| CVE-2026-153328 | 9.6 | 2026-12-16 | Use after free in Omnibox in Google Chrome prior to 159.0.8154.107 allowed a remote attacker leveraging social engineeri |
| CVE-2026-153331 | 8.8 | 2026-12-16 | Out of bounds write in V8 in Google Chrome prior to 159.0.8154.107 allowed a remote attacker to execute arbitrary code i |
| CVE-2026-84459 | 7.1 | 2026-12-16 | Sync-in Desktop is a full-featured application for file synchronization and server access. Prior to 2.2.0, Windows NSIS  |
| CVE-2026-133331 | 7.2 | 2026-12-16 | The FunnelKit Payment Gateway for Stripe WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting v |
| CVE-2026-133408 | 8.8 | 2026-12-16 | The ERP: Complete HR, Accounting & CRM Suite Built for WooCommerce plugin for WordPress is vulnerable to Privilege Escal |
| CVE-2026-136595 | 7.2 | 2026-12-16 | The ERP: Complete HR, Accounting & CRM Suite Built for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Si |
| CVE-2026-142484 | 7.2 | 2026-12-16 | The GPTranslate – Multilingual AI Translation Agent for WordPress: Translate Your Site with AI plugin for WordPress is v |
| CVE-2026-145549 | 7.2 | 2026-12-16 | The Event Tickets Manager for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting via event ti |
| CVE-2026-146672 | 7.2 | 2026-12-16 | The WebToffee eCommerce Marketing Automation – Email marketing, Popups, Email customizer plugin for WordPress is vulnera |
| CVE-2026-151961 | 7.2 | 2026-12-16 | The CodeColorer plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment' parameter in all ver |
| CVE-2026-135648 | 9.8 | 2026-12-16 | The User Frontend – Membership, User Registration, User Profile, User Directory & Content Restriction with Frontend Post |
| CVE-2026-137055 | 7.2 | 2026-12-16 | The FundEngine – Donation and Crowdfunding Platform plugin for WordPress is vulnerable to Stored Cross-Site Scripting vi |
| CVE-2026-144219 | 7.2 | 2026-12-16 | The Ultimate Gift Cards for WooCommerce plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'wps_w |
| CVE-2026-145201 | 9.8 | 2026-12-16 | The VikAppointments Services Booking Calendar plugin for WordPress is vulnerable to Arbitrary File Upload in all version |
| CVE-2026-151679 | 7.2 | 2026-12-16 | The CryptX plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'comment (css_class attribute of [c |
| CVE-2026-141914 | 7.8 | 2026-12-16 | An out-of-bounds read vulnerability exists in VT STUDIO Ver.8.56 and earlier. Opening a specially crafted VS4 file may l |
| CVE-2026-151749 | 7.2 | 2026-12-16 | The rtMedia for WordPress, BuddyPress and bbPress plugin for WordPress is vulnerable to Stored Cross-Site Scripting via  |
| CVE-2026-151959 | 7.5 | 2026-12-16 | The VikAppointments Services Booking Calendar plugin for WordPress is vulnerable to generic SQL Injection via the 'impor |
| CVE-2026-126719 | 8.1 | 2026-12-16 | The Quentn WP plugin for WordPress is vulnerable to Privilege Escalation via Administrator Account Takeover in all versi |
| CVE-2026-136603 | 7.2 | 2026-12-16 | The WP First Letter Avatar plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'name' parameter in |
| CVE-2026-141463 | 9.8 | 2026-12-16 | The LocalFonts plugin for WordPress is vulnerable to Arbitrary File Upload in all versions up to, and including, 2.0.1 v |
| CVE-2026-141915 | 7.8 | 2026-12-16 | A use after free vulnerability exists in VT STUDIO Ver.8.56 and earlier. Opening a specially crafted VS4 file may lead t |
| CVE-2026-145206 | 7.2 | 2026-12-16 | The VikBooking Hotel Booking Engine & PMS plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'vbf |
| CVE-2026-151006 | 7.1 | 2026-12-16 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Showcaseidx Showca |
| CVE-2026-151013 | 7.1 | 2026-12-16 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Asgaros Asgaros Fo |
| CVE-2026-153093 | 7.3 | 2026-12-16 | A vulnerability was determined in baiwumm vue3-admin up to 1.2.6. This impacts the function validate of the file server/ |
| CVE-2026-153334 | 7.3 | 2026-12-16 | A vulnerability has been found in itsourcecode Restaurant Management System 1.0. This affects an unknown function of the |
| CVE-2026-153335 | 7.3 | 2026-12-16 | A vulnerability was found in itsourcecode Restaurant Management System 1.0. This impacts an unknown function of the file |
| CVE-2026-153337 | 7.3 | 2026-12-16 | A vulnerability was identified in itsourcecode Laundry Management System 1.0. Affected by this vulnerability is an unkno |
| CVE-2026-153338 | 7.3 | 2026-12-16 | A security flaw has been discovered in TommyLemon APIAuto up to a61946f6e1121565261c9536fe1c9914b438a225. Affected by th |
| CVE-2026-61999 | 7.1 | 2026-12-16 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WC Lovers WCFM – F |
| CVE-2026-125284 | 9.8 | 2026-12-16 | The VikAppointments Services Booking Calendar plugin for WordPress is vulnerable to Arbitrary File Upload in all version |
| CVE-2026-133427 | 9.8 | 2026-12-16 | The WP Steam Auth plugin for WordPress is vulnerable to Authentication Bypass in all versions up to, and including, 0.6. |
| CVE-2026-137139 | 7.2 | 2026-12-16 | The Event Tickets with Ticket Scanner plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'sasoEve |
| CVE-2026-147300 | 8.8 | 2026-12-16 | Deserialization of Untrusted Data vulnerability in ThemeFusion Avada avada allows Object Injection.This issue affects Av |
| CVE-2026-148738 | 8.8 | 2026-12-16 | Cross-Site Request Forgery (CSRF) vulnerability in FunnelKit Funnel Builder by FunnelKit funnel-builder allows Cross Sit |
| CVE-2026-150559 | 9.9 | 2026-12-16 | Unrestricted Upload of File with Dangerous Type vulnerability in Pixar Labs Master Addons for Elementor master-addons al |
| CVE-2026-150560 | 7.1 | 2026-12-16 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in LottieFiles Lottie |
| CVE-2026-150563 | 8.8 | 2026-12-16 | Cross-Site Request Forgery (CSRF) vulnerability in wpWax Directorist directorist allows Cross Site Request Forgery.This  |
| CVE-2026-150627 | 8.8 | 2026-12-16 | Cross-Site Request Forgery (CSRF) vulnerability in Aman FunnelKit Automations wp-marketing-automations allows Cross Site |
| CVE-2026-151007 | 7.1 | 2026-12-16 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Live Composer Team |
| CVE-2026-151008 | 7.1 | 2026-12-16 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in Live Composer Team |
| CVE-2026-151010 | 7.1 | 2026-12-16 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in 10Web Form Maker b |
| CVE-2026-151698 | 8.5 | 2026-12-16 | Source review identified potential SCC privilege escalation through Tekton Operator's NamespaceSync behavior on legacy c |
| CVE-2026-121566 | 9.8 | 2026-12-16 | The Gravity Forms plugin for WordPress is vulnerable to Remote Code Execution in all versions up to, and including, 3.2. |
| CVE-2026-153344 | 7.3 | 2026-12-16 | A vulnerability was found in code-projects Hospital Management System 1.0. The impacted element is an unknown function o |
| CVE-2026-137554 | 9.8 | 2026-12-16 | The dynamic-certificate backend does not perform authorization checks on LDAP operations that modify the server's NSS ce |
| CVE-2026-144149 | 7.1 | 2026-12-16 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in WP Sunshine Sunshi |
| CVE-2026-144164 | 7.1 | 2026-12-16 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in VillaTheme Salevo  |
| CVE-2026-148739 | 7.1 | 2026-12-16 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in HT Plugins WishSui |
| CVE-2026-153347 | 7.3 | 2026-12-16 | A security flaw has been discovered in TOTOLINK EX200 5.2.3c.7200_B20190524. Affected is an unknown function of the file |
| CVE-2026-153348 | 8.8 | 2026-12-16 | A weakness has been identified in D-Link DIR-820LW 2.03.B01. Affected by this vulnerability is an unknown functionality  |
| CVE-2026-153349 | 10.0 | 2026-12-16 | A security vulnerability has been detected in Tenda AC6 15.03.05.16. Affected by this issue is some unknown functionalit |
| CVE-2026-67136 | 7.5 | 2026-12-16 | HCL BigFix Remote Control Server (versions 10.1.0.0630 and lower) is affected by a Missing Authentication vulnerability  |
| CVE-2026-95505 | 9.1 | 2026-12-16 | Use of Hard-coded Credentials vulnerability in ABB WelcomeIP (China).

This issue affects WelcomeIP (China): 1.0, 1.08,  |
| CVE-2026-95506 | 7.5 | 2026-12-16 | Cleartext Storage of Sensitive Information vulnerability in ABB WelcomeIP (China).

This issue affects WelcomeIP (China) |
| CVE-2026-124849 | 9.3 | 2026-12-16 | Trusted Firmware-M (TF-M) contains an incorrect Image Signal Processor (ISP) security configuration in the Arm Corstone- |
| CVE-2026-132599 | 7.2 | 2026-12-16 | The Avada theme for WordPress is vulnerable to Stored DOM-Based Cross-Site Scripting in versions up to, and including, 7 |
| CVE-2026-153402 | 7.5 | 2026-12-16 | A flaw has been found in TOTOLINK EX200 5.2.3c.7200_B20190524. The impacted element is the function Form_Login of the fi |
| CVE-2026-93397 | 7.2 | 2026-12-16 | The UserPro - Community and User Profile WordPress Plugin plugin for WordPress is vulnerable to Stored Cross-Site Script |
| CVE-2026-120576 | 7.3 | 2026-12-16 | A vulnerability has been identified in Siemens Software Center (All versions < V4.0.9.9). The affected application loads |
| CVE-2026-121878 | 9.8 | 2026-12-16 | A vulnerability has been identified in SICAM FSI Manager (All versions < V1.5.0). Hard-Coded Credentials Authentication  |
| CVE-2026-140914 | 8.8 | 2026-12-16 | The open source AppScan Automation Framework utility contains an optional AppScan Enterprise Proxy component. If that co |
| CVE-2026-144165 | 7.1 | 2026-12-16 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in VillaTheme EPOW –  |
| CVE-2026-148648 | 7.1 | 2026-12-16 | Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in urvanov Urvanov Sy |
| CVE-2026-149590 | 7.8 | 2026-12-16 | A flaw was found in emacs. The VHDL mode automatically loads and executes script code from project setup files in the wo |
| CVE-2026-150817 | 8.8 | 2026-12-16 | Cross-Site Request Forgery (CSRF) vulnerability in acowebs Product Addons for Woocommerce woo-custom-product-addons allo |
| CVE-2026-150960 | 8.5 | 2026-12-16 | Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Wp Directory Kit W |
| CVE-2026-152677 | 8.1 | 2026-12-16 | A vulnerability has been identified in Mendix Forgot Password (All versions >= V6.4.0 < V6.6.0). The Forgot Password Mod |
| CVE-2026-152983 | 8.1 | 2026-12-16 | ARTEX-Ultra through commit e71b3b3 contains an information disclosure vulnerability that allows authenticated viewer or  |
| CVE-2026-152984 | 8.8 | 2026-12-16 | ARTEX-Ultra through commit e71b3b3 contains an indirect prompt injection vulnerability that allows remote attackers to e |
| CVE-2026-153403 | 7.5 | 2026-12-16 | A vulnerability has been found in TOTOLINK EX200 V5.2.3c.7200_B20190524. This affects the function strcpy of the file cs |
| CVE-2026-153404 | 7.5 | 2026-12-16 | A vulnerability was found in TOTOLINK EX200 5.2.3c.7200_B20190524. This impacts the function get_action of the file /bin |
| CVE-2026-153405 | 10.0 | 2026-12-16 | A vulnerability was determined in Tenda AC18 15.03.05.19. Affected is the function tpi_set_user_policy of the component  |
| CVE-2026-154124 | 7.7 | 2026-12-16 | A flaw was found in the Tempo Operator for Red Hat OpenShift distributed tracing. When the operator's Subscription is co |
| CVE-2026-154161 | 8.1 | 2026-12-16 | Valve Source SDK 2013 before commit f7095e3 contains an incorrect authorization vulnerability in the CC_Ent_Create handl |
| CVE-2026-154162 | 9.8 | 2026-12-16 | aprsc 2.0.20 before 3.0.2 contains a heap-based out-of-bounds write in filter_parse_one_callsignset() that allows unauth |
| CVE-2026-154164 | 7.5 | 2026-12-16 | freeDiameter before 2.0.0 contains an uncontrolled recursion vulnerability in the grouped AVP dictionary parser in libfd |
| CVE-2026-154165 | 8.2 | 2026-12-16 | libexpat through 2.11.0 contains an out-of-bounds write vulnerability in doProlog() in lib/xmlparse.c because external e |
| CVE-2026-154172 | 8.3 | 2026-12-16 | xyOps before 1.1.21 contains a mass assignment vulnerability in the api_user_settings handler in lib/api/user.js that fa |
| CVE-2026-154202 | 7.5 | 2026-12-16 | venomous-maker Grav before 1.19.3 contains an uncontrolled recursion vulnerability in XmlParser.element(), YamlParser.fl |
| CVE-2026-145678 | 9.1 | 2026-12-16 | In PgBouncer 1.6.0 through 1.26.1, when auth_query returns a NULL password for a user, the string "md5" is stored as tha |
| CVE-2026-145679 | 9.8 | 2026-12-16 | In PgBouncer 1.25.0 through 1.26.1, with auth_type = hba and an HBA file containing ldap rules for non-replication conne |
| CVE-2026-145680 | 9.8 | 2026-12-16 | PgBouncer before 1.26.2 accepts a SCRAM login with an empty password for users whose stored password is empty. This incl |
| CVE-2026-145681 | 8.5 | 2026-12-16 | In PgBouncer 1.21.0 through 1.26.1, with prepared statement support enabled, an out-of-memory error while handling a Par |
| CVE-2026-145682 | 8.8 | 2026-12-16 | When auth_query is used, PgBouncer before 1.26.2 resumes a client's login before unlinking it from the auth_user server  |
| CVE-2026-145683 | 9.9 | 2026-12-16 | In transaction and statement pooling mode, PgBouncer before 1.26.2 can release a server connection back to the pool whil |
| CVE-2026-145684 | 8.4 | 2026-12-16 | When a database is killed, using KILL or by removing it from the configuration and reloading, PgBouncer before 1.26.2 ca |
| CVE-2026-145686 | 7.5 | 2026-12-16 | An unauthenticated remote attacker can make PgBouncer before 1.26.2 unresponsive for all clients, or crash it, by sendin |
| CVE-2026-153406 | 10.0 | 2026-12-16 | A vulnerability was identified in TOTOLINK EX200 5.2.3c.7200_B20190524. Affected by this vulnerability is the function s |
| CVE-2026-154228 | 8.8 | 2026-12-16 | UrBackup Server before 2.5.39 contains an OS command injection vulnerability that allows unauthenticated adjacent-networ |
| CVE-2026-73689 | 9.1 | 2026-12-16 | ICTBroadcast before 7.3.01 contains an unauthenticated SQL injection vulnerability in the response.php delivery and inbo |
| CVE-2026-73690 | 7.2 | 2026-12-16 | ICTBroadcast before 7.3.01 contains a PHP code injection vulnerability in node.php and trunk.php that allows authenticat |
| CVE-2026-73691 | 7.2 | 2026-12-16 | ICTBroadcast before 7.3.01 contains an OS command injection vulnerability that allows authenticated administrators to ex |
| CVE-2026-112711 | 7.8 | 2026-12-16 | A local privilege escalation vulnerability in a driver configuration involving lvalarmk.sys may allow a local authentica |
| CVE-2026-125639 | 8.1 | 2026-12-16 | Improper validation of unsafe equivalence in input vulnerability in Progress MOVEit Transfer.

This issue affects MOVEit |
| CVE-2026-125641 | 7.5 | 2026-12-16 | Allocation of resources without limits or throttling vulnerability in Progress MOVEit Transfer.

This issue affects MOVE |
| CVE-2026-125642 | 7.5 | 2026-12-16 | Improper Session Invalidation vulnerability in Progress MOVEit Transfer.

This issue affects MOVEit Transfer: before 202 |
| CVE-2026-125643 | 7.4 | 2026-12-16 | Improper certificate validation vulnerability in Progress MOVEit Transfer.

This issue affects MOVEit Transfer: before 2 |
| CVE-2026-125644 | 7.1 | 2026-12-16 | Missing critical step in authentication vulnerability in Progress MOVEit Transfer.

This issue affects MOVEit Transfer:  |
| CVE-2026-125645 | 8.1 | 2026-12-16 | Reliance on reverse DNS resolution for a Security-Critical action vulnerability in Progress MOVEit Transfer.

This issue |
| CVE-2026-125646 | 7.5 | 2026-12-16 | Missing critical step in authentication vulnerability in Progress MOVEit Transfer.

This issue affects MOVEit Transfer:  |
| CVE-2026-125647 | 7.5 | 2026-12-16 | Improper Session Invalidation vulnerability in Progress MOVEit Transfer.

This issue affects MOVEit Transfer: before 202 |
| CVE-2026-125648 | 8.1 | 2026-12-16 | Improper validation of unsafe equivalence in input vulnerability in Progress MOVEit Transfer.

This issue affects MOVEit |
| CVE-2026-125649 | 8.8 | 2026-12-16 | Improper neutralization of input during web page generation ('cross-site scripting') vulnerability in Progress MOVEit Tr |
| CVE-2026-126341 | 7.1 | 2026-12-16 | A potential vulnerability was reported in the Lenovo Smart Paper Android application that could allow a third-party appl |
| CVE-2026-131524 | 10.0 | 2026-12-16 | A vulnerability in the VPN web server of Cisco Secure Firewall Adaptive Security Appliance (ASA) Software and Cisco Secu |
| CVE-2026-131525 | 7.4 | 2026-12-16 | A vulnerability in the remote access SSL VPN user authentication process of Cisco Secure Firewall ASA Software and Cisco |
| CVE-2026-86001 | 7.5 | 2026-12-16 | EleSync's web dashboard serves static assets without checking that the resolved file path stays within the assets direct |
| CVE-2026-146567 | 7.8 | 2026-12-16 | A flaw was found in SSSD. This flaw allows privilege escalation to root on host systems configured with the Microsoft En |
| CVE-2026-154139 | 9.6 | 2026-12-16 | A vulnerability was identified in Tenda AC6 15.03.05.16. The impacted element is the function R7WebsSecurityHandler of t |
| CVE-2026-154140 | 9.8 | 2026-12-16 | A security flaw has been discovered in Tenda AC18 15.03.05.05. This affects the function formGetPortStatus of the file / |
| CVE-2026-154227 | 8.5 | 2026-12-16 | Source review identified potential unauthorized control of shared Kafka eventing infrastructure through KnativeKafka res |
| CVE-2026-154347 | 7.5 | 2026-12-16 | fast-csv and @fast-csv/parse before 5.0.9 contain an inefficient algorithmic complexity vulnerability in CsvParserStream |
| CVE-2026-154351 | 7.8 | 2026-12-16 | nhwcodec through 0.3.7+5 contains a heap-based buffer overflow in decode_image() in decoder/nhw_decoder.c that allows at |
| CVE-2026-154353 | 7.8 | 2026-12-16 | xpopple through 3.04+git20260802 contains a heap-based buffer overflow in XPDFCore::updateTileData() that allows attacke |
| CVE-2026-154354 | 7.8 | 2026-12-16 | nomarch through 1.4 contains an out-of-bounds write vulnerability in readlzw.c that allows attackers to corrupt memory b |
| CVE-2026-154365 | 8.8 | 2026-12-16 | Many Notes before 0.19.0 contains an improper authentication vulnerability in OAuthController::store() that links OAuth  |
| CVE-2026-154368 | 8.1 | 2026-12-16 | FeatBit before 6.1.3 contains an authorization bypass vulnerability in DefaultPermissionChecker.IsGrantedAsync() that re |
| CVE-2026-154369 | 7.3 | 2026-12-16 | LibreCrawl before 2.70 contains an authorization bypass vulnerability in crawl history endpoints in main.py that skips o |
| CVE-2026-154373 | 8.8 | 2026-12-16 | Worklenz before 3.3.0 contains an sql injection vulnerability in PtTaskStatusesController.updateName that allows authent |
| CVE-2026-154382 | 7.5 | 2026-12-16 | Monibuca through 5.1.6 contains a path traversal vulnerability in the LogRotate plugin log download API that allows unau |
| CVE-2026-154385 | 7.5 | 2026-12-16 | Buildbot through 4.4.0rc1 contains an improper removal of sensitive information vulnerability that allows users with bui |
| CVE-2026-154389 | 7.2 | 2026-12-16 | nopCommerce 4.70.0 through 5.00.2 contains an incorrect authorization vulnerability in ImportManager.ImportCustomersFrom |
| CVE-2026-85466 | 7.7 | 2026-12-16 | A flaw was found in quay-bridge-operator. A low-privileged tenant can exploit this by manipulating a Build object's anno |

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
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
| CVE-2026-142119 | ONLYOFFICE / Workspace | 2026-12-15 | 2026-12-18 | Unknown |
| CVE-2026-123903 | Broadcom / VMware vCenter Server | 2026-12-15 | 2026-12-18 | Unknown |
| CVE-2026-140097 | Vite / Vite | 2026-12-11 | 2026-12-14 | Unknown |
| CVE-2026-136858 | JetBrains / TeamCity | 2026-12-10 | 2026-12-13 | Unknown |
| CVE-2026-147577 | Fortinet / FortiAnalyzer and FortiManager | 2026-12-10 | 2026-12-13 | Unknown |
| CVE-2026-0342 | Palo Alto Networks / PAN-OS | 2026-12-10 | 2026-12-24 | Unknown |
| CVE-2026-105519 | Microsoft / Windows | 2026-12-10 | 2026-12-13 | Unknown |
| CVE-2026-23871 | Meta Platforms / WhatsApp | 2026-12-09 | 2026-12-23 | Unknown |
| CVE-2026-52910 | Linux / Kernel | 2026-12-09 | 2026-12-12 | Unknown |
| CVE-2026-142748 | Microsoft / .NET Framework | 2026-12-09 | 2026-12-12 | Known |
| CVE-2026-145717 | F5 / BIG-IP APM | 2026-12-09 | 2026-12-12 | Unknown |
| CVE-2026-144435 | F5 / AI Guardrails and Red Team | 2026-12-09 | 2026-12-23 | Unknown |
| CVE-2026-131530 | Cisco / Secure Email Gateway | 2026-12-09 | 2026-12-12 | Unknown |

---

*Total entries in CISA KEV catalog: 1849*