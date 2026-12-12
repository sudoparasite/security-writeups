# Linux Privilege Escalation: Automation

## Overview

Build on Linux privilege escalation skills: automate enumeration and use public exploits.

## What I Learned

Demonstrate privilege escalation enumeration using automated tools
Demonstrate privilege escalation techniques using public exploits

## Exercises

### Exercise 1 — [Automated Enumeration Tools]

**Q1.** Run Linux Exploit Suggester to enumerate the target host. What CVE is listed as the first Possible Exploit the target is vulnerable to?
**Answer:** CVE-2025-32463

### Exercise 2 — [Privilege Escalation: Public Exploits]

**Q1.** Exploit the previously identified vulnerability. What is the content of /root/flag.txt?
**Answer:** THM{splo1ts-r-public}

### Exercise 3 — [pspy - Unprivileged Process Monitoring]

**Q1.** What is the full path of the script vulnerable to privilege escalation?
**Answer:** /var/local/syslog-backup.sh

**Q2.** What is the flag in /root/flag.txt?
**Answer:** THM{getting-root-with-pspy}

### Exercise 4 — [Privilege Escalation: Capabilities]

**Q1.**  What are the contents of /home/frank/flag.txt?
**Answer:** THM{Frank_Pwned_Privesc}

**Q2.** What are the contents of /root/flag.txt?
**Answer:** THM{Priv_Ch@l_D0ne}

### Exercise 5 — [Privilege Escalation: Cron Jobs]

**Q1.** What is the full path of the cron job that can be exploited?
**Answer:** /etc/cron.d/cleanup

**Q2.** What are the contents of /root/flag.txt?
**Answer:** THM{g0t-r00t-from-cr0n}

### Exercise 6 — [Privilege Escalation: NFS]

**Q1.** What is the full path of the mountable share?
**Answer:** /opt/nfs

**Q2.** What are the contents of /root/flag.txt?
**Answer:** THM{exports-r00T-nfs}

## Key Takeaways

Automation is a force multiplier, not a replacement for understanding. 

## Notes

**LinPeas:** Automated script that highlights privilege escalation paths across the system — misconfigs, weak permissions, credentials, and more
**LinEnum:** Scripted local enumeration tool that dumps system info, users, crons, and SUID binaries in a readable report
**LES (Linux Exploit Suggester):** Matches the kernel version against known CVEs and suggests applicable local privilege escalation exploits
**Linux Smart Enumeration:** Enumeration script with adjustable verbosity levels — starts quiet and reveals more detail as the level increases
**Linux Priv Checker:** Enumerates system info and automatically checks for common privilege escalation opportunities, flagging issues inline

**Public exploits are different. Here, the software itself is broken. A bug in the code (a buffer overflow, a race condition, a logic error) allows you to do something the developers never intended. When these bugs are discovered, they're assigned a CVE (Common Vulnerabilities and Exposures) identifier, and often, working exploit code is published publicly.**

**Enumerate:** Identify what software is installed and what versions are running.
**Research:** Take what you found and search for known vulnerabilities. Is there a CVE for that version? Is there a public exploit available? Does it match your target's architecture and distribution?
**Evaluate:** Not every exploit you find will work. Read the code. Understand what it does. Check the requirements: does it need gcc on the target? Does it only work on specific kernel versions? Will it crash the system?
**Exploit:** Transfer the exploit to the target, compile it if necessary, and run it.
**Verify:** Confirm you have elevated privileges. Check whoami, id and try accessing someting you couldn't before

pspy is a process monitoring tool that lets unprivileged users observe running process, cron jobs, and commands executed by other users in real time, without requiring root privilege.