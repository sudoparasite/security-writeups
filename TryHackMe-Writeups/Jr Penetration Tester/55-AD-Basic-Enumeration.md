# AD: Basic Enumeration

## Overview

Learn how to enumerate an Active Directory network and get initial access.

## What I Learned

- reconnaissance
- Credential discovery
- Password spraying

## Exercises

### Exercise 1 — [Mapping Out the Network]

**Q1.** What is the domain name of our target?
**Answer:** tryhackme.loc

**Q2.** What version of Windows Server is running on the DC?
**Answer:** windows server 2019 Datacenter

### Exercise 2 — [Network Enumeration with SMB]

**Q1.** What is the flag hidden in one of the shares?
**Answer:** THM{88_SMB_88}

### Exercise 3 — [Domain Enumeration]

**Q1.** What group is the user rduke part of?
**Answer:** Domain Users

**Q2.** What is this user's full name?
**Answer:** Raoul Duke

**Q3.** Which username is associated with RID 1634?
**Answer:** katie.thomas

### Exercise 4 — [Password Spraying]

**Q1.**  What is the minimum password length?
**Answer:** 7

**Q2.** What is the locked account duration?
**Answer:** 2 minutes

**Q3.** Perform password spraying using CrackMapExec. What valid credentials did you find? (format: username:password)
**Answer:** rduke:Password1!

### Exercise 5 — [Coercion Attacks]

**Q1.**  What is the Bind DN of the service account captured during the LDAP passback attack?
**Answer:** CN=svc.ldap,OU=Service Accounts,DC=thm,DC=loc

**Q2.** What is the plaintext password captured from the LDAP passback?
**Answer:** PrintBlind2025!

**Q3.** What is the cracked password for sarah.jones obtained through file-based coercion?
**Answer:** Trustno1

### Exercise 6 — [Mitigations]

**Q1.**  What Group Policy setting can be configured to enforce NTLMv2 and refuse older LM and NTLM responses?
**Answer:** Network Security: LAN Manager authentication level

**Q2.** What port should be used instead of port 389 to ensure LDAP traffic is encrypted?
**Answer:** 636

## Key Takeaways

In this room, we focused on various types of reconnaissance and enumeration activities that don’t require valid credentials. We covered mapping out the network, discovering and enumerating SMB shares, LDAP, RPC, and others. Finally, we explained password spraying and the various tools to carry out such attacks.

## Notes

**fping**
Just like ping, fping uses Internet Control Message Protocol (ICMP) requests to determine if a host is live or not. However, with fping, we can specify any number of targets, including a subnet, making it more versatile than the ping command. Instead of sending a packet to one target until it replies or times out, fping will move to the next target after each request.