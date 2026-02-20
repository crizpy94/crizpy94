## 2024-05-23 - Handling Optimistic UI without Backend Support
**Learning:** Sometimes the backend is not ready for a requested interaction. Implementing a "Simulation" mode with clear user feedback (e.g., in the confirmation dialog) avoids deceptive UX while still allowing frontend progress and testing.
**Action:** When implementing optimistic UI without persistence, explicitly state "Simulation" or "Demo" in the UI to manage user expectations.
