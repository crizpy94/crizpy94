## 2026-03-07 - [Empty State Visual Consistency and Destructive Action A11y]
**Learning:** Reusing existing wrapper classes (like `.property-card`) for empty states provides a consistent and polished look without needing new CSS. Pure red fails WCAG AA contrast standards for destructive actions on white backgrounds, while darker shades like `#B71C1C` succeed.
**Action:** Default to reusing card wrapper components for empty lists instead of raw text, and always check WCAG contrast for red elements used for destructive buttons/icons.
