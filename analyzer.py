MAX_FAILED_LOGINS = 5
MIN_UNIQUE_USERS = 3


def count_failed_by_ip(events):
    failed_attempts = {}

    for event in events:
        if event["event_type"] == "LOGIN_FAILED":
            ip = event["source_ip"]

            if ip not in failed_attempts:
                failed_attempts[ip] = 0

            failed_attempts[ip] += 1

    return failed_attempts


def find_suspicious_ips(failed_attempts):
    suspicious_ips = {}

    for ip, attempts in failed_attempts.items():
        if attempts >= MAX_FAILED_LOGINS:
            suspicious_ips[ip] = attempts

    return suspicious_ips