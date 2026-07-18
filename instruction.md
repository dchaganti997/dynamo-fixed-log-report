Analyze the Apache-style access log at /app/access.log and write the result to /app/report.json. Do not modify /app/access.log.

Success criteria:

1. /app/report.json must be valid JSON containing exactly these keys: "total_requests", "unique_ips", and "top_path".
2. "total_requests" must equal the number of non-empty request records in /app/access.log, and "unique_ips" must equal the number of distinct client IP addresses.
3. "top_path" must be the request path that occurs most frequently in /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
