## 2024-05-22 - [Inline Styles for Micro-Interactions]
**Learning:** Adding new CSS classes for simple micro-interactions (like fade-outs) in Django templates is discouraged to avoid CSS bloat and specificity issues.
**Action:** Use inline styles via JavaScript (e.g., `element.style.transition = 'opacity 0.5s'`) for isolated transitions instead of adding new classes to the stylesheets.
