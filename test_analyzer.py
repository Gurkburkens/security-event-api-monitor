from analyzer import count_failed_by_ip, find_suspicious_ips, collect_users_by_ip, find_password_spraying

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

user_events = [
    {"event_type": "LOGIN_FAILED", "source_ip": "192.0.2.10", "username": "anna"},
    {"event_type": "LOGIN_FAILED", "source_ip": "192.0.2.10", "username": "anna"},
    {"event_type": "LOGIN_FAILED", "source_ip": "192.0.2.10", "username": "erik"},
    {"event_type": "LOGIN_FAILED", "source_ip": "192.0.2.10", "username": "maria"}
]

users_by_ip = collect_users_by_ip(user_events)
assert users_by_ip == {"192.0.2.10": {"anna", "erik", "maria"}}
print("PASS: Unique users per IP")

assert find_password_spraying(users_by_ip) == {"192.0.2.10": {"anna", "erik", "maria"}}
print("PASS: Password spraying detection")

assert find_password_spraying({"192.0.2.10": {"anna", "erik"}}) == {}
assert find_password_spraying({"192.0.2.10": {"anna", "erik", "maria", "johan"}}) == {"192.0.2.10": {"anna", "erik", "maria", "johan"}}
print("PASS: Password spraying threshold tests")

successful_events = [
    {"event_type": "LOGIN_SUCCESS", "source_ip": "192.0.2.10", "username": "anna"},
    {"event_type": "LOGIN_SUCCESS", "source_ip": "192.0.2.10", "username": "erik"},
    {"event_type": "LOGIN_SUCCESS", "source_ip": "192.0.2.10", "username": "maria"}
]

assert collect_users_by_ip(successful_events) == {}
print("PASS: Successful logins ignored")