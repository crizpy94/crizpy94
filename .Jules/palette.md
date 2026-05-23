## 2024-05-24 - Safe Native Confirmations
**Learning:** When adding native `confirm()` dialogs in Django templates, interpolating variables directly into inline JavaScript can cause XSS vulnerabilities or syntax errors if quotes are unescaped.
**Action:** Always apply the `escapejs` filter (`{{ variable|escapejs }}`) when injecting server-side variables into inline JavaScript strings for dialogs.
