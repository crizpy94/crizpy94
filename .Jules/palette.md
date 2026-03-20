## 2024-05-16 - Empty States and Destructive Buttons
**Learning:** Empty states without styling (like a raw `<p>`) feel broken or out of place compared to the list items. Destructive buttons using plain `red` fail WCAG AA contrast against white text.
**Action:** Always wrap empty states in the same wrapper classes used for list items (e.g., `.property-card`) to maintain visual rhythm. Use `#B71C1C` instead of `red` for destructive actions to meet contrast standards.
