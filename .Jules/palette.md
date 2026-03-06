
## 2024-03-06 - Empty State UI Consistency
**Learning:** Empty states (e.g., empty lists) should reuse existing UI wrapper classes (like `.property-card`) instead of plain text to maintain visual consistency without violating rules against adding custom CSS.
**Action:** When adding or modifying empty states, check for existing card or container classes used by populated states and wrap the empty state message in them.
