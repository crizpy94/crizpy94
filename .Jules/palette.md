## 2024-05-24 - Accessibility and Visual Consistency
**Learning:** Destructive buttons must use a darker shade (e.g., `#B71C1C` instead of pure red) to meet WCAG AA contrast against white backgrounds. Also, empty states should reuse existing UI wrapper classes (like `.property-card`) for visual consistency.
**Action:** Changed the inline CSS for `.btn-delete` to use `#B71C1C` and wrapped the empty state content in a `<div class="property-card">` block.
