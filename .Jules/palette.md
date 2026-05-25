## 2024-05-25 - Safe Inline JS Variables in Django
**Learning:** Interpolating Django template variables into inline JavaScript (like `confirm()` dialogs) can cause syntax errors or XSS vulnerabilities if the data contains quotes.
**Action:** Always use the `escapejs` filter (e.g., `{{ variable|escapejs }}`) when placing Django variables inside JavaScript strings.
