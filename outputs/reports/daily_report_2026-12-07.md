# Vulnerability Intelligence Report

**Date:** 2026-12-07  
**Generated:** 2026-12-07T21:25:57Z  

---

## Executive Summary

Our environment faces critical exposure across 212 high-severity CVEs, including five CVSS 10.0 vulnerabilities in Edimax BR-6288ACL routers enabling remote code execution. Linux kernel vulnerabilities affecting memory safety and privilege escalation add further risk. Most urgently, CVE-2026-145693 targeting Microsoft Exchange Server is actively exploited in the wild and listed in CISA's Known Exploited Vulnerabilities catalog with a remediation deadline of December 10, 2026. Seven new KEV entries in the past week signal an escalating threat environment. Immediate prioritization of Exchange patching and network device hardening is essential to protect business operations.

---

## Risk Narrative

The current threat landscape reflects active exploitation of enterprise platforms, with CISA's addition of seven vulnerabilities in one week indicating heightened attacker activity. The confirmed exploitation of a Microsoft Exchange Server XSS vulnerability poses direct risk of credential theft, session hijacking, and lateral movement within corporate networks. CVSS 10.0 flaws in Edimax routers represent perimeter-level compromise risk, potentially enabling attackers to pivot into internal infrastructure. Linux kernel vulnerabilities further expand the attack surface across server and cloud workloads. Combined, these exposures threaten data confidentiality, operational continuity, and regulatory compliance, with potential financial and reputational consequences if exploited before remediation is completed.

---

## Prioritized Action Items

1. Patch Microsoft Exchange Server CVE-2026-145693 immediately to meet the CISA KEV remediation deadline of December 10, 2026.
2. Apply firmware updates or isolate all Edimax BR-6288ACL 1.12 devices to remediate five CVSS 10.0 remote code execution vulnerabilities.
3. Audit and patch all Linux kernel systems affected by the four CVSS 7.8 vulnerabilities involving memory corruption and privilege escalation.
4. Review and remediate all seven newly added CISA KEV entries, including Microsoft Azure APIM, Ping Identity PingIDM, and Acronis Backup vulnerabilities.
5. Establish an accelerated patch management cadence to address the remaining high-severity CVE backlog of 212 vulnerabilities within 30 days.

---

## High Severity CVEs (CVSS ≥ 7.0)

| CVE ID | CVSS | Published | Description |
|--------|------|-----------|-------------|
| CVE-2026-145767 | 10.0 | 2026-12-07 | A vulnerability has been found in Edimax BR-6288ACL 1.12. Impacted is the function formAccept of the file /goform/formAc |
| CVE-2026-145768 | 10.0 | 2026-12-07 | A vulnerability was found in Edimax BR-6288ACL 1.12. The affected element is an unknown function of the file /goform/for |
| CVE-2026-145769 | 10.0 | 2026-12-07 | A vulnerability was determined in Edimax BR-6288ACL up to 1.12. The impacted element is an unknown function of the file  |
| CVE-2026-145770 | 10.0 | 2026-12-07 | A vulnerability was identified in Edimax BR-6288ACL 1.12. This affects the function formWlbasic of the file /goform/form |
| CVE-2026-145771 | 10.0 | 2026-12-07 | A security flaw has been discovered in Edimax BR-6288ACL up to 1.12. This impacts the function wlgetHiddenSSIDinfo5g of  |
| CVE-2026-143466 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

ipv6: Remove IPV6_ADDRFORM.

Recently, IPV6_ADDRFOR |
| CVE-2026-143471 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

ipvs: fix problems during connection deletion

Sash |
| CVE-2026-143475 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

accel/rocket: Fix drm_mm UAF on close vs in-flight  |
| CVE-2026-143477 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

ext4: fix OOB memmove in ext4_xattr_set_entry

A co |
| CVE-2026-143480 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

KEYS: Fix userspace buffer overflow in keyctl_pkey_ |
| CVE-2026-143483 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

ALSA: timer: Protect the slave instance flags with  |
| CVE-2026-143489 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

i915/vma: use kfree_rcu to make sure vma are freed  |
| CVE-2026-143493 | 7.1 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

tracing: Take trace_access_lock() in tracing_buffer |
| CVE-2026-143499 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

tracing/user_events: Don't free an event that a dyn |
| CVE-2026-143506 | 8.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

smb: client: do not let the server grow a write sub |
| CVE-2026-143507 | 7.5 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

