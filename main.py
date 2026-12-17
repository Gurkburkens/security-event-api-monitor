from api_client import fetch_events

url = "http://127.0.0.1:8000/security_events.json"

result = fetch_events(url, 5) 
events = result["events"]
print("--- SECURITY EVENT API MONITOR 1.0 ---")
print("API connection: SUCCESS")
print("HTTP status:", result["status_code"])
print("Received events:", len(events))
print("Data type:", type(events).__name__)
print("Event ID:", events[0]["id"])
print("Username:", events[0]["username"])
print("Type:", events[0]["event_type"])
print("Source IP:", events[0]["source_ip"])
