# Intro to AD Breaching

## Overview

Explore AD breaching including username enumeration, password spraying, coercion, and mitigations.

## What I Learned

- OSINT and reconnaissance
- Credential discovery
- Password spraying
- LDAP passback
- File-based coercion

## Exercises

### Exercise 1 — [Active Directory Reconnaissance]

**Q1.** What is the first phase of any AD attack chain?
**Answer:** Breaching

**Q2.** What service, running on TCP port 88, can be abused to validate whether usernames exist in the domain?
**Answer:** Kerberos

### Exercise 2 — [OSINT and target reconnaissance]

**Q1.** How many valid usernames did Kerbrute discover?
**Answer:** 42

**Q2.** What is the organisation's username format?
**Answer:** first.last

### Exercise 3 — [Credential Discovery]

**Q1.** What is the password for the svc.jenkins account found in the Git commit history?
**Answer:** Jen5k1ns2025!

**Q2.** What default password was leaked in the Jenkins build logs?
**Answer:** MegaCorp01!

### Exercise 4 — [Username Enumeration and Password Spraying]

**Q1.**  How many accounts were cracked using the brute force attack?
**Answer:** 2

**Q2.** Which is the first user account (alphabetically) that uses the default onboarding password?
**Answer:** alice.moore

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

Gone from zero credentials to multiple valid domain accounts and you did it through several different avenues. That's the reality of AD breaching: it's rarely a single technique that gets you in. It's a combination of reconnaissance, opportunistic discovery, and creative coercion that opens the door.

## Notes

What is AD Breaching?
Before we start hunting for credentials, let's take a step back and understand what we actually mean by "breaching" Active Directory. In simple terms, AD breaching is the process of obtaining an initial set of valid AD credentials when starting from scratch. It is the very first phase of any AD attack chain. Without that first set of credentials, we can't enumerate the domain, move laterally, or escalate privileges.

Using Commonly used passwords against every username we've confirmed is called password spraying.

What is File-Based Coercion?

File-based coercion takes a different approach to forcing authentication. Instead of reconfiguring a device, we place a specially crafted file on a writable network share. When a user browses that share using Windows Explorer, the operating system automatically attempts to render the file's icon. If the icon path points to a UNC path on our attacker machine (e.g., \\TUN0_IP\share\icon.ico), Windows will follow that path and send the browsing user's NTLMv2 hash to our listener, all without the user opening or clicking the file.