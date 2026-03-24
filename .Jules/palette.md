## 2024-03-10 - Empty States and Consistency
**Learning:** For empty states (like empty property lists), presenting unstyled plain text breaks visual consistency.
**Action:** Reuse existing UI wrapper classes (like `.property-card`) to wrap empty states to maintain a consistent visual experience without needing custom CSS. Also, ensure destructive buttons like delete buttons use darker shades (e.g., `#B71C1C` instead of pure red) to meet WCAG AA contrast standards.
