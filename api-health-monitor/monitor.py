import requests

WEBHOOK_URL = "https://discord.com/api/webhooks/1580709438132715552/YXNW2_B3gqQ7Gw-YRbJD6gE7zQdsbGbBX2VBtP3ZX8QqOP6Gy5_bNU6hBfVzNTHIugUF"

WEBSITES = [
    "https://google.com",
    "https://httpbin.org",
    "https://httpbin.org"
]

MAX_RESPONSE_TIME = 2.0

def send_alert(message):
    payload = {"content": message}  # Change "content" to "text" if using Slack
    requests.post(WEBHOOK_URL, json=payload)

# --- Main Monitoring Loop ---
for url in WEBSITES:
    try:
        response = requests.get(url, timeout=5)
        load_time = round(response.elapsed.total_seconds(), 2)

        if response.status_code != 200:
            alert_msg = f"❌ **API DOWN:** `{url}` returned HTTP {response.status_code}"
            print(alert_msg)
            send_alert(alert_msg)

        elif load_time > MAX_RESPONSE_TIME:
            alert_msg = f"⚠️ **API SLOW:** `{url}` took {load_time}s (Threshold: {MAX_RESPONSE_TIME}s)"
            print(alert_msg)
            send_alert(alert_msg)

        else:
            print(f"✅ HEALTHY: {url} ({load_time}s)")

    except requests.exceptions.RequestException as error:
        alert_msg = f"🚨 **CONNECTION FAILED:** Could not reach `{url}`"
        print(alert_msg)
        send_alert(alert_msg)