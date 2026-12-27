from api_client import fetch_events
import analyzer
import report

url = "http://127.0.0.1:8000/security_events.json"

result = fetch_events(url, 5)

report.print_header()

if result["result"] == "SUCCESS":
    events = result["events"]
    failed_attempts = analyzer.count_failed_by_ip(events)
    suspicious_ips = analyzer.find_suspicious_ips(failed_attempts)

    users_by_ip = analyzer.collect_users_by_ip(events)
    suspicious_users = analyzer.find_password_spraying(users_by_ip)

    observations = len(suspicious_ips) + len(suspicious_users)

    report.print_overall_status(observations, True)
    report.print_system_status(result)
    report.print_event_summary(events)
    report.print_security_checks(suspicious_ips, suspicious_users)
    report.print_summary(observations)
else:
    report.print_overall_status(0, False)
    report.print_error(result)