scsi: target: iscsi: Check for existing sessions on |
| CVE-2026-143510 | 7.5 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

nvmet: zero the entire Get Log Page transfer buffer |
| CVE-2026-143517 | 7.5 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

nvme: stop asynchronous event work before ANA teard |
| CVE-2026-143522 | 9.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

net: prevent receive header offset overflow during  |
| CVE-2026-143527 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

xfs: break layouts before swapping extents

XFS_IOC |
| CVE-2026-143528 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

xarray: fix index jumping backwards in xas_find()

 |
| CVE-2026-143532 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

tcp: Fix the SO_REUSEPORT bind cache admitting a co |
| CVE-2026-143534 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

sctp: do not free a new asoc peeled off while sendm |
| CVE-2026-143540 | 8.2 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

scsi: sd_zbc: Cap zone report count by buffer size
 |
| CVE-2026-143546 | 7.3 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

riscv: mm: reserve the DTB before scanning reserved |
| CVE-2026-143551 | 9.4 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

RDMA/srpt: widen the indirect RDMA context counters |
| CVE-2026-143552 | 7.5 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

RDMA/srpt: reject zero-length buffer descriptors

s |
| CVE-2026-143554 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

RDMA/siw: Fix use-after-free in siw_mem_id2obj()

s |
| CVE-2026-143556 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

mm/mmu_gather: flush pending references early befor |
| CVE-2026-143557 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

mm/gup: limit pagecache folio refcount when grabbin |
| CVE-2026-143558 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

mm: limit pagecache folio refcount when splicing in |
| CVE-2026-143559 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

mm: limit pagecache folio refcount when mapping pag |
| CVE-2026-143561 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

mm/userfaultfd: fix PTE table overruns in UFFDIO_MO |
| CVE-2026-143568 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

mm/filemap: stop fault-around when the walk steps b |
| CVE-2026-143571 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

KVM: PPC: Book3S HV: Take SRCU read lock around kvm |
| CVE-2026-143572 | 8.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

KVM: PPC: Book3S HV: Ensure that calls to idr_alloc |
| CVE-2026-143575 | 7.1 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

ipvs: validate cport in received sync records

Loca |
| CVE-2026-143578 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

ipvs: ftp: skip conntrack templates in ip_vs_ftp_ou |
| CVE-2026-143580 | 7.0 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

net/tls: serialize context removal in tls_device_do |
| CVE-2026-143584 | 7.0 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

iommufd: fix cleanup when adding memfd folio pins f |
| CVE-2026-143598 | 7.7 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

gpio: virtio: bound the line names block by its con |
| CVE-2026-143604 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

fuse: fix possible UAF in fuse_direntplus_link()

I |
| CVE-2026-143624 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

ASoC: qcom: q6asm-dai: reject compress rings larger |
| CVE-2026-143632 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

drm/vmwgfx: validate command body sizes before pars |
| CVE-2026-143633 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

drm/vmwgfx: validate backup buffer size in command  |
| CVE-2026-143636 | 7.1 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

drm/vmwgfx: keep cursor mappings and pins with each |
| CVE-2026-143639 | 7.0 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

drm/vmwgfx: do not hand the embedded sg_table to th |
| CVE-2026-143645 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

drm/amdkfd: wait for the queue quiesce in concurren |
| CVE-2026-143646 | 7.0 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

drm/amdkfd: keep the DMA addresses of a range intac |
| CVE-2026-143647 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

drm/amdkfd: Don't reuse a VRAM page that is still r |
| CVE-2026-143650 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

