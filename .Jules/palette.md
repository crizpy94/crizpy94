
## 2024-05-15 - Improve Empty State Consistency & Button Contrast
**Learning:** Pure red (#FF0000) often fails WCAG AA contrast ratios against white text and can be jarring for destructive actions. Wrapping empty state text in existing UI wrapper classes (like `.property-card`) significantly improves perceived consistency compared to plain unstyled text, without violating restrictions on adding new custom CSS.
**Action:** When implementing empty states, reuse existing container classes from populated states to maintain visual rhythm. Use slightly darker shades of red (e.g., `#B71C1C`) for destructive buttons to ensure sufficient contrast and accessibility.
