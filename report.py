GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"


def print_header():
    print("=" * 50)
    print("SECURITY EVENT API MONITOR".center(50))
    print("=" * 50)


def print_overall_status(observations, analysis_success):
    if not analysis_success:
        print(f"{RED}OVERALL STATUS: ANALYSIS FAILED{RESET}")
    elif observations > 0:
        print(f"{YELLOW}OVERALL STATUS: ATTENTION REQUIRED{RESET}")
    else:
        print(f"{GREEN}OVERALL STATUS: NO OBSERVATIONS{RESET}")


def print_system_status(result):
    print("\nSYSTEM STATUS")
    print("-" * 50)
    if result["result"] == "SUCCESS":
        print(f"{'API connection:':<25}{GREEN}SUCCESS{RESET}")
    else:
        print(f"{'API connection:':<25}{RED}{result['result']}{RESET}")
    print(f"{'HTTP status:':<25}{result['status_code']}")
    if result["events"] is not None:    
        print(f"{'Events received:':<25}{len(result['events'])}")
    else:
        print(f"{'Events received:':<25}N/A")


def print_event_summary(events):
    successful_logins = 0
    failed_logins = 0
    unique_ips = set()

    for event in events:
        unique_ips.add(event["source_ip"])

        if event["event_type"] == "LOGIN_SUCCESS":
            successful_logins += 1
        elif event["event_type"] == "LOGIN_FAILED":
            failed_logins += 1

    print("\nEVENT ANALYSIS")
    print("-" * 50)
    print(f"{'Successful logins:':<25}{successful_logins}")
    print(f"{'Failed logins:':<25}{failed_logins}")
    print(f"{'Unique IP addresses:':<25}{len(unique_ips)}")


def print_security_checks(suspicious_ips, suspicious_users):
    print("\nSECURITY CHECK 1 - Repeated failed logins")
    print("-" * 50)

    if suspicious_ips:
        for ip, attempts in suspicious_ips.items():
            print(f"{YELLOW}[WARNING] {ip} - {attempts} failed attempts{RESET}")
    else:
        print(f"{GREEN}[OK] No matching events detected{RESET}")

    print("\nSECURITY CHECK 2 - Potential password spraying")
    print("-" * 50)

    if suspicious_users:
        for ip, users in suspicious_users.items():
            usernames = ", ".join(sorted(users))
            print(f"{YELLOW}[WARNING] {ip} - {len(users)} unique users{RESET}")
            print(f"          Users: {usernames}")
    else:
        print(f"{GREEN}[OK] No matching events detected{RESET}")


def print_summary(observations):
    print("\nSUMMARY")
    print("-" * 50)
    print(f"{'Security checks:':<25}2")
    print(f"{'Security observations:':<25}{observations}")
    print(f"{'Analysis status:':<25}{GREEN}COMPLETED{RESET}")
    print("=" * 50)


def print_error(result):
    print("\nERROR REPORT")
    print("-" * 50)
    print(f"{'Error type:':<25}{RED}{result['result']}{RESET}")
    if result["status_code"] is not None:
        print(f"{'HTTP status:':<25}{result['status_code']}")
    else:
        print(f"{'HTTP status:':<25}N/A")
    print(f"{'Analysis status:':<25}{RED}FAILED{RESET}")
    print("=" * 50)



