# Linux Privilege Escalation: Basics

## Overview

Learn the fundamentals of Linux privilege escalation. From enumeration to exploitation, get hands-on with over 8 different privilege escalation techniques.

## What I Learned

- Worked through the most common misconfigurations that turn an ordinary Linux user into root.

## Exercises

### Exercise 1 — [Privilege Escalation: Sudo]

**Q1.** What is the full path of the program that john can run with sudo?
**Answer:** /usr/bin/nano

**Q2.** What are the contents of /root/flag.txt?
**Answer:** THM{SUDO-pwned-priv-esc}

### Exercise 2 — [Privilege Escalation: SUID]

**Q1.** What is the full path of the binary in /usr/bin/ that is vulnerable to a SUID exploitation?
**Answer:** /usr/bin/vim.basic

**Q2.** What are the contents of the flag found in /root/?
**Answer:** THM{root-by-SUID-vulns}

### Exercise 3 — [Privilege Escalation: PATH]

**Q1.** Find a custom SUID binary on the target host, using the techniques you learned before. What is the full path of this binary?
**Answer:** /opt/path/mywhoami

**Q2.** Run the strings command on the SUID binary. What binary does it call from path?
**Answer:** whoami

**Q3.** Exploit this behavior as you've seen in the example scenario, to hijack the PATH and gain root privileges. What are the contents of /root/flag.txt?
**Answer:** THM{PATH-and-SUID-leadtoroot}

### Exercise 4 — [Privilege Escalation: Capabilities]

**Q1.**  How many binaries have set capabilities?
**Answer:** 6

**Q2.** What is the full path of the binary that can be used to gain root through its capabilities?
**Answer:** /usr/bin/python3.12

**Q3.** What are the contents of /root/flag.txt?
**Answer:** THM{found-the-flag}THM{caps_getting_r00T}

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

- You abused overly permissive sudo rules to run privileged commands as another user.
- You hunted down SUID binaries that execute as their owner and turned them into shells.
- You hijacked the PATH environment variable to trick privileged scripts into running attacker-controlled binaries.
- You exploited Linux capabilities left on the wrong executables.
- You abused writable cron jobs running as root.
- You exploited a misconfigured NFS share with no_root_squash to plant a root-owned SUID binary from your own machine.

The common thread across all of these is the same: privilege escalation rarely comes from a single dramatic flaw; it comes from a small misconfiguration that hands you something you weren't supposed to have. Enumerate carefully, check the permissions on everything that runs as another user, and the path up almost always reveals itself.

## Notes

Basic Sudo Escalation: Any user can check their current situation related to root privileges using the sudo -l command.

LD_PRELOAD is a function that allows any program to use shared libraries. This blog post will give you an idea about the capabilities of LD_PRELOAD. If the env_keep option is enabled, you can generate a shared library that will loaded and executed before the program is run. Please note that the LD_PRELOAD option will be ignored if the real user ID is different from the effective user ID.

Many of the Linux privilege controls rely on controlling the interactions between users and files. This is done with permissions. By now, you know that files can have read, write, and execute permissions. These are given to users within their privilege levels. This changes with SUID (Set-user Identification) and SGID (Set-group Identification). These allow files to be executed with the permission level of the file owner or the group owner, respectively.