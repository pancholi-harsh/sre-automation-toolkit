import socket
import random
import time

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
target = ("127.0.0.1", 9999)

raw_data = "Packet switching was invented in the 1960s to survive network failures!"
chunk_size = 10

# 1. Chop the continuous string into small chunks of 10 characters
chunks = [raw_data[i:i + chunk_size] for i in range(0, len(raw_data), chunk_size)]
total_packets = len(chunks)

# 2. Create a list of numbered packets: (sequence_number, payload)
packets = list(enumerate(chunks))

# 3. Simulate the chaotic internet: shuffle the order of the packets!
random.shuffle(packets)

print(f"Sending {total_packets} scrambled packets...")
for seq, payload in packets:
    # 4. Attach our custom header so the receiver knows how to rebuild it
    packet_str = f"{seq}|{total_packets}|{payload}"
    
    # 5. Convert text into raw bytes and transmit over the loopback interface
    sock.sendto(packet_str.encode("utf-8"), target)
    print(f"[SENT] Packet #{seq + 1} (out of order)")
    time.sleep(0.3) # Pause slightly so you can watch it happen live
