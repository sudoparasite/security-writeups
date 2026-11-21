# Linux Privilege Escalation: Enumeration

## Overview

Gather information about the target host to understand the system for privilege escalation.

## What I Learned

- How to find information about the system you are targeting
- How to enumerate local users
- How to leverage ifconfig and netstat to gain information on - network connections
- How to find interesting or hidden files on Linux systems

## Exercises

### Exercise 1 — [OS Enumeration]

**Q1.** What is the hostname of the target host?
**Answer:** linux-enumeration

**Q2.** What is the Linux kernel version of the target host?
**Answer:** 6.8.0-1017-aws

**Q3.** What version of Ubuntu is running on the host?
**Answer:** Ubuntu 24.04.1 LTS

**Q4.** What is the full path of the script run by root every 5 minutes?
**Answer:** /root/backup.sh

**Q5.** What is the full version of AppArmor?
**Answer:** 4.0.1really4.0.1-0ubuntu0.24.04.3

### Exercise 2 — [User Enumeration]

**Q1.** Print the environment variables. What is the value of LANG?
**Answer:** C.UTF-8

**Q2.** What is the flag in your history?
**Answer:** THM{history-is-not-safe}

**Q3.** What is the full path of the command you are allowed to run with elevated privileges?
**Answer:** /usr/bin/nmap

**Q4.** What is the username of the Mailing List Manager?
**Answer:** list

### Exercise 3 — [Network Enumeration]

**Q1.** What is the name of the network interface, other than loopback?
**Answer:** ens5

**Q2.** What port, other than 22, is listening on the host?
**Answer:** 53

### Exercise 4 — [File Enumeration]

**Q1.** What are the contents of the secret file in your home folder?
**Answer:** THM{not-so-hidden}

**Q2.** Find a file that has TryHackMe in its name. What is its content?
**Answer:** THM{found-the-flag}

### Exercise 5 — [Structured Enumeration Methodolgy]

**Q1.** In the methodology described above, what is the first phase you should complete before checking for specific misconfigurations?
**Answer:** Situational Awareness

### Exercise 6 — [Reading a CIS Benchmark]

**Q1.** What Meterpreter command displays information about the compromised system, including OS and hostname?
**Answer:** sysinfo

## Key Takeaways

There is a lot of information to be gained about a target system that doesn't necessarily give you a clear-cut escalation path, but does aid in your privilege escalation efforts. Please spend some time getting comfortable with commands such as find, locate, grep, cut, sort, etc.

## Notes

What does "Privilege Escalation" Mean?
At its core, privilege escalation usually involves going from a lower permission account to a higher permission one. More technically, it's the exploitation of a vulnerability, design flaw, or configuration oversight in an operating system or application ot gain unauthorized access to resouces that are restricted to users.

Important commands:

- hostname: The hostname command will return the hostname of the target machine.
- uname: The command uname -a will print system information, giving you additional details about the kernel used by the system.
- The proc filesystem (procfs) provides information about the target system processes. You will find proc on many different Linux flavors, making it an essential tool to have in your arsenal. Looking at /proc/version may give you information on the kernel version or what compiler was used to create it.
- Systems can also be identified by looking at the /etc/issue file. This file usually contains some information about the operating system, but can easily be customized or changed. Also, any file containing system information can be customized or changed. For a clearer understanding of the system, it is always good to look at all of these.
- The ps command is an effective way to see the running processes on a Linux system. Running ps in your terminal will show processes for the current shell.
- Cron is a time-based job scheduler in Linux that allows users and the system to schedule commands or scripts to run automatically at specified intervals. You'll often find cron jobs being used for tasks like backups, log rotation, or running maintenance scripts. During enumeration, it's worth checking for cron jobs since they sometimes run as privileged users. If a cron job is running a script that you can modify, it could become a potential escalation vector.
- The dpkg tool allows us to query all installed packages and their version. This is especially helpful in privilege escalation attempts when trying to find vulnerable binaries with known exploits.
- id command will provide a general overview of the user's privilege level and group memberships. 
- env command will show environmental variables.
- history command can give us the earlier commands.
- The target system may configured to allow users to run some (or all) commands with root privileges. The sudo -l command can be used to list all commands your user can run using sudo. 
- Reading the /etc/passwd file can be an easy way to discover users on the system.

- The ifconfig command gives you information about the network interfaces of the system; modernly replaced by ip, ip addr.
- The netstat command can be used with several different options to gather information on existing connections.
