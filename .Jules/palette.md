## 2026-05-30 - Added confirmation dialog for delete action
**Learning:** Destructive actions like deleting a property should always require confirmation to prevent accidental data loss. This was surprisingly well received as a simple but critical UX enhancement.
**Action:** Always include a confirmation step (like a native `confirm()` dialog) for any destructive action, ensuring dynamic data interpolated into the JS string is properly escaped using `escapejs` to prevent syntax errors and XSS.
