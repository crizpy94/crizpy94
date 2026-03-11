## 2026-03-11 - Accessible Contrasts and Empty State Visual Consistency
**Learning:** Pure red (#FF0000) does not meet WCAG AA contrast standards for white text. Additionally, empty states lacking structural layout (like floating plain text instead of wrapping in an existing UI container like `.property-card`) break visual consistency and make the UI feel incomplete.
**Action:** Always use darker, accessible reds (e.g., #B71C1C) for destructive actions against white backgrounds. Reuse existing wrapper classes (like `.property-card`) for empty states to maintain a stable, uniform layout grid.
