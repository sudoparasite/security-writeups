# Intro to AD Authentication

## Overview

Examine how AD authentication works and the various protocols it uses.

## What I Learned

- Understanding how authentication works and where it can be exploited is fundamental to both attacking and defending AD environments. These techniques represent common attack paths used in real-world engagements to progress from initial access to domain compromise.

## Exercises

### Exercise 1 — [Authentication in AD]

**Q1.** What is the process called that proves your identity?
**Answer:** Authentication

**Q2.** What is the process called that determines what you are allowed to access?
**Answer:** Authorisation

### Exercise 2 — [NetNTLM Authentication]

**Q1.** In NetNTLM, does the client authenticate directly to the domain controller or to the service they want to access?
**Answer:** Service

**Q2.** What is the name of the random value that the server sends to the client during NetNTLM authentication?
**Answer:** Challenge

**Q3.** What is the value of Flag 1 that you can recover from SHARE1?
**Answer:** THM{5cbcc61a-3178-4220-88b4-367c1bbb48e7}

### Exercise 3 — [Kerberos Authentication]

**Q1.** WWhat is the name of the ticket issued by the KDC that allows you to request service tickets?
**Answer:** Ticket Granting Ticket

**Q2.** What special account's password hash is used to encrypt all TGTs?
**Answer:** krbtgt

**Q3.** What environment variable is used to specify the location of a Kerberos credential cache file on Linux?
**Answer:** KRB5CCNAME

**Q4.** What is the value of Flag 2 that you can recover from SHARE2 using Kerberos authentication?
**Answer:** THM{0d3f818a-427a-425c-a451-55e43b83e876}

### Exercise 4 — [Detection and Mitigations]

**Q1.**  Which Event ID is logged when a Kerberos TGT is requested?
**Answer:** 4768

**Q2.** In a Pass-the-Hash attack detected via Event ID 4624, what value appears in the Authentication Package field?
**Answer:** NTLM

## Key Takeaways

The difference between authentication and authorisation in AD
How NTLM and Kerberos authentication protocols work at a high level
The inherent weaknesses in both protocols that make them vulnerable to attack
Practical exploitation of weak password hashing, Pass-the-Hash, Kerberoasting, and Golden Ticket attacks
Key Windows Event IDs for detecting authentication attacks and mitigations for each technique

## Notes

Authentication is the process of proving your identity, essentially answering the question: "Are you who you claim to be?"

Authetication vs Authorisation

Authentication: Who you are?
Authorization: What you are allowed to do?

NetNTLM or NTLM is a challenge-response authentication protocol that has been around since the early days of Windows NT. While it has largely been replaced by Kerberos as the default authentication protocol in modern Windows environments, NTLM is still widely used today.