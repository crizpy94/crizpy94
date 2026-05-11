## 2024-05-11 - Safe Inline JS Confirmations
**Learning:** When implementing inline JavaScript confirmations (like `onclick="return confirm(...)"`), interpolating Django template variables without escaping can introduce XSS vulnerabilities.
**Action:** Always apply the `escapejs` filter to template variables within inline JavaScript strings.
