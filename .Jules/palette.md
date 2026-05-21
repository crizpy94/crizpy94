## 2024-05-24 - Escaping inline JS in Django Templates
**Learning:** When interpolating Django template variables into inline JavaScript strings (like `onclick="return confirm('... {{ variable }} ...');"`), failing to escape them properly can cause syntax errors or Cross-Site Scripting (XSS) vulnerabilities if the variable contains quotes.
**Action:** Always use the `escapejs` filter (e.g., `{{ variable|escapejs }}`) for Django variables rendered within JavaScript string literals.
