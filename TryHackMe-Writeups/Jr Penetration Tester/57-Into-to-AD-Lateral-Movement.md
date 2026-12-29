# AD: Intro to Lateral Movement

## Overview

Explore AD lateral movement and pivoting using PsExec, WinRM, PtH, and SSH tunnels.

## What I Learned

- Remote Execution
- Pass-the-Hash
- Pivoting
- Mitigations

## Exercises

### Exercise 1 — [What is Lateral Movement]

**Q1.** What technique allows you to authenticate using an NTLM hash without knowing the plaintext password?
**Answer:** Pass-the-Hash

**Q2.** What Windows group, other than Administrators, permits WinRM access to a host?
**Answer:** Remote Management Users

### Exercise 2 — [Remote Execution Methods]

**Q1.** What Event ID in the System log is the primary indicator of PsExec-based lateral movement?
**Answer:** 7045

**Q2.** What is the flag found in flag3a.txt on WRK?
**Answer:** THM{ps3x3c_syst3m_sh3ll}

**Q3.** What is the NT hash found in the loot file on WRK?
**Answer:** fa0af7f6a73316dd59f0be812dbf3c12

**Q4.** What is the flag found in flag3b.txt on SERVER1?
**Answer:** THM{w1nrm_r3m0t3_sh3ll}

### Exercise 3 — [Pass-the-Hash and Credential Reuse]

**Q1.** TryHackMe | Intro to AD Lateral Movement
**Answer:** --local-auth

**Q2.** What is the flag found in flag4.txt on SERVER1?
**Answer:** THM{p4ss_th3_h4sh_ftw}

**Q3.** What is the NT hash of the Domain Administrator account found on SERVER1?
**Answer:** 2508e1ce9cfcfe1011a74c34297b05ea

### Exercise 4 — [Pivot]

**Q1.**  What Nmap flag must you use instead of -sS when scanning through a SOCKS proxy?
**Answer:** -sT

**Q2.** What is the flag found in flag5.txt on the Domain Controller?
**Answer:** THM{d0m41n_c0mpr0m1s3d_v1a_p1v0t}

### Exercise 5 — [Mitigations]

**Q1.**  What built-in Windows feature automatically generates unique local admin passwords for each domain-joined machine?
**Answer:** Windows LAPS

**Q2.** What Windows Event ID in the System log indicates a new service has been installed?
**Answer:** 7045

## Key Takeaways

The key takeaway from this room is that lateral movement is an iterative process. On each new host we compromised, we found credentials that unlocked the next hop. A single NTLM hash led us from one workstation to the Domain Controller in a handful of steps. On a real engagement, this loop of move → harvest → move continues until you reach your objective and understanding how to break that loop is just as important as knowing how to exploit it.

## Notes

The sensitive data, the Domain Controller, the service accounts with elevated privileges, the backup servers with domain-wide access, they're all sitting on other hosts elsewhere in the network. To reach them, we need to take the credentials we've harvested and use them to authenticate to those other hosts. Each new host we compromise gives us the opportunity to harvest more credentials, which in turn opens doors to even more hosts. This iterative cycle of move → harvest → move again is the core loop of lateral movement, and it continues until we reach our objective.

**The Three Pillars of Lateral Movement**
- Remote Execution
- Credential Reuse
- Pivoting

PsExec is arguably the most well-known lateral movement technique. Impacket's psexec.py (a Python implementation of PsExec) connects to a target over SMB, uploads a service binary, creates and starts a Windows service to execute it, and returns an interactive shell, all running as NT AUTHORITY\SYSTEM.

**Evil-WinTM**
Evil-WinRM is a purpose-built tool for interacting with WinRM. It provides an interactive PowerShell session on the remote host, along with useful features like file upload and download, in-memory script loading, and DLL injection.

**Pivoting**
Pivoting is the technique of using a compromised host as a relay, tunnelling your traffic through it to reach hosts and services you can't access directly. In our case, the WebServer sits on the same internal network as the Domain Controller and can reach it. By setting up a tunnel through the WebServer, we can route traffic from our AttackBox into that internal network as if we were sitting on it ourselves.