import requests

WEBHOOK_URL = "https://discord.com/api/webhooks/1580694717753196736/_HD9lypOxZHBDgLUkzJP2t84hqJiHNJb1AUHEmQZJNpccGLzED0eXH2dPz_u8X3XVyCy"

def send_alert(message):
    payload = {"content": message} # Note: Slack uses {"text": message}
    response = requests.post(WEBHOOK_URL, json=payload)
    if response.status_code in {200, 201, 204}:
        print("Alert sent successfully.")
    else:
        print("Failed to send alert:", response.status_code)

error_lines = []

# open the log file and read it line by line
with open("server.log", "r") as file:
    for line in file:
        # Check if the line contains server issues
        if "ERROR" in line or "CRITICAL" in line:
            error_lines.append(line.strip())

error_count = len(error_lines)
THRESHOLD = 2

if error_count >= THRESHOLD:
    send_alert (f"ALERT: {error_count} critical issues detected!\n" + "\n".join(error_lines))
    for err in error_lines:
        print(f" - {err}")
else:
    print(f"System healthy. Errors found: {error_count}")