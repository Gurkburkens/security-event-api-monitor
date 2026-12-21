from api_client import fetch_events

url = "http://127.0.0.1:8000/security_events.json"

result = fetch_events(url, 5)

print("--- SECURITY EVENT API MONITOR 1.1 ---")

if result["result"] == "SUCCESS":
    events = result["events"]
    print("API connection: SUCCESS")
    print("HTTP status:", result["status_code"])
    print("Received events:", len(events))
    print("Data type:", type(events).__name__)

    if events:
        print("Event ID:", events[0]["id"])
        print("Username:", events[0]["username"])
        print("Type:", events[0]["event_type"])
        print("Source IP:", events[0]["source_ip"])
    else:
        print("No security events received.")
else:
    print("API connection:", result["result"])
    print("HTTP status:", result["status_code"])