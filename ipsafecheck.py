import requests

# CONFIG

API_KEY = "0696fd10973e426bcf806c1f466570a9a894f09f1a54f8c8b6647070a611868297ed213452c0530e"

# GET PUBLIC IP

def get_public_ip():
    try:
        ip = requests.get("https://api.ipify.org").text
        return ip
    except Exception as e:
        print("Error getting IP:", e)
        return None


# CHECK IP REPUTATION

def check_ip(ip):
    url = "https://api.abuseipdb.com/api/v2/check"

    headers = {
        "Key": API_KEY,
        "Accept": "application/json"
    }

    params = {
        "ipAddress": ip,
        "maxAgeInDays": 90
    }

    try:
        response = requests.get(url, headers=headers, params=params)
        data = response.json()["data"]

        print("\n====== IP SAFETY REPORT ======")
        print(f"IP Address: {data['ipAddress']}")
        print(f"Country: {data['countryCode']}")
        print(f"ISP: {data['isp']}")
        print(f"Usage Type: {data['usageType']}")
        print(f"VPN/Proxy/Tor: {data['isTor'] or data['isWhitelisted']}")
        print(f"Abuse Score: {data['abuseConfidenceScore']} / 100")
        print(f"Total Reports: {data['totalReports']}")

        # Safety logic
        score = data['abuseConfidenceScore']

        if score == 0:
            print("\nSTATUS: SAFE ✅")
        elif score < 25:
            print("\nSTATUS: MOSTLY SAFE ⚠️")
        else:
            print("\nSTATUS: SUSPICIOUS / RISKY ❌")

    except Exception as e:
        print("Error checking IP:", e)


# MAIN

if __name__ == "__main__":
    ip = get_public_ip()

    if ip:
        print("Your Public IP:", ip)
        check_ip(ip)