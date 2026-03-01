## 2024-05-24 - Clear Communication for Simulated Optimistic UI Updates
**Learning:** When performing optimistic UI updates (like deletion) without backend persistence, users can easily be misled into thinking data was permanently removed. A purely visual removal can cause deceptive UX.
**Action:** Always explicitly state when an action is a "simulation" (e.g., in the confirmation dialog) if the change won't be saved. This sets accurate user expectations while still providing immediate feedback.
