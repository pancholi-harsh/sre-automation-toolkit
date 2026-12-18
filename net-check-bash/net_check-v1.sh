#!/bin/bash

# Check arguments
if [ $# -lt 2 ]; then
    echo "Usage: $0 <Domain/IP> <Port>"
    echo "Example: $0 google.com 443"
    echo "Example: $0 8.8.8.8 53"
    exit 1
fi

TARGET=$1
PORT=$2

echo "=========================================="
echo " Starting Network Check: $TARGET (Port: $PORT)"
echo "=========================================="

# 1. Local Socket & Port State Check (ss)
echo -e "\n[1] Local Socket Check (ss)..."
if ss -tuln | grep -q ":$PORT "; then
    echo "ℹ️ NOTE: Local machine is actively listening on port $PORT"
else
    echo "ℹ️ Local port $PORT is not listening (expected if testing a remote host)"
fi

# 2. Target Input & DNS Check (dig)
echo -e "\n[2] Target Resolution Check (dig)..."
# Regex check to see if TARGET is already an IPv4 address
if [[ $TARGET =~ ^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
    IP=$TARGET
    echo "✅ INFO: Target is already an IP address ($IP) - skipping DNS lookup"
else
    IP=$(dig +short "$TARGET" | grep -E '^[0-9.]+$' | head -n 1)
    if [ -n "$IP" ]; then
        echo "✅ SUCCESS: Resolved $TARGET to $IP"
    else
        echo "❌ FAILED: Could not resolve IP from DNS name"
        exit 1
    fi
fi

# 3. Basic Connectivity Check (ping)
echo -e "\n[3] Connectivity Check (ping)..."
if ping -c 3 -W 2 "$IP" > /dev/null 2>&1; then
    echo "✅ SUCCESS: $IP is reachable on the network"
else
    echo "⚠️ WARNING: Ping may be blocked or host is down"
fi

# 4. Port & Firewall Check (nc)
echo -e "\n[4] Port & Firewall Check (nc)..."
if nc -zv -w 3 "$IP" "$PORT" > /dev/null 2>&1; then
    echo "✅ SUCCESS: Port $PORT is open and accepting connections"
else
    echo "❌ FAILED: Port $PORT is closed or blocked by a firewall"
fi

# 5. Path & Packet Loss Check (mtr)
echo -e "\n[5] Path & Latency Report (mtr)..."
if command -v mtr > /dev/null 2>&1; then
    mtr -rwc 5 "$IP"
else
    echo "ℹ️ 'mtr' is not installed (To install: sudo apt install mtr-tiny)"
fi

# 6. Quick Packet Capture Check (tcpdump)
echo -e "\n[6] Packet Capture Check (tcpdump)..."
if [ "$EUID" -ne 0 ]; then
    echo "⚠️ SKIPPED: Run script with 'sudo' to capture packets with tcpdump"
elif command -v tcpdump > /dev/null 2>&1; then
    echo "Capturing up to 3 packets for host $IP on port $PORT (5s timeout)..."
    # Trigger a quick connection in the background so tcpdump has traffic to catch
    (sleep 1; nc -zv -w 2 "$IP" "$PORT" > /dev/null 2>&1) &
    timeout 5 tcpdump -nn -c 3 host "$IP" and port "$PORT" 2>/dev/null
else
    echo "ℹ️ 'tcpdump' is not installed (To install: sudo apt install tcpdump)"
fi

echo -e "\n=========================================="
echo " Check Complete!"
echo "=========================================="
