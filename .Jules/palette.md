## 2024-05-14 - Empty States and Existing CSS
**Learning:** This application prefers not to add new CSS classes or custom CSS if possible. Reusing existing UI wrapper classes (like `.property-card`) for empty states helps maintain visual consistency without violating rules against new custom CSS.
**Action:** Always wrap empty states (like empty lists) in the same container classes used by list items (e.g. `.property-card`) to maintain a consistent UI without needing to write or add new CSS styles.
