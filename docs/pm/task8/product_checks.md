# Product TV checks

Task 8 specified `TV_WINDOW: no`. The TV session lasted zero seconds.

| Check | Status | Evidence available for the optimization report |
| --- | --- | --- |
| C1. Sampling detector activation | Skipped | Task 6 identified a reserve-shaped mapping in two of 113 processes. Activation remains unresolved. [Detector census](../task6/sampling_detector_cost.md) |
| C2. Native loader types | Skipped | The two Task 7 scenarios for the 14 unresolved launcher children remain the applicable bounds. [Native loader estimate](../task7/launcher_hydra_estimate.md) |
| C3. Product eager release on and off | Skipped | The armv7l experiment uses a re-implementation on public Tizen glibc. The product CPU cost and product trim increment remain unmeasured. |
