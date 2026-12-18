#!/bin/bash

# Target host and port to test (you can change these)
TARGET_HOST="google.com"
TARGET_IP="8.8.8.8"
TARGET_PORT="443"

echo "=========================================="
echo "   AUTOMATED NETWORK DIAGNOSTIC CHECK"
echo "=========================================="

# 1. Check Local IP Address
echo -e "\n[1] Checking Local Network Interface..."
ip -br addr show | grep UP

# 2. Check Basic Internet Connectivity (Ping IP)
echo -e "\n[2] Testing Raw Connectivity to $TARGET_IP..."
if ping -c 2 -W 2 "$TARGET_IP" > /dev/null 2>&1; then
    echo "SUCCESS: Reachable ($TARGET_IP)"
else
    echo "FAILED: Cannot reach $TARGET_IP. Check gateway or firewall."
    exit 1
fi

# 3. Check DNS Resolution
echo -e "\n[3] Testing DNS Resolution for $TARGET_HOST..."
if nslookup "$TARGET_HOST" > /dev/null 2>&1; then
    RESOLVED_IP=$(dig +short "$TARGET_HOST" | head -n 1)
    echo "SUCCESS: $TARGET_HOST resolved to $RESOLVED_IP"
else
    echo "FAILED: DNS lookup failed. Check /etc/resolv.conf."
fi

# 4. Check Specific Port Connectivity (TCP Handshake)
echo -e "\n[4] Testing Port $TARGET_PORT on $TARGET_HOST..."
if timeout 3 bash -c "</dev/tcp/$TARGET_HOST/$TARGET_PORT" 2>/dev/null; then
    echo "SUCCESS: Port $TARGET_PORT is OPEN."
else
    echo "FAILED: Port $TARGET_PORT is CLOSED or blocked by a firewall."
fi

# 5. Check Packet Loss & Latency
echo -e "\n[5] Checking Latency & Packet Loss (5 packets)..."
ping -c 5 -q "$TARGET_HOST" | tail -n 2

echo -e "\n=========================================="
echo "            CHECK COMPLETE"
echo "=========================================="
