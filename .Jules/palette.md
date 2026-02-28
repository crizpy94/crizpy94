## 2024-05-16 - Explicitly State "Simulation" for Optimistic UI
**Learning:** The property delete function in `list.html` relies on optimistic UI without backend persistence. This can lead to deceptive UX if the user believes an action was permanent when it was not.
**Action:** The `window.confirm()` message must explicitly state it is a 'simulation' (e.g., `(Simulation)`) to avoid deceptive UX when performing optimistic UI updates without backend persistence.
