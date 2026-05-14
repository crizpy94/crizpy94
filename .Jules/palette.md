## 2024-05-14 - Escaping template variables in JS
**Learning:** Interpolating Django template variables into inline JavaScript strings (e.g., confirm dialogs) can cause syntax errors and XSS vulnerabilities if the variable contains quotes or malicious scripts.
**Action:** Always use the `escapejs` filter (e.g., `{{ variable|escapejs }}`) when inserting server-side variables into client-side scripts.
