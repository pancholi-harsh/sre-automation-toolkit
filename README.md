🛠️ SRE Automation & Observability Toolkit

A modular suite of Python and Bash infrastructure automation utilities built in an Ubuntu Server lab environment. Designed to simulate real-world Site Reliability Engineering (SRE) workflows—focusing on failure-mode detection, defensive scripting, automated remediation, and cloud hygiene.

📂 Repository Overview


#	Tool	Stack	Status	Core SRE Concept
01
	Log Parser	Python (re, collections, json)	✅ Completed	Anomaly detection & structured incident reporting
02
	API Health Monitor	Python (requests, urllib3, smtplib)	✅ Completed	Synthetics, exponential backoff & SLA latency tracking
03
	Disk & Inode Cleaner	Bash (df, du, lsof, cron)	🚧 In Progress	Filesystem hygiene & open file descriptor safety
04
	SSL/TLS Expiry Checker	Python (ssl, socket, cryptography)	🚧 In Progress	X.509 certificate auditing & proactive alerting
05
	Service Self-Healer	Bash (systemd, journalctl, ss)	🚧 In Progress	Automated remediation & restart circuit-breakers
06
	Cloud Resource Sweeper	Python (boto3, argparse)	🚧 In Progress	FinOps cost optimization & dry-run safety flags


🚀 Quick Start & Usage


Prerequisites

• OS: Linux (Tested on Ubuntu Server 24.04 LTS)
• Python: 3.10+ (pip install requests cryptography boto3)
• Permissions: sudo privileges required for systemd and /var/log operations

Example: Running the Log Parser

bash
cd 01-log-parser
python3 log_parser.py --file sample.log --threshold 500 --output report.json
Use code with caution.

Example: Running the API Health Monitor

bash
cd 02-api-health-monitor
python3 api_monitor.py --config config.json --retries 3
Use code with caution.

🛡️ Engineering Principles & Guardrails

Every script in this repository is built around production safety practices:
• Zero-Touch Dry Runs: Destructive cleanup scripts default to --audit / dry-run mode before executing deletions.
• Descriptor Verification: Log rotation and cleanup utilities check lsof to ensure active processes do not lose file handles.
• Circuit-Breaker Logic: Auto-restart watchdogs enforce cooldown timers to prevent infinite crash-loop CPU spikes.

👨‍💻 Author

Built as part of a continuous hands-on infrastructure and reliability engineering lab.