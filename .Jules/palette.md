## 2024-05-24 - Empty States Visually Match Content
**Learning:** Raw text for empty states (like "No properties found.") looks out of place and breaks visual flow when the main content uses card layouts.
**Action:** Reuse existing wrapper classes (like `.property-card`) to wrap empty state messages. This maintains consistent spacing and borders without violating constraints against adding new custom CSS.
