## 2024-05-24 - Safe Inline JS Variables
**Learning:** When interpolating Django template variables into inline JS strings (like `confirm('... {{ variable }} ...')`), `escapejs` must be used to prevent XSS.
**Action:** Always use the `escapejs` filter for inline JS string interpolation in Django templates.
