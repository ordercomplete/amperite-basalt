# Контракт: Етап 5 — Інженерна якість (аудит існуючої інфраструктури)

**Статус:** [ ] Не розпочато | [x] В роботі | [ ] Виконано

**Пріоритет:** Майбутнє (після релізу) — але інфраструктура вже існує

---

## Завдання 5.1: CI/CD інфраструктура

**Критерії виконання:**
- [x] GitHub Actions CI існує: `src/.github/workflows/ci.yml` (280 рядків)
- [x] CI покриває: lint, build-test (ubuntu + windows), build-single-model (coжна модель окремо)
- [x] CI запускає CTest: CPU-тести (`-L cpu -LE avx512`)
- [x] Є required check `ci-ok` — сума всіх jobs
- [x] Інші workflows: release.yml, upstream-sync.yml, ui-screenshot.yml, pr-labels.yml

**Файли:**
- `src/.github/workflows/ci.yml` (існує, від upstream Basalt)
- `src/.github/workflows/` (8 workflows, 857 рядків загалом)

**Примітка:** CI успадковано від upstream Basalt — він повноцінний.

---

## Завдання 5.2: Юніт-тести

**Критерії виконання:**
- [x] Зареєстровано 372 тести (basalt_cpu_test + basalt_gpu_test) у CMakeLists.txt
- [x] 8 Amperite-власних тестів у `amperite/tests.cmake`:
  - `f8b128_expert_parity` — FP8 grouped experts parity
  - `prefill_bf16_x16_test` — prefill BF16 parity
  - `ple_f8_parity` — PLE table parity
  - `sm86_kernels_parity` — sm86 kernels parity
  - `verify_moe_mask_parity` — MoE mask parity
  - `offload_overlays_test` — offload overlays
  - `tokenizer_seg_lru_test` — tokenizer LRU
  - `suffix_shadow_burst_test` — suffix spec
- [x] Expert cache тести існують: 11 файлів у `tests/core/` (expert_cache_*, expert_dispatch, expert_tier тощо)
- [x] CUDA parity тести: `tests/kernels/` — 65 файлів (bf16, fp8, exl3, iq parity)

**Висновок:** Покриття тестами вже сильне — 372 тести + 8 Amperite-specific parity тестів.

---

## Завдання 5.3: Перевірка точності (accuracy)

**Критерії виконання:**
- [x] Пarity-тести порівнюють GPU-реальність з CPU/double references:
  - `f8b128_expert_parity` — "against double references and the MXFP8 kernels"
  - `prefill_bf16_x16_test` — "exact split, real shapes vs a double reference"
  - `ple_f8_parity` — "against a CPU decode of its codes"
- [x] Документація точності існує: `docs/precision/ampere.md` (parity status), `docs/precision/quality.md` (methodology)

**Файли:**
- `docs/precision/ampere.md` (існує)
- `docs/precision/quality.md` (існує)

---

## Загальний висновок

Етап 5 «Майбутнє» більшою мірою вже виконаний upstream Basalt та Amperite overlay:

| Компонент | Стан |
|:----------|:-----|
| CI/CD | ✅ Повноцінний (8 workflows, ci-ok required check) |
| Юніт-тести | ✅ 372 тести + 8 Amperite parity |
| Expert cache тести | ✅ 11 файлів |
| CUDA parity | ✅ 65 файлів |
| Точність | ✅ Parity-тести + документація |

**Що залишається (опційно, після релізу):**
- Додати GPU-тести в CI (зараз CI без GPU — лише CPU-тести)
- Розширити parity-тести на всі sm86 kernels

---

**Дата виконання:** 2026-12-16 (аудит)

**Примітки:**
- Інфраструктура якості вже існує — це великий плюс проєкту
- GPT-аудит не мав доступу до вмісту директорій, тому не бачив цих тестів