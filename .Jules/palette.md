## 2025-02-12 - [Simulation Transparency]
**Learning:** This app uses client-side simulations for missing backend features (like deletion). It is critical to explicitly label these actions as "Simulation" in UI feedback (e.g., confirmation dialogs) to avoid deceptive patterns where users believe data is permanently modified.
**Action:** Always include "(Simulation: ...)" disclaimer in any optimistic UI or mock interactions within this codebase.
