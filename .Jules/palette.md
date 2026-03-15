## 2024-05-24 - Empty State Visual Consistency and Button Contrast
**Learning:** Pure red (`red`) on white backgrounds for destructive buttons fails WCAG AA contrast standards and appears too harsh; empty states without matching container styles break the visual grid layout pattern.
**Action:** Use a darker red shade (e.g., `#B71C1C`) for destructive buttons and wrap empty state messages in existing layout wrappers (like `.property-card`) to maintain consistent visual hierarchy and improve readability.
