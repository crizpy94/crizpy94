## 2025-02-17 - Simulated Interactions
**Learning:** For frontend-only simulations (like delete), users must be explicitly informed that no data is persisted to avoid deceptive UX.
**Action:** Always include a clear disclaimer in confirmation dialogs (e.g., "Simulation: No data will be deleted").

## 2025-02-17 - Visual Removal Pattern
**Learning:** Removing items abruptly is jarring. A smooth fade-out improves perceived performance and polish.
**Action:** Use `.fade-out` class with `opacity: 0` and `transition: opacity 0.5s` before removing from DOM.
