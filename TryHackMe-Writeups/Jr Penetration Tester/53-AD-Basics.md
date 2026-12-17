# Active Directory: Basics

## Overview

Explore the basic concepts and functionality provided by Active Directory.

## What I Learned

- Active Directory Introduction

## Exercises

### Exercise 1 — [Windows Domain]

**Q1.** What is the name of the server that runs Active Directory services?
**Answer:** Domain Controller

### Exercise 2 — [Active Directory]

**Q1.** Which group normally administers all computers and resources in a domain?
**Answer:** Domain Admins

**Q2.** What would be the name of the machine account associated with a machine named TOM-PC?
**Answer:** TOM-PC$

### Exercise 3 — [Authentication Methods]

**Q1.** When referring to Kerberos, what type of ticket allows us to request further tickets known as TGS?
**Answer:** Ticket Granting Ticket

**Q2.** When using NetNTLM, is a user's password transmitted over the network at any point? (yay/nay)
**Answer:** nay

### Exercise 4 — [Trees, Forests and Trusts]

**Q1.**  What is a group of Windows domains that share the same namespace called?
**Answer:** Tree

### Exercise 5 — [Managing Users in AD]

**Q1.** What is the fourth department as listed in the People OU?
**Answer:** Marketing

**Q2.** How many bankers are currently servicing private clients?
**Answer:** 11

### Exercise 6 — [Privilege Escalation: NFS]

**Q1.** What is the full path of the mountable share?
**Answer:** /opt/nfs

**Q2.** What are the contents of /root/flag.txt?
**Answer:** THM{exports-r00T-nfs}

## Key Takeaways

In this room, we have explored the basic components and concepts of Active Directory and Windows Domains. Keep in mind that this room should only serve as an introduction to the basic concepts, as there's quite a bit more to explore to implement a production-ready Active Directory environment.

## Notes

**Windows domain** is a group of users and computers under the administration of a given business. The main idea behind a domain is to centralise the administration of common components of a Windows computer network in a single repository called Active Directory (AD). The server that runs the Active Directory services is known as a Domain Controller (DC). 

**Users**
Users are one of the most common object types in Active Directory. Users are one of the objects known as security principals, meaning they an be authenticated by the domain and assigned privileges over resources like files or printers.
Users can be used to represent two types of entities:
    People - Users will generally represent individuals in your organisation who need to access the network, such as employees.
    Services - You can also define users for services such as IIS or MSSQL. Every service requires a user to run, but service users differ from regular users, as they only have the privileges needed to run their specific services.

**Machines**
Machines are another type of object in Active Directory; for every computer that joins the Active Directory domain, a machine object is created. Machines are also considered "security principals" and are assigned an account just as any regular user.

**Security Groups**
This allows for better manageability as you can add users to an existing group, and they will automatically inherit all of the group's privileges.
Examples of some of the most important groups in a domain:
- Domain Admins
- Server Operators
- Backup Operators
- Account Operators
- Domain Users
- Domain Computers
- Domain Controllers

 OUs are mainly used to define sets of users with similar policing requirements.
OUs are handy for applying policies to users and computers, including specific configurations that apply to sets of users based on their roles in the enterprise. Remember, a user can only be a member of a single OU at a time, as it wouldn't make sense to apply two different sets of policies to a single user.

Two protocols can be used for network authentication in Windows. This is the default protocol in any recent domain.

Kerberos: Used by any recent version of Windows. This is the default protocol in any recent domain.
NetNTLM: Legacy authentication protocol kept for compatibility purposes.

**Trees**
Instead of just adding everything to the existing domain, it will be easier to manage a new subdomain.

**Forests**
The domains you manage can also be configured in different namespaces. Suppose your company continues growing and eventually needs to integrate with a new vendor called TryVendorMe. Both companies will have their own Active Director

**Delegation**
Giving specific users some control over some OUs is called as Delegation. Delegation, allows you to grant users specific privileges to perform advanced tasks on OUs without requiring a Domain Administrator to step in.

**Workstations**
Workstations are one of the most common devices in an Active Directory domain. Each user in the domain will likely log in to a workstation. This is the device they will use for their work or for normal browsing. These devices should never have a privileged user logged in.

**Servers**
Servers are the second most common device in an Active Directory domain. Servers are generally used to provide services to users or other servers.

**Domain Controllers**
Domain Controllers are the third most common device in an Active Directory domain. Domain Controllers allow you to manage the Active Directory Domain. These devices are often considered the most sensitive devices in the network because they store hashed passwords for all user accounts in the environment.

Windows manages such policies through Group Policy Objects (GPOs). GPOs are simply a collection of settings that can be applied to OUs. GPOs can contain policies aimed at either users or computers, allowing you to set a baseline on specific machines and identities.