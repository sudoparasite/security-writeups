# Intro to AD Breaching

## Overview

Explore AD breaching including username enumeration, password spraying, coercion, and mitigations.

## What I Learned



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



## Notes

What is AD Breaching?
Before we start hunting for credentials, let's take a step back and understand what we actually mean by "breaching" Active Directory. In simple terms, AD breaching is the process of obtaining an initial set of valid AD credentials when starting from scratch. It is the very first phase of any AD attack chain. Without that first set of credentials, we can't enumerate the domain, move laterally, or escalate privileges.