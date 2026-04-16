## 2024-04-16 - Custom Interactive States for A11y
**Learning:** In plain HTML/CSS codebases without utility frameworks, interactive elements like buttons often lack essential visual feedback. Screen readers and keyboard navigators are negatively impacted without explicit focus outlines.
**Action:** Manually add `:hover` and `:focus-visible` pseudo-classes with `outline-offset` to all custom interactive components to ensure accessibility guidelines are met.
