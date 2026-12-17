import requests

def fetch_events(url, timeout):
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()
    events = response.json()
    return {"events": events, "status_code": response.status_code}