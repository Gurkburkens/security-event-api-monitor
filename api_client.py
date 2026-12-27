import requests

def fetch_events(url, timeout):
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        events = response.json()
    except requests.exceptions.Timeout:
        return {"events": None, "status_code": None, "result": "TIMEOUT"}
    except requests.exceptions.ConnectionError:
        return {"events": None, "status_code": None, "result": "CONNECTION_ERROR"}
    except requests.exceptions.HTTPError:
        return {"events": None, "status_code": response.status_code, "result": "HTTP_ERROR"}
    except requests.exceptions.JSONDecodeError:
        return {"events": None, "status_code": response.status_code, "result": "INVALID_JSON"}
    if not validate_events(events):
        return {"events": None, "status_code": response.status_code, "result": "INVALID_DATA"}
    return {"events": events, "status_code": response.status_code, "result": "SUCCESS"}

def validate_events(data):
    if not isinstance(data, list):
        return False
    required_keys = ["id", "timestamp", "event_type", "username", "source_ip"]
    string_keys = ["timestamp", "event_type", "username", "source_ip"]
    for event in data:
        if not isinstance(event, dict):
            return False
        for key in required_keys:
            if key not in event:
                return False
        for key in string_keys:
            if not isinstance(event[key], str) or not event[key].strip():
                return False 
        if type(event["id"]) is not int:
            return False
    return True