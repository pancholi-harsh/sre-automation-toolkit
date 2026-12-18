import socket

# 1. Create a UDP socket (AF_INET = IPv4, SOCK_DGRAM = UDP)
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# 2. Bind the socket to localhost on port 9999 to listen for incoming bursts
sock.bind(("127.0.0.1", 9999))
print("Listening for incoming packets on port 9999...")

received_packets = {}
expected_total = None

while True:
    # 3. Wait and capture up to 1024 bytes of raw data from the network card
    data, addr = sock.recvfrom(1024)
    message = data.decode("utf-8")
    
    # 4. Parse our custom header format: "SEQ|TOTAL|PAYLOAD"
    seq_str, total_str, payload = message.split("|", 2)
    seq = int(seq_str)
    expected_total = int(total_str)
    
    print(f"[RECV] Packet #{seq + 1}/{expected_total} -> '{payload}'")
    
    # 5. Store the payload in a dictionary using its sequence number as the key
    received_packets[seq] = payload
    
    # 6. Check if we have collected every single piece
    if len(received_packets) == expected_total:
        print("\nAll packets arrived! Reassembling message...")
        # 7. Sort by sequence number (0, 1, 2...) so out-of-order packets fix themselves
        full_message = "".join(received_packets[i] for i in range(expected_total))
        print(f"FINAL RESULT: {full_message}\n")
        received_packets.clear()
