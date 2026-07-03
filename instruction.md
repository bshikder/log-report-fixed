Analyze the Apache-style access log at /app/access.log and write a JSON report to /app/report.json. Do not modify /app/access.log.

Success criteria:
1. /app/report.json exists and contains valid JSON object data, not free-form text.
2. The JSON object has exactly these keys: "total_requests", "unique_ips", and "top_path".
3. "total_requests" is the number of non-empty log entries in /app/access.log.
4. "unique_ips" is the number of distinct client IP addresses, using the first whitespace-delimited field from each non-empty log entry.
5. "top_path" is the request path that appears most often inside the quoted HTTP request portion of the log entries, such as "/index.html".

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
