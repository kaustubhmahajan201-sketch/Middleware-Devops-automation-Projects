#!/usr/bin/env python3
"""URL monitoring and health check utility for middleware support."""
import argparse
import csv
import os
import time
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

def check_url(url, timeout):
    started = time.perf_counter()
    checked_at = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    try:
        request = Request(url, headers={"User-Agent": "Kaustubh-URL-Monitor/1.0"})
        with urlopen(request, timeout=timeout) as response:
            status = response.status
            elapsed_ms = round((time.perf_counter() - started) * 1000, 2)
            return {
                "checked_at": checked_at, "url": url, "status_code": status,
                "response_time_ms": elapsed_ms,
                "result": "UP" if 200 <= status < 400 else "DOWN", "error": ""
            }
    except HTTPError as exc:
        elapsed_ms = round((time.perf_counter() - started) * 1000, 2)
        return {
            "checked_at": checked_at, "url": url, "status_code": exc.code,
            "response_time_ms": elapsed_ms, "result": "DOWN",
            "error": f"HTTP error: {exc.code} {exc.reason}"
        }
    except (URLError, TimeoutError, OSError) as exc:
        elapsed_ms = round((time.perf_counter() - started) * 1000, 2)
        reason = getattr(exc, "reason", exc)
        return {
            "checked_at": checked_at, "url": url, "status_code": "",
            "response_time_ms": elapsed_ms, "result": "DOWN", "error": str(reason)
        }

def main():
    parser = argparse.ArgumentParser(description="Monitor URL availability and response time.")
    parser.add_argument("urls", nargs="+", help="One or more HTTP/HTTPS URLs")
    parser.add_argument("--timeout", type=float, default=5.0, help="Request timeout in seconds")
    parser.add_argument("--csv", default="url_monitoring_report.csv", help="CSV output file")
    args = parser.parse_args()

    results = [check_url(url, args.timeout) for url in args.urls]
    print("\nURL HEALTH CHECK")
    print("-" * 88)
    print(f"{'RESULT':<8} {'STATUS':<8} {'TIME (ms)':<12} URL")
    print("-" * 88)
    for item in results:
        status = item["status_code"] if item["status_code"] != "" else "N/A"
        print(f"{item['result']:<8} {str(status):<8} {item['response_time_ms']:<12} {item['url']}")
        if item["error"]:
            print(f"         Error: {item['error']}")

    fields = ["checked_at", "url", "status_code", "response_time_ms", "result", "error"]
    file_exists = os.path.exists(args.csv)
    with open(args.csv, "a", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fields)
        if not file_exists or os.path.getsize(args.csv) == 0:
            writer.writeheader()
        writer.writerows(results)

    print("-" * 88)
    print(f"Results saved to: {args.csv}")
    return 1 if any(item["result"] == "DOWN" for item in results) else 0

if __name__ == "__main__":
    raise SystemExit(main())
