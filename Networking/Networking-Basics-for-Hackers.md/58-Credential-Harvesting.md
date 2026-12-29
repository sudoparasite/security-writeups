# AD: Credential Harvesting

## Overview

Learn how credentials are stored, cached, and exposed in Windows and Active Directory environments. 

## What I Learned

- Nothing :()

## Exercises

### Exercise 1 — [Windows and Active Directory Credential Stores]

**Q1.** Which Windows component stores active NTLM and Kerberos credentials in memory?
**Answer:** LSASS

**Q2.** What file in the C:\Windows\NTDS\ directory contains the AD database?  
**Answer:** NTDS.dit

**Q3.**  Which Mimikatz command exports DPAPI Vault credentials?
**Answer:** vault::cred /export

### Exercise 2 — [Credential Extraction with Mimikatz]

**Q1.** What is Elon Tusk's Gmail password?
**Answer:** MyTusksAreThaB3st

**Q2.** What is svc-app's password?
**Answer:** S3rv!c3Acc!

### Exercise 3 — [Credential Harvesting with Secretsdump]

**Q1.** What is drgonzo's password?
**Answer:** lasvegas1

**Q2.** What is the domain Administrators NTLM hash?
**Answer:** d71ee9fb6a3f54496bdc6c941f7a2903

**Q3.** What is the flag located on the domain admin's Desktop?
**Answer:** THM{gotta_l0ve_cr3dential_st0res}   

## Key Takeaways

In this room, we learned how to find and extract credentials from different parts of a Windows and AD environment. From memory (LSASS) to registry hives (SAM, SYSTEM, SECURITY) to cached secrets, credentials are everywhere if you know where to look. We started with local admin access and used tools like mimikatz and secretsdump.py to uncover passwords, hashes, and tokens. Then, we used those credentials to go further, eventually reaching domain admin access.  
## Notes

Credential harvesting is among the most effective and commonly used tactics in offensive security assessments. Rather than relying on exploits or privilege escalation vulnerabilities, attackers frequently succeed simply by extracting credentials from where the operating system already stores them. Once you have control of a Windows machine, especially with Local Administrator permissions, you'll find that Windows is holding onto a surprising number of secrets. This room focuses on where those credentials are stored and how to extract them.

**LSASS Memory**
The Local Security Authority Subsystem Service (LSASS) enforces Windows security policies and manages authentication. It actively holds highly sensitive credential material in memory: NTLM and LM password hashes, Kerberos tickets (including TGTs and service tickets), and occasionally plaintext credentials. This in-memory storage supports features like Single Sign-On, allowing credentials to be reused transparently between services. Attackers who gain SYSTEM-level access can dump the LSASS process memory to extract these credentials for lateral movement or privilege escalation. Because the data is dynamic and live, LSASS memory is a top target for credential theft on compromised systems.

**SAM + SYSTEM Hives**
The Security Accounts Manager (SAM) hive is a key Windows registry database storing password hashes for local user accounts (including local administrators). The hashes are encrypted. Decryption requires a secondary key, the BootKey, derived from the SYSTEM hive. Attackers extract both hives and use specialised tools to recover all local account hashes. This lets them attempt to crack the offline password or impersonate local users. The SAM hive physically resides at %SystemRoot%\system32\config\SAM and the SYSTEM hive at %SystemRoot%\system32\config\SYSTEM; extraction typically requires SYSTEM privileges, such as through registry export, Volume Shadow Copy, or direct file access while the OS is offline.

**LSA Secrets**
Windows stores LSA Secrets under the registry key HKLM\SECURITY\Policy\Secrets, which contains sensitive secrets, such as cached domain credentials for offline logons, cleartext passwords (used by scheduled tasks or services), and sometimes RDP session passwords. Because these secrets are often in plaintext or easy to decrypt, they are valuable for attackers seeking to reuse credentials. Only SYSTEM or Admin users can retrieve these secrets via the Local Security Authority Remote Protocol(LSARPC) interface or specialised tools.

**DPAPI Vault**
The Data Protection API (DPAPI) is Windows' built-in cryptographic service for protecting application secrets for each user. The DPAPI Vault defines a master key per user used to encrypt credential data (such as saved Wi-Fi passwords and browser logins). The master key is encrypted with a key derived from the user's Windows password, and is stored in %APPDATA%\Microsoft\Protect. Attackers with access to the master key and the user's logon password can decrypt all DPAPI-protected secrets for that user account, exposing a broad range of stored credentials.

**NTDS.dit**
NTDS.dit is the core Active Directory database, present only on domain controllers. It stores all domain user accounts, computer objects, service principals, NTLM password hashes, and Kerberos key material. Because it represents the authentication authority for the entire domain, obtaining NTDS.dit gives an attacker all the credentials necessary to impersonate any domain user or service, making it the highest-value credential store in domain environments.