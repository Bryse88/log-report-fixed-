An Apache-style access log is at /app/access.log, one HTTP request per non-empty line. The client IP is the first whitespace-separated field, and the request path is the target of the quoted request line (the /index.html in "GET /index.html HTTP/1.1").

Write a summary as a single JSON object to /app/report.json with exactly these keys: total_requests (integer, the number of request entries), unique_ips (integer, the number of distinct client IPs), and top_path (string, the path requested most often).

Success criteria: /app/report.json exists and is a JSON object whose keys are exactly total_requests, unique_ips, and top_path; total_requests equals the number of request entries; unique_ips equals the number of distinct client IPs; top_path equals the most frequently requested path.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
