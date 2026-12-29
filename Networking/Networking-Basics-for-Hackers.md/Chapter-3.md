**netstat**
Another handy command-line tool is netstat (network statistics). Netstat shows us all the connections
coming or going from our system. This can help with monitoring and troubleshooting network
connections. In some cases, I have used it to find malware connecting to my system.

**ss** is a similar tool that can display even more information than netstat in a more readable format. When
we run the ss command, we get a display of very connection to our system with the local address and port,
as well as the port on the peer system.

**Network Sniffers**
A network sniffer—sometimes referred to as a packet analyzer, protocol analyzer, or network
traffic analyzer—can intercept and analyze network traffic that traverses a digital network. These
sniffers can be invaluable to the network or security engineer, the forensic investigator, and in some
cases, the hacker. For instance, if an application sends passwords over the network unencrypted, the
hacker may be able to sniff and view the passwords. Since only a few applications send passwords
unencrypted in our security-conscious era, the value of the sniffer to the hacker is a bit more nuanced.

**tcpdump in Action**
Before we examine the powerful GUI-based sniffer Wireshark, let's take a brief look at the command line
sniffer, tcpdump. Tcpdump was among the very first (1988) Linux/UNIX based sniffers. Although it may
not be the easiest sniffer to use, its versatility and lightweight design make it worth knowing. Tcpdump
can be particularly useful if you have to analyze a non-GUI based system or a remote system where a
GUI would be slow, inefficient, and not very stealthy.

If we want to capture the output to a file where we can analyze it at a later time, we can use the –w option
followed by the file name.
kali > tcpdump –w myoutput.cap


# Practical
sudo tcpdump -i eth0 -c 10

-i = Interface
-c = count 

Flag shown	        Meaning
[S]	            SYN: "I want to connect"
[S.]	        SYN-ACK: "OK"
[.]	            ACK: "Confirmed"
[P.]	        Data being sent
[F.]	        Closing the connection
[R]	            Reset (refused or aborted)