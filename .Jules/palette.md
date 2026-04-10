## 2026-04-10 - Focus Visible Styles for Custom Buttons
**Learning:** Custom button styles in this app (like `.btn-delete`) strip default borders and background colors without explicitly replacing the browser's default focus ring, making keyboard navigation invisible and inaccessible for users relying on tab navigation.
**Action:** Always include explicitly defined `:focus-visible` styles (e.g., `outline: 2px solid black; outline-offset: 2px;`) whenever stripping default browser button styles to ensure keyboard accessibility.
