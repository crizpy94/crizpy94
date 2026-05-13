## 2024-05-24 - Inline JS Template Variable XSS Prevention
**Learning:** Interpolating Django template variables into inline JavaScript (like `onclick="confirm(...)"`) without escaping can cause syntax errors and Cross-Site Scripting (XSS) vulnerabilities if the variable contains quotes or malicious code.
**Action:** Always use the `escapejs` filter (e.g., `{{ variable|escapejs }}`) when placing template variables inside inline JavaScript strings.
