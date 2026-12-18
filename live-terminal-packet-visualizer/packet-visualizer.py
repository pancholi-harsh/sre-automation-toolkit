from collections import deque
from scapy.all import sniff, IP, TCP, UDP, ICMP
from rich.live import Live
from rich.table import Table

# 1. Keep only the last 15 packets in memory so RAM usage never grows infinitely
recent_packets = deque(maxlen=15)
protocol_counts = {"TCP": 0, "UDP": 0, "ICMP": 0, "OTHER": 0}

def process_packet(packet):
    # 2. Filter only for IP packets (ignore low-level hardware chatter like ARP)
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        size = len(packet)
        
        # 3. Inspect the transport layer header to identify the protocol
        if TCP in packet:
            proto = "TCP"
        elif UDP in packet:
            proto = "UDP"
        elif ICMP in packet:
            proto = "ICMP"
        else:
            proto = "OTHER"
            
        protocol_counts[proto] += 1
        
        # 4. Create a visual "energy bar" proportional to the packet's byte size
        bar = "█" * min(int(size / 40), 30)
        recent_packets.append((proto, src_ip, dst_ip, f"{size} B", bar))

def generate_dashboard():
    # 5. Build a live-updating terminal table using the Rich library
    table = Table(title=f"LIVE NETWORK OSCILLOSCOPE | TCP: {protocol_counts['TCP']} | UDP: {protocol_counts['UDP']} | ICMP: {protocol_counts['ICMP']}")
    table.add_column("Protocol", style="cyan", width=10)
    table.add_column("Source IP", style="green", width=16)
    table.add_column("Destination IP", style="yellow", width=16)
    table.add_column("Size", justify="right", width=8)
    table.add_column("Signal Burst (Size Visualization)", style="magenta")

    for row in recent_packets:
        table.add_row(*row)
    return table

print("Starting live packet capture... Open a browser to generate traffic!")

# 6. Start the live UI loop and tell Scapy to pass every captured packet to process_packet()
with Live(generate_dashboard(), refresh_per_second=4) as live:
    def handle_and_render(pkt):
        process_packet(pkt)
        live.update(generate_dashboard())
        
    # store=False ensures Scapy doesn't hoard packets in memory
    sniff(prn=handle_and_render, store=False)
