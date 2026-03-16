## 2024-05-24 - Empty State and Button Contrast
**Learning:** Empty states without a visual container disrupt layout consistency. Plain text "No properties found" appears detached compared to populated states wrapped in cards. Also, standard `red` buttons on white background fail WCAG AA contrast.
**Action:** Always wrap empty state messages in the standard list item container class (e.g., `.property-card`) to maintain grid/list rhythm. Use darker shades like `#B71C1C` for destructive actions to ensure accessibility.
