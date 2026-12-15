
# Amperite Build Info
Build date: 2026-12-14
Source: ~/amperite-build/src
Git commit: 34a5541 (v0.7.3 code, CMakeLists says 0.2.1)
CUDA: 13.1 (rootless from ~/.hermes/cache/scratch/cuda13-build)
Architecture: sm_86 (RTX 3090)

## Hy4-flash TEST (:8093) - OPTIMIZED
Config: basalt_config.hy4_test_8093.json
Changes from baseline:
  - resident-budget-gib: 56 (was 48)
  - spec: default (6)
  - expert-cache: auto
  - gpu-mode: peer (GPU 1,2)

Speed results:
  - Short completion (300 tok): 56.3 tok/s
  - Temperature 1.0: 64.6 tok/s
  - Quality tests: 43-51 tok/s average
  - Self-analysis: PASSED (code, logic, answers)

Status: STABLE, ready for production use
