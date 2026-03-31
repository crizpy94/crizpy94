## 2024-10-24 - Empty State Visual Consistency and Button Contrast
**Learning:** Empty states without structural wrappers (like `.property-card`) break the visual rhythm of lists. Pure red (`red`) fails WCAG AA contrast standards for white text on interactive elements.
**Action:** Reuse existing item wrappers for empty states to maintain visual consistency. Use `#B71C1C` or similar darker shades for destructive actions to meet contrast standards.
