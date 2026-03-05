## 2026-03-05 - Empty States in Constrained Environments
**Learning:** Reusing existing UI wrapper classes (like `.property-card`) instead of plain text for empty states maintains visual consistency without violating rules against adding custom CSS.
**Action:** Use existing structural classes to frame empty states where possible.

## 2026-03-05 - Improving Button Contrast
**Learning:** Pure red `#FF0000` on white does not meet WCAG AA contrast ratio standards. Using a darker red `#B71C1C` significantly improves readability and accessibility without compromising the destructive nature of the button.
**Action:** Always prefer `#B71C1C` or similar darker shades over pure red for delete/destructive action buttons to ensure better contrast.
