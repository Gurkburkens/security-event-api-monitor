from analyzer import count_failed_by_ip, find_suspicious_ips

events = [
    {"event_type": "LOGIN_FAILED", "source_ip": "192.0.2.10"},
    {"event_type": "LOGIN_FAILED", "source_ip": "192.0.2.10"},
    {"event_type": "LOGIN_SUCCESS", "source_ip": "192.0.2.10"}
]

result = count_failed_by_ip(events)
assert result == {"192.0.2.10": 2}
print("PASS: Failed login count per IP")

assert find_suspicious_ips({"192.0.2.10": 4}) == {}
assert find_suspicious_ips({"192.0.2.10": 5}) == {"192.0.2.10": 5}
assert find_suspicious_ips({"192.0.2.10": 6}) == {"192.0.2.10": 6}
print("PASS: Failed login threshold test")