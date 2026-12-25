# AD: Authenticated Enumeration

## Overview

Explore how to breach and enumerate Active Directory with an authenticated account.

## What I Learned

- AS-REP Roasting
- Using the net command for enumeration among others
- Enumeration using the ActiveDirectory PowerShell module
- Enumeration using PowerSploit’s PowerView module
- Enumeration with BloodHound

## Exercises

### Exercise 1 — [AS-REP Roasting]

**Q1.** What flag must be set on an AD account for it to be vulnerable to AS-REP Roasting?
**Answer:** UF_DONT_REQUIRE_PREAUTH

**Q2.** Which tool automatically identifies roastable users without needing a username list?
**Answer:** Rubeus

**Q3.** What is the Hashcat mode used to crack AS-REP hashes?
**Answer:** 18200

**Q4.** What is the password of the user asrepuser1?
**Answer:** qwerty123!

### Exercise 2 — [Manual Enumeration]

**Q1.** How many domain user accounts are there?
**Answer:** 31

**Q2.** What is the full name of the user rduke?
**Answer:** Raoul Duke

**Q3.** How many local user accounts are there on the WRK machine?
**Answer:** 5

**Q4.**How many domain groups are there?
**Answer:** 21

### Exercise 3 — [Enumeration With BloodHound]

**Q1.** What is the distinguishedName value of the asrepuser1 account?
**Answer:** CN=ASREPUSER1,CN=USERS,DC=TRYHACKME,DC=LOC

**Q2.** According to the "All Domain Admins" query, how many users are part of the Domain Admins group?
**Answer:** 4

**Q3.** What is the type of relationship (edge) between the DRGONZ0 account and the DOMAIN ADMINS group?
**Answer:** MemberOf

### Exercise 4 — [Enumeration With Powershell's Active Directory and Powerview's Modules]

**Q1.**  How many computer accounts were you able to find?
**Answer:** 2

**Q2.** How many groups did Get-DomainGroup "*admin*" return?   
**Answer:** 13


## Key Takeaways

We have explored various command-line tools, such as the NET command suite and two PowerShell modules: Microsoft’s ActiveDirectory and PowerSploit’s PowerView modules. We also used BloodHound to visualize various relationships in Active Directory.

## Notes

The first question any attacker (or philosopher) would ask is: “Who am I?” On a box, that’s the whoami command. 
This command will output the current user’s username and domain, if applicable. In other words, if you see a domain name before the slash, you know that you are on a domain account, for example, DomainName\DomainUser. On the other hand, if you see a computer name, this would indicate a local user account, such as ComputerName\LocalUser.
Privileges

Let’s list some high privileges that can be pivotal in planning your next steps. The most interesting privileges to check for are:

    SeImpersonatePrivilege: As mentioned already, this privilege allows a process to impersonate the security context of another user after authentication. The “potato” attack revolves around abusing this privilege.
    SeAssignPrimaryTokenPrivilege: This privilege permits a process to assign the primary token of another user to a new process. It is used in conjunction with the SeImpersonatePrivilege privilege.
    SeBackupPrivilege: This privilege lets users read any file on the system, ignoring file permissions. Consequently, attackers can use it to dump sensitive files like the SAM or SYSTEM hive.
    SeRestorePrivilege: This privilege grants the ability to write to any file or registry key without adhering to the set file permissions. Hence, it can be abused to overwrite critical system files or registry settings.
    SeDebugPrivilege: This privilege allows the account to attach a debugger to any process. As a result, the attacker can use this privilege to dump memory from LSASS and extract credentials or even inject malicious code into privileged processes.

We can use WMIC to gather information about Windows services, including the account for each service. If you run wmic service get, you will get plenty of information about each service; each service’s information is shown in one very long row. You might want to display specific rows, such as the service name and the associated account, using wmic service get Name,StartName as shown below. Please note that we need administrator privileges to run it.

For years, red teamers -and, unfortunately, attackers- had the advantage of visibility into complex AD relationships. BloodHound’s introduction changed everything by enabling security professionals to map permissions, group memberships, and trust relationships in a graph rather than relying on isolated lists.