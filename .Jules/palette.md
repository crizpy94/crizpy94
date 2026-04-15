## 2024-05-24 - Add focus visible styles for keyboard navigation
**Learning:** Custom elements in this codebase lack default interactive states (like focus rings) because it relies on plain HTML/CSS rather than a component library. Without explicit `:focus-visible` styles, keyboard users cannot see which element has focus.
**Action:** Always manually define `:hover` and `:focus-visible` states (with `outline` and `outline-offset`) for custom interactive elements like buttons to ensure keyboard accessibility and visual feedback.
