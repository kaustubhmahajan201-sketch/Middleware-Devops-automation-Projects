# Project Documentation: URL Monitoring and Health Check

## Objective
Build a lightweight Python utility to check application URL availability, measure response time, and maintain a timestamped CSV report.

## Middleware support scenario
After an Apache HTTP Server or Tomcat restart, or after an application deployment, an administrator may need to verify that the application endpoint responds. This script provides a first-level URL availability check.

## URLs used in the execution evidence
- `http://127.0.0.1:8765/health` — local HTTP test service, expected HTTP 200.
- `http://127.0.0.1:8766/health` — no service listening on port 8766, expected connection failure.

These are local test endpoints, not public production URLs. Replace them with authorized application URLs when using the script in an environment.

## Workflow
1. Supply one or more HTTP/HTTPS URLs.
2. Python sends an HTTP request with a configurable timeout.
3. The script captures the HTTP status code and elapsed time.
4. HTTP 2xx/3xx responses are marked `UP`.
5. HTTP errors and connection failures are marked `DOWN`.
6. Results are appended to `url_monitoring_report.csv`.
7. Exit code is `1` if at least one URL is down; otherwise `0`.

## Execution
```bash
python url_health_check.py http://127.0.0.1:8765/health http://127.0.0.1:8766/health --timeout 2
```

## CSV fields
- `checked_at`: local timestamp.
- `url`: checked endpoint.
- `status_code`: HTTP status, or blank if no HTTP response was received.
- `response_time_ms`: elapsed request time.
- `result`: `UP` or `DOWN`.
- `error`: failure details, when available.

## What I learned
1. HTTP requests and URL handling in Python.
2. Exception handling for HTTP and connection failures.
3. Response-time measurement.
4. CSV report generation.
5. Exit codes for automation and scheduling.
6. Applying Python to middleware support.

## Production considerations
- Prefer a dedicated health/readiness endpoint.
- Set an appropriate timeout.
- Add retries/backoff to reduce transient false alarms.
- Define response-time thresholds based on service expectations.
- Schedule checks with cron or Windows Task Scheduler.
- Protect report files and implement retention.
- Do not hard-code or commit credentials.

## Limitations
This is a basic URL availability check, not a full synthetic transaction or performance monitor. It does not validate page content, authentication flows, database connectivity, or business transactions. HTTP 3xx responses are treated as `UP`.
