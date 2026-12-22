**IP Addresses**
Internet Protocol addresses (IP addresses) make the world go 'round. Or, at least, enable us to email, Zoom, watch YouTube videos, Tweet, and navigate the web. It's almost as important as the world going around!

**DHCP**
Dynamic Host Configuration Protocol (DHCP) assigns IP addresses dynamically. This means
that you do not have the same IP address all of the time. Most of the time, these IP address
assignments are on a local area network. Remember, on LANs; we use private IP addresses.
When each device is connected to the LAN, it must request an IP address. That device sends the request to the DHCP server that assigns an IP address to that system for a fixed length of time, known as a "lease."

**NAT**
Network Address Translation (NAT) is a protocol whereby internal private IP addresses are
"translated" to an external public IP address that can be routed through the internet to its
destination. Remember, private IP addresses of the systems inside the LAN cannot use their IP addresses on the internet because they are not unique (every LAN uses basically the same IP addresses inside their network).

**Ports**
Ports are a kind of sub-address. The IP address is the primary address, and the port is the sub-address. Using a well-worn but effective metaphor, think of the IP address as the street address of a building and then the port as the apartment number. I need the street address to get to the correct building, but I need the apartment address to find the individual person. This is similar to ports. The IP address gets us to the right host, but the port takes us to the proper service, say HTTP on port 80.

**TCP/IP**
Next, I want to introduce you to the basics of TCP/IP, i.e., Transmission Control Protocol (TCP) and Internet Protocol (IP). These are the most common protocols used on the internet for communication.

**Protocols**
A protocol simply defines a way of communication with all its rules. These
rules are usually defined by an RFC (Request for Comments).

**IP (Internet Protocol)**
IP, or Internet Protocol, is the protocol that is used to define the source and destination IP address of a packet as it traverses the internet. It is often used in conjunction with other protocols such as TCP; hence, the often-used conjunction, TCP/IP.

**Network Topologies**
- Bus Topology
- Ring Topology
- Mesh Topology
- Star Topology

**Exercises**
1. What is the difference between public and private IP addresses? Is 172.16.242.63 a
public or private IP address?
**Answer:** Public ip sits on the internet side where each device has 1 unique ip address where as private ip address sits in the local network, each network has unique private ip that can be repeated in different local networks, and 172,16.242.63 is a private ip address
2. Use ifconfig to determine what IP address your system is using.
**Answer:** 10.39.72.20
3. Do an nmap scan against your system. What ports are open?
**Answer:** nmap -sN -sV 127.0.0.1

4. What are the 6 TCP flags, and what are they used to do?
**Answer:**
syn - establish a connection
ack - acknowlegdement
fin - soft closing
urg - urgent
rst - hard closing
psh - push data

5. What are the most common attacks against the network layer?
**Answer:** Man in the Middle Attack