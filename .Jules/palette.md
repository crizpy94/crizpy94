## 2026-03-14 - Empty State Consistency & Button Contrast
**Learning:** Empty states should reuse existing UI structural classes (like `.property-card`) to prevent layout shifts and maintain visual consistency. Pure red buttons can fail WCAG contrast requirements.
**Action:** Always wrap empty state messages in the primary card/container class used for populated lists. Use darker shades (e.g., `#B71C1C`) for destructive actions instead of pure red.
