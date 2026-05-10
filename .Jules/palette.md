## 2024-05-24 - Inline JS template variables
**Learning:** When interpolating Django template variables into inline JavaScript strings (e.g., `onclick="return confirm('... {{ variable }} ...');"`), they must be escaped using `|escapejs` to prevent syntax errors and XSS vulnerabilities.
**Action:** Always append the `|escapejs` filter to variables used inside JavaScript string literals in Django templates.
