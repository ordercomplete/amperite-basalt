# Amperite Build — ОСНОВНА ЗБІРКА
Build date: 2026-12-14 13:33
Source: ~/amperite-build/src
Git commit: 34a5541 (v0.7.3 code)
CUDA: 13.1 (rootless)
Architecture: sm_86 (RTX 3090)

## Статус: ОСНОВНА ЗБІРКА
- Всі батники в ~/bin/ вказують на цю збірку
- Стару збірку v0.2.1 заархівовано в amperite-v0.2.1-archive-20261214.tar.gz

## Конфігурації:
- Qwen4 GPU0: basalt_config.qwen4_gpu0_nvme.json (:8089)
- Qwen4 GPU1 TEST: basalt_config.qwen4_test_8094.json (:8094)
- Hy4 GPU1+GPU2 TEST: basalt_config.hy4_test_8093.json (:8093) [OPTIMIZED: budget=56]
- Hy4 3GPU: basalt_config.hy4_3gpu_nvme.json (:8092)

## Швидкість (Qwen4 на GPU1):
- Короткі: 162 tok/s
- Середні: 229 tok/s  
- Довгі: 219 tok/s

## Швидкість (Hy4 на GPU1+GPU2):
- Довгі відповіді: 56 tok/s
- Quality tests: 43-51 tok/s


## Виправлення 2026-12-14 15:38
- `amperite-v0.2.1-archive-20261214.tar.gz` перестворено (93 MB, 2518 записів); старий 45-байтовий файл збережено як `.broken-45b`.
- `check-build-version.sh` скопійовано в `~/bin/`; виправлено парсинг дати (година більше не обрізається). Штамп: `[BUILD] 2026-12-14 13:33 | 34a5541 (v0.7.3 code)`.
- Додано `benchmarks/` — звіт, результати й скрипти тестів нової збірки.
