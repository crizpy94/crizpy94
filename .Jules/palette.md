## 2024-03-24 - Interactive States for Custom Elements
**Learning:** This codebase uses plain HTML/CSS without a utility class framework. Interactive custom elements lack default focus and hover states, harming keyboard accessibility.
**Action:** Always manually define `:hover` and `:focus-visible` (with `outline-offset`) for custom buttons to ensure accessibility.
