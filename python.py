# pip install requests. Run: python python.py 8.8.8.8
import sys
import requests

target = sys.argv[1] if len(sys.argv) > 1 else ""
url = "https://iptrustcheck.com/json" + ("/" + target if target else "")
ip = requests.get(url, timeout=10).json()
if "error" in ip:
    sys.exit(ip["error"])
print(f"{ip['ip']}: {ip['city']}, {ip['country']} ({ip['country_code']}) - {ip['org']} - type: {ip['type']}")
if ip["vpn"] or ip["tor"]:
    print("Looks like a VPN, proxy or Tor connection.")
