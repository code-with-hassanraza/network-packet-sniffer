# Basic Network Sniffer – Cybersecurity Internship Task 1

--> Objective
The objective of this task is to create a basic network sniffer for educational
and cybersecurity learning purposes. The program captures and displays network
packet metadata such as source IP address, destination IP address, and protocol name.

--> Tools & Technologies Used
- Python 3
- Scapy Library
- Visual Studio Code
- Windows OS
- Npcap (WinPcap-compatible mode)

--> How the Program Works
The program listens to network traffic on the local machine using the Scapy library.
Whenever a packet containing an IP layer is captured, the program extracts:
- Source IP address
- Destination IP address
- Protocol number

The protocol number is then mapped to a human-readable protocol name such as
TCP, UDP, or ICMP. Each captured packet is displayed with a numbered format
for better readability.

--> Sample Output Format
[1] Source IP: 192.168.1.5 → Destination IP: 142.250.183.14 | Protocol: TCP  
[2] Source IP: 192.168.1.5 → Destination IP: 8.8.8.8       | Protocol: ICMP  
[3] Source IP: 192.168.1.7 → Destination IP: 192.168.1.1   | Protocol: UDP  

--> Platform Consideration
On Windows operating systems, packet sniffing requires a packet capture driver.
Npcap was installed in WinPcap-compatible mode to enable packet capture
functionality with the Scapy library.

--> Ethical Considerations
This project is implemented strictly for educational purposes in a controlled
environment. It does not capture packet payloads, sensitive information,
passwords, or encrypted content. The program runs only when manually executed
by the user.

--> Security Insight
Packet sniffing can be misused by attackers on unsecured networks. Security
mechanisms such as encryption (HTTPS), firewalls, intrusion detection systems,
and secure network configurations help mitigate such risks.

--> Conclusion
This task provided hands-on experience with basic packet sniffing concepts and
helped develop an understanding of how network traffic can be monitored for
defensive cybersecurity purposes.
