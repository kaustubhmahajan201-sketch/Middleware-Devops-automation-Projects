# URL Monitoring and Health Check Using Python

## Project overview
This Python utility checks application URL availability, captures HTTP status codes, measures response time, and appends timestamped results to a CSV report. It is intended as a practical automation exercise for middleware and application support.

## Middleware use case
After an Apache HTTP Server or Tomcat restart, or after an application deployment, an administrator can run a quick endpoint check. A failed check can prompt further investigation of server logs, listener ports, reverse-proxy settings, load-balancer health, DNS, and network connectivity.

## Features
- Checks one or more HTTP/HTTPS URLs.
- Configurable request timeout.
- Displays HTTP status and response time in milliseconds.
- Classifies HTTP 2xx/3xx responses as `UP`.
- Classifies HTTP errors and connection failures as `DOWN`.
- Appends results to `url_monitoring_report.csv`.
- Returns exit code `1` if any URL is down.
- Uses Python standard-library modules only.

## Requirements
- Python 3.8+
- Network access to target URLs
- No third-party packages

## Project structure
```text
URL-Monitoring-Health-Check/
├── url_health_check.py
├── README.md
├── PROJECT_DOCUMENTATION.md
├── requirements.txt
├── .gitignore
└── screenshots/
    ├── execution_output.png
    └── execution_output.txt
```

## Run the demonstrated check
The execution evidence uses these same local test URLs:

- Expected healthy endpoint: `http://127.0.0.1:8765/health` (HTTP 200)
- Expected unavailable endpoint: `http://127.0.0.1:8766/health` (connection refused)

```bash
python url_health_check.py http://127.0.0.1:8765/health http://127.0.0.1:8766/health --timeout 2
```

The healthy endpoint requires a local HTTP service listening on port 8765. The second URL intentionally targets port 8766, where no service should be listening. For an application check, replace the local URLs with endpoints you are authorized to monitor.

## Output
The script prints the result, HTTP status, response time, and any error. It also appends the timestamp and result fields to `url_monitoring_report.csv`.

## What I learned
- Sending HTTP requests and handling URL responses.
- Using exception handling for HTTP and connection failures.
- Measuring response time.
- Writing monitoring results to CSV.
- Returning process exit codes for schedulers and automation.
- Applying Python to a middleware-support use case.

## Future enhancements
- Schedule checks using cron or Windows Task Scheduler.
- Add retries and response-time thresholds.
- Send email or Teams alerts.
- Read target URLs from a configuration file.
- Add report retention and log rotation.

## Operational notes
Monitor only endpoints you own or are authorized to test. Do not commit credentials, tokens, or other secrets. A successful HTTP response confirms endpoint reachability, not full application or backend health. HTTP 3xx responses are treated as `UP`.
