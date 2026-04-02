## 2024-05-24 - Consistent Empty States and Contrast
**Learning:** Using raw text for empty states breaks visual consistency, and pure red for destructive buttons fails WCAG AA contrast guidelines.
**Action:** Wrap empty state text in existing UI wrapper classes (like `.property-card`) and use `#B71C1C` instead of pure red for buttons to improve accessibility and visual harmony without adding custom CSS.
