# Windows Privilege Escalation

## Overview

Learn the fundamentals of Windows privilege escalation techniques.

## What I Learned

- Windows Privilege Escalation

## Exercises

### Exercise 1 — [Windows Privilege Escalation]

**Q1.** Users that can change system configurations are part of which group?
**Answer:** Administators

**Q2.** The SYSTEM account has more privileges than the Administrator user (aye/nay)
**Answer:** aye

### Exercise 2 — [Harvesting Passwords from Usual Spots]

**Q1.** A password for the julia.jones user has been left on the Powershell history. What is the password??
**Answer:** ZuperCkretPa5z

**Q2.** A web server is running on the remote host. Find any interesting password on web.config files associated with IIS. What is the password of the db_admin user?
**Answer:** 098n0x35skjD3

**Q3.** There is a saved password on your Windows credentials. Using cmdkey and runas, spawn a shell for mike.katz and retrieve the flag from his desktop.
**Answer:** THM{WHAT_IS_MY_PASSWORD}

**Q4.** Retrieve the saved password stored in the saved PuTTY session under your profile. What is the password for the thom.smith user?
**Answer:** CoolPass2021

### Exercise 3 — [Other Quick Wins]

**Q1.** What is the taskusr1 flag?
**Answer:** THM{TASK_COMPLETED}

### Exercise 4 — [Abusing Service Misconfigurations]

**Q1.**  Get the flag on svcusr1's desktop.
**Answer:** THM{AT_YOUR_SERVICE}

**Q2.** Get the flag on svcusr2's desktop.
**Answer:** THM{QUOTES_EVERYWHERE}

**Q3.** Get the flag on the Administrator's desktop.
**Answer:** THM{INSECURE_SVC_CONFIG}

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

In this room, we have introduced several privilege escalation techniques available in Windows systems. These techniques should provide you with a solid background on the most common paths attackers can take to elevate privileges on a system. Should you be interested in learning about additional techniques, the following resources are available:

## Notes

SeBackup/SeRestore
The SeBackup and SeRestore privileges allow users to read and write to any file in the system, ignoring any DACL in place. The idea behind this privilege is to allow certain users to perform backups from a system without requiring full administative privileges.

**WinPEAS**
WinPEAS is a script developed to enumerate the target system to uncover privilege escalation paths. You can find more information about winPEAS and download either the precompiled executable or a .bat script. WinPEAS will run commands similar to the ones listed in the previous task and print their output. The output from winPEAS can be lengthy and sometimes difficult to read. This is why it would be good practice to always redirect the output to a file.

**WES-NG: Windows Exploit Suggester - Next Generation**
Some exploit suggesting scripts (e.g. winPEAS) will require you to upload them to the target system and run them there. This may cause antivirus software to detect and delete them. To avoid making unnecessary noise that can attract attention, you may prefer to use WES-NG, which will run on your attacking machine (e.g. Kali or TryHackMe AttackBox).