from scapy.all import sniff, IP

packet_count = 0

# Protocol number to name mapping
PROTOCOLS = {
    1 : "ICMP",
    6 : "TCP",
    17 : "UDP"
}

def packet_handler(packet):
    global packet_count

    if packet.haslayer(IP):
        packet_count += 1

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        proto_number = packet[IP].proto

        # Get protocol name or show number if unknown
        proto_name = PROTOCOLS.get(proto_number, f"Unknown ({proto_number})")

        print(f"[{packet_count}] Source IP: {src_ip}  →  Destination IP: {dst_ip} | Protocol: {proto_name}")

print("Starting Basic Network Sniffer...")
print("Press CTRL + C to stop.\n")

sniff(prn=packet_handler, store=False)