drm/amdkfd: Acquire buffers in CRIU queue restore ( |
| CVE-2026-143651 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

drm/amdgpu: wait for tlb flush before freeing BO

O |
| CVE-2026-143654 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

drm/amdgpu: Fix VCE buffer size check for DPB and i |
| CVE-2026-143655 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

drm/amdgpu: fix TLB invalidation fence handling v4
 |
| CVE-2026-143661 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

drm/sched: Ensure stopped entity cannot be re-added |
| CVE-2026-143669 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

bpf: Reject kernel threads in bpf_task_work_schedul |
| CVE-2026-143718 | 7.0 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

bpf: Let the bpf_fastcall boundary cover the longes |
| CVE-2026-143724 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

ASoC: fsl_asrc_m2m: allow only one task at a time p |
| CVE-2026-143725 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

ASoC: fsl_easrc: fix context ownership on repeated  |
| CVE-2026-143726 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

ASoC: fsl_asrc: fix pair ownership on repeated or f |
| CVE-2026-143727 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

ASoC: fsl_asrc_m2m: fix out-of-bounds write when dr |
| CVE-2026-143741 | 7.0 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

net/mlx5: DR, Fix out-of-bounds write when sync to  |
| CVE-2026-143744 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

net/mlx5e: Release FIB event work flows before drop |
| CVE-2026-143754 | 9.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

net: bcm4908_enet: order the TX ring index accesses |
| CVE-2026-143755 | 8.1 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

net: bcm4908_enet: publish the buffer address befor |
| CVE-2026-143757 | 7.5 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

net: bcm4908_enet: fix the TX ring wrap

start_xmit |
| CVE-2026-143777 | 7.5 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

Bluetooth: SMP: Serialize link key updates from smp |
| CVE-2026-143786 | 8.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

scsi: lpfc: Fix race conditions in ELS retry handli |
| CVE-2026-145898 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

drm/msm/gem: Disallow nr_bos for VM_BIND contexts

 |
| CVE-2026-145903 | 7.0 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

irqchip/gic-v4: Clear the domain and fwnode pointer |
| CVE-2026-145906 | 7.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

firmware: arm_scmi: imx: Validate MISC control resp |
| CVE-2026-145907 | 7.1 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

firmware: arm_scmi: imx: Track copied syslog words
 |
| CVE-2026-145913 | 7.5 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

pNFS: avoid repeatedly cancelling I/O for the same  |
| CVE-2026-145918 | 8.8 | 2026-12-07 | In the Linux kernel, the following vulnerability has been resolved:

ksmbd: pin parent dentries in SMB2 CREATE ACL path
 |
| CVE-2026-146396 | 8.1 | 2026-12-07 | Chaterm 0.9.0 before 0.12.5 contains a path traversal vulnerability in handleDirectoryDownload that allows malicious SFT |
| CVE-2026-68592 | 7.5 | 2026-12-07 | In Modem, there is a possible out of bounds write due to a missing bounds check. This could lead to remote escalation of |
| CVE-2026-68593 | 7.5 | 2026-12-07 | In Modem, there is a possible out of bounds write due to a missing bounds check. This could lead to remote escalation of |
| CVE-2026-68594 | 7.5 | 2026-12-07 | In Modem, there is a possible out of bounds write due to a missing bounds check. This could lead to remote escalation of |
| CVE-2026-68596 | 8.4 | 2026-12-07 | In venc, there is a possible out of bounds write due to a missing bounds check. This could lead to local escalation of p |
| CVE-2026-68597 | 8.8 | 2026-12-07 | In wlan, there is a possible out of bounds write due to a missing bounds check. This could lead to remote (proximal/adja |
| CVE-2026-68599 | 8.8 | 2026-12-07 | In wlan, there is a possible out of bounds write due to a missing bounds check. This could lead to remote (proximal/adja |
| CVE-2026-68601 | 7.0 | 2026-12-07 | In wlan, there is a possible out of bounds write due to a race condition. This could lead to local escalation of privile |
| CVE-2026-68602 | 7.0 | 2026-12-07 | In wlan, there is a possible escalation of privilege due to a race condition. This could lead to local escalation of pri |
| CVE-2026-68603 | 7.8 | 2026-12-07 | In wlan, there is a possible out of bounds write due to a missing bounds check. This could lead to local escalation of p |
| CVE-2026-68604 | 8.4 | 2026-12-07 | In gpu, there is a possible memory corruption due to use after free. This could lead to local escalation of privilege wi |
| CVE-2026-68607 | 7.8 | 2026-12-07 | In wlan, there is a possible out of bounds write due to a missing bounds check. This could lead to local escalation of p |
| CVE-2026-68608 | 7.8 | 2026-12-07 | In wlan, there is a possible out of bounds write due to a missing bounds check. This could lead to local escalation of p |
| CVE-2026-68609 | 7.8 | 2026-12-07 | In wlan, there is a possible out of bounds write due to a missing bounds check. This could lead to local escalation of p |
| CVE-2026-68610 | 8.0 | 2026-12-07 | In wlan, there is a possible out of bounds write due to a missing bounds check. This could lead to remote (proximal/adja |
| CVE-2026-68611 | 7.5 | 2026-12-07 | In Modem, there is a possible out of bounds write due to a missing bounds check. This could lead to remote escalation of |
| CVE-2026-68612 | 7.5 | 2026-12-07 | In Modem, there is a possible out of bounds write due to a missing bounds check. This could lead to remote escalation of |
| CVE-2026-68615 | 7.5 | 2026-12-07 | In Modem, there is a possible out of bounds write due to a missing bounds check. This could lead to remote escalation of |
| CVE-2026-68616 | 7.5 | 2026-12-07 | In Modem, there is a possible out of bounds write due to an incorrect bounds check. This could lead to remote escalation |
| CVE-2026-68617 | 7.5 | 2026-12-07 | In Modem, there is a possible out of bounds write due to a missing bounds check. This could lead to remote escalation of |
| CVE-2026-68618 | 7.5 | 2026-12-07 | In Modem, there is a possible out of bounds write due to an incorrect bounds check. This could lead to remote escalation |
| CVE-2026-68619 | 7.5 | 2026-12-07 | In Modem, there is a possible out of bounds write due to an incorrect bounds check. This could lead to remote escalation |
| CVE-2026-68620 | 8.8 | 2026-12-07 | In wlan, there is a possible out of bounds write due to a missing bounds check. This could lead to remote (proximal/adja |
| CVE-2026-68621 | 7.0 | 2026-12-07 | In wlan, there is a possible out of bounds write due to a race condition. This could lead to local escalation of privile |
| CVE-2026-68626 | 8.4 | 2026-12-07 | In GPU pdma, there is a possible escalation of privilege due to use after free. This could lead to local escalation of p |
| CVE-2026-68629 | 8.4 | 2026-12-07 | In venc, there is a possible memory corruption due to use after free. This could lead to local escalation of privilege w |
| CVE-2026-145835 | 7.2 | 2026-12-07 | A security flaw has been discovered in Tenda AC5 03.03.14.11. This vulnerability affects unknown code of the file /cgi-b |
| CVE-2026-145836 | 7.3 | 2026-12-07 | A weakness has been identified in Tenda AC5 03.03.14.11. This issue affects some unknown processing of the file /js/aes/ |
| CVE-2026-68656 | 7.5 | 2026-12-07 | In Modem, there is a possible out of bounds write due to a missing bounds check. This could lead to remote escalation of |
| CVE-2026-68657 | 7.5 | 2026-12-07 | In Modem, there is a possible out of bounds write due to a missing bounds check. This could lead to remote escalation of |
| CVE-2026-68660 | 7.8 | 2026-12-07 | In wlan, there is a possible out of bounds write due to a race condition. This could lead to local escalation of privile |
| CVE-2026-68661 | 7.8 | 2026-12-07 | In wlan, there is a possible out of bounds write due to a missing bounds check. This could lead to local escalation of p |
| CVE-2026-68662 | 7.8 | 2026-12-07 | In wlan, there is a possible out of bounds write due to a missing bounds check. This could lead to local escalation of p |
| CVE-2026-68668 | 7.5 | 2026-12-07 | In Bluetooth service, there is a possible permission bypass due to a missing permission check. This could lead to remote |
| CVE-2026-145858 | 10.0 | 2026-12-07 | A flaw has been found in Edimax BR-6288ACL 1.12. Affected by this issue is the function mp of the file /goform/mp. Execu |
| CVE-2026-145859 | 7.5 | 2026-12-07 | A vulnerability has been found in Edimax BR-6288ACL 1.12. This affects an unknown part of the file /goform/formINTSch of |
| CVE-2026-145860 | 9.1 | 2026-12-07 | A vulnerability was found in Edimax BR-6288ACL 1.12. This vulnerability affects the function formWlSiteSurvey of the fil |
| CVE-2026-145861 | 9.9 | 2026-12-07 | A vulnerability was determined in Edimax BR-6288ACL 1.12. This issue affects some unknown processing of the file /goform |
| CVE-2026-145863 | 7.3 | 2026-12-07 | A security flaw has been discovered in itsourcecode Restaurant Management System 1.0. The affected element is an unknown |
| CVE-2026-142118 | 9.8 | 2026-12-07 | ONLYOFFICE Workspace versions 12.8.0 and earlier use a shared default key to sign authentication tokens. An unauthentica |
| CVE-2026-142119 | 9.8 | 2026-12-07 | ONLYOFFICE Workspace versions 12.8 and earlier running on Mono do not validate the integrity of ViewState data on the af |
| CVE-2026-142121 | 8.8 | 2026-12-07 | ONLYOFFICE Workspace Docker deployments version 12.8 and earlier allow the onlyoffice service account to execute service |
| CVE-2026-145867 | 7.3 | 2026-12-07 | A flaw has been found in eosphoros-ai DB-GPT up to 0.8.2. Affected is the function get_db_list/update_db_info of the fil |
| CVE-2026-145875 | 9.9 | 2026-12-07 | A vulnerability was detected in TOTOLINK LR350 9.3.5u. The impacted element is the function setModemImei of the file /ww |
| CVE-2026-146463 | 9.8 | 2026-12-07 | The Electronic Bulletin Board System developed by Excellent Infotek has an Arbitrary File Upload vulnerability. Unauthen |
| CVE-2026-125690 | 10.0 | 2026-12-07 | A chain of vulnerabilities in TeamViewer Remote,
Tensor and ONE clients could allow an unauthenticated attacker to achie |
| CVE-2026-144940 | 9.9 | 2026-12-07 | A vulnerability was determined in Tenda AC5 03.03.14.11_multi_TDE01. Affected by this issue is the function app_set_uclo |
| CVE-2026-145878 | 7.3 | 2026-12-07 | A vulnerability was found in jprocms up to 1.7.7. Affected is the function FileServiceImpl.createFile of the file /app-a |
| CVE-2026-145879 | 7.3 | 2026-12-07 | A vulnerability was determined in ngzxing IntellectKindergarten_Managamenet_System up to e01c2d383d08e78a4b96a923d6e7952 |
| CVE-2026-145882 | 7.3 | 2026-12-07 | A weakness has been identified in Zhouc02 PHP_Library_Management_System up to aa983c2944e9aba29ef6184cd685d6424c4df491.  |
| CVE-2026-145883 | 9.9 | 2026-12-07 | A security vulnerability has been detected in Tenda AC8 02.03.01.90_multi. This issue affects some unknown processing of |
| CVE-2026-115279 | 7.2 | 2026-12-07 | Mattermost versions 11.7.x <= 11.7.14, 12.0.x <= 12.0.1, 11.11.x <= 11.11.3, 11.10.x <= 11.10.4 fail to restrict the adv |
| CVE-2026-135214 | 7.5 | 2026-12-07 | A flaw was found in GStreamer's RTP JPEG 2000 depayloader in gst-plugins-good. A remote, unauthenticated attacker who ca |
| CVE-2026-135216 | 7.5 | 2026-12-07 | A flaw was found in GStreamer's robust MPEG audio (MPA-ROBUST) RTP depayloader. A remote, unauthenticated attacker who c |
| CVE-2026-135217 | 7.5 | 2026-12-07 | A flaw was found in the legacy adaptive streaming (HLS, DASH and MSS) demuxers of GStreamer's gst-plugins-bad. When proc |
| CVE-2026-145886 | 7.3 | 2026-12-07 | A vulnerability has been found in chrisvel tududi up to 1.5.0. The impacted element is the function provisionUser of the |
| CVE-2026-133538 | 9.8 | 2026-12-07 | Mogh Tech's Komodo, versions 1.13.0 through 2.3.4, ships with a published default value for the secret used to sign logi |
| CVE-2026-133539 | 9.8 | 2026-12-07 | Mogh Tech’s Komodo Periphery v1.19.5 does not require authentication on its HTTP JSON-RPC endpoint when no passkeys are  |
| CVE-2026-133540 | 8.8 | 2026-12-07 | Mogh Tech's Komodo v2.3.4 and earlier versions do not properly escape four user-supplied Deployment settings before plac |
| CVE-2026-133541 | 8.8 | 2026-12-07 | Mogh Tech's Komodo v2.3.4 and earlier versions do not properly validate the branch name passed to git when cloning a Rep |
| CVE-2026-145890 | 9.8 | 2026-12-07 | A security flaw has been discovered in D-Link DCS-6501LH 3.03.02. Affected by this vulnerability is the function RTSPSer |
| CVE-2026-145892 | 10.0 | 2026-12-07 | A security vulnerability has been detected in D-Link DCS-6501LH 3.03.02. This affects the function ValidateAuthorization |
| CVE-2026-145893 | 10.0 | 2026-12-07 | A vulnerability was detected in D-Link DCS-6501LH 3.03.02. This vulnerability affects the function ExecuteOneAccept of t |
| CVE-2026-145894 | 10.0 | 2026-12-07 | A flaw has been found in D-Link DCS-6501LH 3.03.02. This issue affects the function GetContentlen of the file aoni_ipc o |
| CVE-2026-146578 | 7.1 | 2026-12-07 | Buggregator Trap before 1.26.0 contains a cross-site WebSocket hijacking vulnerability that allows remote attackers to a |
| CVE-2026-146596 | 8.1 | 2026-12-07 | Chaterm 0.9.0 before 0.12.6 contains a path traversal vulnerability in handleCrossTransfer that allows malicious SFTP se |
| CVE-2026-146601 | 8.1 | 2026-12-07 | isomorphic-git before 1.45.1 contains an arbitrary file deletion vulnerability in applyTreeChanges that allows attackers |
| CVE-2026-146602 | 7.5 | 2026-12-07 | CRMEB 5.2.0 through 6.0.0 contains an unauthenticated path traversal vulnerability in the POST /api/image_base64 endpoin |
| CVE-2026-146603 | 8.2 | 2026-12-07 | CRMEB 4.4.2 through 6.0.0 contains an authentication bypass in the customer service login that only verifies passwords w |
| CVE-2026-146604 | 7.5 | 2026-12-07 | CRMEB 4.4.2 through 6.0.0 contains an unauthenticated sql injection vulnerability in the GET /api/store_list endpoint vi |
| CVE-2026-146607 | 7.4 | 2026-12-07 | iFlytek SkillHub 0.2.4 through 0.2.30 lacks brute-force protection on 6-digit password reset codes, allowing unauthentic |
| CVE-2026-146608 | 8.8 | 2026-12-07 | DooTask 0.4.0 through 1.11.0 contains a path traversal vulnerability in FileController::content__office that allows auth |
| CVE-2026-146610 | 8.1 | 2026-12-07 | DooTask 0.25.39 through 1.11.0 contains a session token forgery vulnerability that allows attackers to impersonate users |
| CVE-2026-146633 | 8.1 | 2026-12-07 | supertokens-golang before 0.26.1 contains an authentication bypass vulnerability in oauth2_GetUserInfo that verifies OID |
| CVE-2026-146634 | 8.1 | 2026-12-07 | supertokens-node before 22.1.2, 23.1.1, and 24.0.4 contains an open redirect vulnerability in appleRedirectHandlerPOST t |
| CVE-2026-146635 | 8.1 | 2026-12-07 | supertokens-python before 0.29.3, 0.30.4, and 0.31.4 contains an open redirect vulnerability in apple_redirect_handler_p |
| CVE-2026-146636 | 8.1 | 2026-12-07 | supertokens-golang before 0.26.1 contains an open redirect vulnerability in appleRedirectHandlerPOST that allows unauthe |
| CVE-2026-146655 | 8.8 | 2026-12-07 | Gramps Web API from 0.3.0 before 3.21.1 contains a path traversal vulnerability in upload_file_local() that allows authe |
| CVE-2026-146658 | 7.5 | 2026-12-07 | Banana Slides through 0.4.0 contains a path traversal vulnerability in convert_mineru_path_to_local() that allows unauth |
| CVE-2026-146659 | 7.8 | 2026-12-07 | Asari before 2.1.14 contains an unsafe deserialization vulnerability that allows attackers to execute code by supplying  |
| CVE-2026-146660 | 7.8 | 2026-12-07 | cogent3 before 2026.12.6 contains a code injection vulnerability that allows attackers to execute code by placing Python |
| CVE-2026-146661 | 7.8 | 2026-12-07 | chessimg2pos from 0.2.0 before 0.2.1 contains an insecure deserialization vulnerability that allows attackers to execute |
| CVE-2026-146662 | 7.8 | 2026-12-07 | asammdf GUI before 8.8.34 contains a code execution vulnerability that allows local attackers to run code by supplying c |
| CVE-2026-146663 | 7.8 | 2026-12-07 | mapdl-archive from 0.2.5 before 0.5.0 contains an insecure deserialization vulnerability that allows attackers to execut |
| CVE-2026-146666 | 8.8 | 2026-12-07 | SEOChecker for Umbraco CMS 13.0.0 through 13.6.2 contains a path traversal vulnerability that allows authenticated backo |
| CVE-2026-146675 | 8.0 | 2026-12-07 | In JetBrains YouTrack before 2026.3.21046, privilege escalation from project administrator to system administrator was p |
| CVE-2026-146676 | 8.0 | 2026-12-07 | In JetBrains YouTrack before 2026.3.21046, privilege escalation was possible via user email management |
| CVE-2026-146677 | 8.5 | 2026-12-07 | In JetBrains YouTrack before 2026.3.21046, improper authorization in user merging allowed privilege escalation to system |
| CVE-2026-61727 | 7.5 | 2026-12-07 | xmloxide is a pure Rust reimplementation of libxml2. Prior to 0.4.4, the DTD parser in src/validation/dtd.rs processes < |
| CVE-2026-124042 | 8.3 | 2026-12-07 | In Progress WhatsUp Gold versions prior to 26.1.0, multiple DOM-based cross-site scripting (XSS) vulnerabilities exist i |
| CVE-2026-124043 | 7.0 | 2026-12-07 | In Progress WhatsUp Gold versions prior to 26.1.0, multiple stored cross-site scripting (XSS) vulnerabilities exist in t |
| CVE-2026-124044 | 7.0 | 2026-12-07 | In Progress WhatsUp Gold versions prior to 26.1.0, multiple stored cross-site scripting (XSS) vulnerabilities exist in t |
| CVE-2026-124046 | 7.0 | 2026-12-07 | In Progress WhatsUp Gold versions prior to 26.1.0, a cross-site scripting (XSS) vulnerability exists in the web console. |
| CVE-2026-124048 | 9.8 | 2026-12-07 | In Progress WhatsUp Gold versions prior to 26.1.0, an insecure deserialization vulnerability exists in a network service |
| CVE-2026-124049 | 8.0 | 2026-12-07 | In Progress WhatsUp Gold versions prior to 26.1.0, a missing authentication vulnerability exists in a network service. A |
| CVE-2026-124055 | 7.0 | 2026-12-07 | In Progress WhatsUp Gold versions prior to 26.1.0, an authorization vulnerability exists in the web API. An authenticate |
| CVE-2026-146705 | 7.8 | 2026-12-07 | Tavotsu basesec before 0.2.1 contains a code execution vulnerability that allows attackers to run JavaScript by placing  |
| CVE-2026-109872 | 7.5 | 2026-12-07 | The ThemeREX Addons plugin for WordPress is vulnerable to Directory Traversal in all versions up to, and including, 2.48 |
| CVE-2026-110781 | 8.8 | 2026-12-07 | ESPHome is a system to control microcontrollers remotely through Home Automation systems. Prior to 2026.7.3, the captive |
| CVE-2026-138296 | 7.8 | 2026-12-07 | 7-Zip before 21.02, p7zip 16.02, and p7zip-project p7zip through 17.06 contain a heap-based buffer overflow in CHandler: |
| CVE-2026-139947 | 7.8 | 2026-12-07 | 7-Zip before 21.02, p7zip 16.02, and p7zip-project p7zip through 17.06 contain a heap-based buffer overflow in CHandler: |
| CVE-2026-139995 | 7.5 | 2026-12-07 | React Router is a router for React. From 7.0.0 until 7.18.5 and 8.5.1, React Router applications performing server-side  |
| CVE-2026-146750 | 9.4 | 2026-12-07 | GuppY before 6.00.23 contains an authentication bypass vulnerability in admin/editors/upload/upload.php that allows unau |
| CVE-2026-146751 | 8.1 | 2026-12-07 | GuppY before 6.00.23 contains an authentication bypass vulnerability in isAdmin() in inc/func_boxes.php that compares vi |
| CVE-2026-65152 | 8.8 | 2026-12-07 | NVIDIA GPU Display Driver for Linux contains a vulnerability in its kernel-mode driver where a local,  unprivileged atta |
| CVE-2026-84991 | 7.5 | 2026-12-07 | whatsapp-api-js is a TypeScript server agnostic Whatsapp's Official API framework. Prior to 6.2.2, the node:http and ver |
| CVE-2026-85281 | 7.5 | 2026-12-07 | express-restify-mongoose is a library for exposing Mongoose databases through REST APIs. Prior to 9.0.13, HTTP query par |
| CVE-2026-88990 | 7.2 | 2026-12-07 | Silverstripe Advanced Workflow is a highly configurable step-based workflow module. Prior to 6.4.6 and 7.2.4, the email  |
| CVE-2026-88991 | 8.8 | 2026-12-07 | Silverstripe UserForms provides a visual form builder for the Silverstripe CMS. Prior to 6.4.10 and 7.1.4, the email sub |
| CVE-2026-97388 | 10.0 | 2026-12-07 | The Syliud PayPal Plugin is the Sylius Core Team’s plugin for the PayPal Commerce Platform. Prior to 1.7.9 and 2.0.11, t |
| CVE-2026-115875 | 8.2 | 2026-12-07 | EverOS is a memory runtime for agents. Prior to 1.1.4 and 1.2.1, the document create and replace routes POST /knowledge/ |
| CVE-2026-130001 | 9.8 | 2026-12-07 | Mustache for Ruby is a logic-less template library for Ruby. Prior to 1.1.3, an attacker who controls a template string  |
| CVE-2026-145693 | 9.3 | 2026-12-07 | Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Exchange Server allows |
| CVE-2026-146752 | 7.5 | 2026-12-07 | Sleede Fab-manager 5.5.0 before 6.6.0 contains an sql injection vulnerability that allows unauthenticated attackers to i |
| CVE-2026-146754 | 7.5 | 2026-12-07 | tgt through 1.0.99 contains an uninitialized memory disclosure vulnerability that allows logged-in iSCSI initiators to r |
| CVE-2026-146755 | 7.5 | 2026-12-07 | tgt through 1.0.99 contains an integer overflow in iscsi_scsi_cmd_rx_start() that stores Expected Data Transfer Length i |
| CVE-2026-146756 | 8.1 | 2026-12-07 | ser2net from 4.2.1 before 4.6.10 contains a format string vulnerability that allows admin port clients to control contro |
| CVE-2026-146757 | 8.0 | 2026-12-07 | BlueKitchen BTstack through 1.8.3 contains a heap-based buffer overflow in the AVRCP controller parser in src/classic/av |
| CVE-2026-146758 | 7.4 | 2026-12-07 | OneDev before 17.2.5 contains an authentication bypass vulnerability that lets attackers holding a user's password skip  |
| CVE-2026-28654 | 8.4 | 2026-12-07 | In multiple locations, there is a possible permission bypass due to a logic error in the code. This could lead to local  |
| CVE-2026-49916 | 8.4 | 2026-12-07 | In getAndDispatchInitialValue of CarPropertyService.java, there is a possible permission bypass due to a confused deputy |
| CVE-2026-58860 | 8.4 | 2026-12-07 | In MediaBuffer of MediaBuffer.h, there is a possible way to cause a heap out of bounds write due to a heap buffer overfl |
| CVE-2026-58909 | 8.4 | 2026-12-07 | In pinItem of DockViewModel.kt, there is a possible permission bypass due to a confused deputy. This could lead to local |
| CVE-2026-58922 | 9.8 | 2026-12-07 | In multiple locations, there is a possible way to bypass mTLS authentication due to a parser asymmetry. This could lead  |
| CVE-2026-59054 | 8.4 | 2026-12-07 | In updateWindowHandlesForDisplayLocked of InputDispatcher.cpp, there is a possible way to bypass untrusted touch occlusi |
| CVE-2026-59055 | 8.4 | 2026-12-07 | In multiple functions of MediaCommunicationService.java, there is a possible way to bypass Private Compute Core sandbox  |
| CVE-2026-59972 | 8.1 | 2026-12-07 | unzipper is a cross-platform Node.js ZIP extraction library using streams. Prior to 0.12.4, lib/extract.js and lib/Open/ |
| CVE-2026-81193 | 7.5 | 2026-12-07 | phonenumbers is a Go port of Google's libphonenumber library. Prior to 1.8.1 and 2.0.4, Parse and related entry points c |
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

---

## CISA KEV New Entries (Last 7 Days)

| CVE ID | Vendor / Product | Date Added | Due Date | Ransomware |
|--------|-----------------|------------|----------|------------|
| CVE-2026-145693 | Microsoft / Exchange Server | 2026-12-07 | 2026-12-10 | Unknown |
| CVE-2026-139934 | Microsoft / Azure API Management (APIM) | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-80325 | Ping Identity / PingIDM | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-80326 | Ping Identity / PingIDM | 2026-12-04 | 2026-12-07 | Unknown |
| CVE-2026-87887 | Acronis / Acronis Backup | 2026-12-03 | 2026-12-17 | Unknown |
| CVE-2026-125160 | TYPO3 / TYPO3 CMS | 2026-11-30 | 2026-12-14 | Unknown |
| CVE-2026-61500 | Rejetto / HTTP File Server (HFS) | 2026-11-30 | 2026-12-03 | Unknown |

---

*Total entries in CISA KEV catalog: 1815*