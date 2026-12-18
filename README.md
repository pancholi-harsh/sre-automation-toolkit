🛠️ SRE Automation & Observability Toolkit

A modular suite of Python and Bash infrastructure reliability utilities engineered in an Ubuntu Server 24.04 LTS lab environment. This repository demonstrates defensive systems programming, automated failure-mode remediation, low-level Linux diagnostics, and cloud FinOps hygiene.

🏗️ System Architecture & Design Philosophy

Rather than ad-hoc one-liners, every utility in this toolkit adheres to strict production reliability guardrails:
+-----------------------------------------------------------------------+

|                     OBSERVABILITY & DETECTION                         |
|  [01. Log Parser] ---> [02. API Monitor] ---> [04. SSL/TLS Auditor]   |
+-----------------------------------+-----------------------------------+
                                    | (Triggers Alert / Threshold)
                                    v
+-----------------------------------------------------------------------+

|                   AUTOMATED REMEDIATION & HYGIENE                     |
|  [03. Disk/Inode Cleaner]  [05. Service Self-Healer]  [06. FinOps]    |
+-----------------------------------------------------------------------+

• Idempotency & Non-Destructive Defaults: All state-mutating scripts default to --dry-run / --audit mode and require explicit --execute flags to modify filesystems or cloud resources.
• Kernel & Descriptor Safety: Filesystem cleanup tools inspect active kernel file descriptors via lsof before unlinking files to prevent silent disk-space leaks ((deleted) open handles).
• Cascading Failure Prevention: Auto-remediation daemons implement state-file cooldowns (circuit breakers) and exponential backoff to avoid CPU starvation during crash loops.
• Structured Telemetry: Tools emit machine-readable JSON alongside human-readable CLI logs for seamless ingestion into downstream alerting pipelines.

📂 Project Index & Deep-Dive Runbooks

Click any project title below to view its dedicated Engineering Runbook, CLI flags, edge-case handling, and sample execution logs.

ID	Project Runbook	Primary Stack & Internals	Failure Mode Addressed	Status
01
	High-Throughput Log Parser	Python (re, collections, mmap, json)	Silent HTTP 5xx spikes & multi-GB log triage bottlenecks	✅ Active
02
	API Health & Latency Monitor	Python (requests, urllib3, smtplib, time)	Transient network blips, TLS degradation & SLA latency breaches	✅ Active
03
	Disk Space & Inode Cleaner	Bash (df -i, du, find, lsof, logrotate)	Filesystem saturation & inode exhaustion (ENOSPC)	🚧 Building
04
	SSL/TLS Certificate Auditor	Python (ssl, socket, cryptography, OpenSSL)	Outages caused by expired X.509 certs or SAN mismatches	🚧 Building
05
	Automated Service Self-Healer	Bash (systemd, journalctl, ss, pgrep)	Hung background daemons & unrecovered TCP socket drops	🚧 Building
06
	Cloud Cost & Stale Sweeper	Python (boto3, ec2, elbv2, cloudwatch)	Orphaned EBS volumes, unassociated EIPs & zombie cloud spend	🚧 Building
07
	Network Socket & Packet Diag	Bash (ss, tcpdump, dig, ip route)	DNS resolution failures, port conflicts & dropped packets	✅ Active


⚙️ Lab Environment & Cross-Platform Setup

• Target Runtime: Ubuntu Server 24.04 LTS (VMware Workstation Lab)
• Python Version: Python 3.10+ (Standard library prioritized; minimal external dependencies)
• Line-Ending Enforcement: Configured via .gitattributes (eol=lf) to guarantee POSIX compliance when authoring on Windows and deploying to Linux.
bash
# Clone repository and verify POSIX permissions
git clone https://github.com/YOUR_USERNAME/automation-toolkit.git
cd automation-toolkit
chmod +x */*.sh
Use code with caution.