import subprocess
import re
import time

def get_wifi_signal():
    # 1. Run the native Windows wireless diagnostic command silently
    output = subprocess.check_output("netsh wlan show interfaces", shell=True).decode("utf-8", errors="ignore")
    
    # 2. Use Regular Expressions (regex) to extract the Signal % and Radio Type
    signal_match = re.search(r"Signal\s*:\s*(\d+)%", output)
    radio_match = re.search(r"Radio type\s*:\s*(.+)", output)
    
    signal = int(signal_match.group(1)) if signal_match else 0
    radio = radio_match.group(1).strip() if radio_match else "Unknown"
    return signal, radio

def test_packet_delivery(host="8.8.8.8"):
    # 3. Send 4 ICMP echo packets (-n 4) with a 1-second timeout (-w 1000)
    cmd = f"ping -n 4 -w 1000 {host}"
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    
    # 4. Extract packet loss percentage and average latency (ms) from Windows ping output
    loss_match = re.search(r"\((\d+)% loss\)", result.stdout)
    time_match = re.search(r"Average = (\d+)ms", result.stdout)
    
    loss = int(loss_match.group(1)) if loss_match else 100
    latency = int(time_match.group(1)) if time_match else -1
    return loss, latency

print("Walk around your house with your laptop. Press Ctrl+C to stop.\n")
print(f"{'TIME':<10} | {'RADIO':<10} | {'SIGNAL':<8} | {'LOSS':<6} | {'LATENCY'}")
print("-" * 55)

try:
    while True:
        # 5. Gather physical layer data (radio) and network layer data (ping)
        sig, rad = get_wifi_signal()
        loss, lat = test_packet_delivery()
        current_time = time.strftime("%H:%M:%S")
        
        # 6. Print a clean, aligned telemetry row
        print(f"{current_time:<10} | {rad:<10} | {sig:>6}% | {loss:>4}% | {lat} ms")
        time.sleep(2)
except KeyboardInterrupt:
    print("\nScan complete.")
