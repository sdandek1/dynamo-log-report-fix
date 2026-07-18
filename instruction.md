The Apache-style access log is at /app/access.log. Parse it and write a JSON
summary to /app/report.json with exactly these keys:

- "total_requests": integer count of non-empty log lines
- "unique_ips": integer count of distinct client IP addresses (first field of each line)
- "top_path": the request path that appears most often (the path after the HTTP method
  inside the quoted request). If there is a tie, pick the path that appears first in
  the log among the tied paths.

Success criteria:
1. /app/report.json exists and is valid JSON.
2. total_requests equals the number of non-empty lines in /app/access.log.
3. unique_ips equals the number of distinct client IPs in /app/access.log.
4. top_path equals the most frequent request path in /app/access.log (tie-break: first appearance).

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
