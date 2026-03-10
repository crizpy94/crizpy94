## 2024-05-18 - Consistent Empty States & Destructive Button Contrast
**Learning:** Empty states rendered as plain text disrupt visual flow when users expect a list of uniformly styled cards. Also, pure red buttons on white backgrounds fail to meet WCAG AA contrast standards.
**Action:** Reuse existing wrapper classes (like `.property-card`) for empty states to maintain visual consistency. Use a darker shade of red (e.g., `#B71C1C`) for destructive actions to meet contrast standards.
