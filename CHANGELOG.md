# Changelog

All notable changes to this project will be documented in this file.

## [0.7.3] - 2026-12-14

### Added
- DFly2 drafter support for Hy4-flash (v0.5.0+ code)
- Optimized configuration for Hy4 on GPU1+GPU2 (resident-budget-gib=56)
- GPU power monitoring script (gpu-power-monitor.sh)
- Comprehensive testing results with power consumption metrics

### Changed
- Updated build to v0.7.3 code (commit 34a5541)
- Improved expert cache management for multi-GPU setups

### Fixed
- Build version stamp visible in systemd logs
- Port collision detection in run scripts

## [0.2.1] - 2026-11-03

### Initial release
- Basic Qwen4-35B-A3B support
- NVFP4 quantization
- Single GPU serving

