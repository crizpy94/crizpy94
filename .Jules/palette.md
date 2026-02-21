## 2025-02-12 - [Simulation Mode for Prototypes]
**Learning:** When implementing interactive features without backend support (e.g., delete), explicitly labeling actions as 'Simulation' in confirmation dialogs prevents user confusion about data persistence.
**Action:** Use `(Simulation: ...)` suffix in confirmation messages for non-persisting actions.
