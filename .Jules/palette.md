## 2024-04-03 - Empty State and Contrast Accessibility
**Learning:** Empty states without structural wrappers look broken. Pure red buttons fail WCAG contrast guidelines and lack clear interactive feedback.
**Action:** Reuse existing container classes like `.property-card` for empty states. Use darker colors like `#B71C1C` for destructive actions with explicit `:hover` and `:focus-visible` states.
