There is an Apache-style access log at /app/access.log. Parse it and write a JSON
summary to /app/report.json.

/app/report.json must be a single JSON object with exactly these three keys:

1. "total_requests" (integer) — the number of request lines in the log. Every
   non-empty line is one request; ignore blank lines.
2. "unique_ips" (integer) — the count of distinct client IP addresses. The client
   IP is the first whitespace-separated field on each line.
3. "top_path" (string) — the single most frequently requested path. The path is the
   request target inside the quoted request line (the token after the HTTP method,
   e.g. "/index.html" in "GET /index.html HTTP/1.1"). If two paths tie on count,
   this log has a unique maximum, so no tie-break is needed.

Do not modify /app/access.log. Write only /app/report.json.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
