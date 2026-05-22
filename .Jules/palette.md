## 2024-05-20 - Prevent XSS in inline JS dialogs
**Learning:** When adding native browser dialogs (like `confirm()`) inline in Django templates (e.g. `onclick="return confirm('... {{ variable }}');"`), the variable must use the `escapejs` filter to prevent syntax errors and XSS.
**Action:** Always append `|escapejs` to Django template variables injected into inline JavaScript strings.
