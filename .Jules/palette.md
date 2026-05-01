## 2024-05-18 - Missing Interactive States on Buttons
**Learning:** Custom buttons without utility classes lack visual feedback on focus and hover, violating keyboard accessibility.
**Action:** Always manually define `:hover` and `:focus-visible` (with `outline` and `outline-offset`) for custom interactive elements.
