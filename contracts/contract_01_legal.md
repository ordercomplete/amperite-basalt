# Контракт: Етап 1 — Юридична чистота та ліцензії

**Статус:** [ ] Не розпочато | [ ] В роботі | [x] Виконано

**Пріоритет:** Критично

---

## Завдання 1.1: Створити `THIRD_PARTY_LICENSES` ✅ ВИКОНАНО

**Критерії виконання:**
- [x] Файл існує в корені репозиторію (328 рядків)
- [x] Містить ліцензії для: Basalt, ggml/llama.cpp, Infernix, NInfer, exllamav3
- [x] Додано довідкові посилання на: QTIP, MS, LoopCD (research papers)
- [x] Кожен компонент має: назву, посилання на оригінал, повний текст ліцензії
- [x] README більше не посилається на відсутні файли (commit 7fb6181)

**Файли:**
- `THIRD_PARTY_LICENSES` (створено, 15084 bytes)

---

## Завдання 1.2: Розмежування авторства ✅ ВИКОНАНО

**Критерії виконання:**
- [x] У файлах оптимізацій (src/amperite/sm86/) вже є коментарі авторства (перевірено: fp8_gemm.cу посилається на NInfer Apache-2.0)
- [x] Збережено оригінальні copyright notices Basalt (LICENSE + THIRD_PARTY_LICENSES містять MIT © 2026 Jesús Gulfo)
- [x] Чітко вказано, що є AMP-оптимізацією, а що — upstream:
  - README: «Thin Overlay Architecture — Ampere twins in amperite/ for clean upstream merges»
  - README: «forked from Basalt»
  - amperite/README.md: повний опис overlay-архітектури
  - amperite/overrides.toml: облік змін з посиланням на upstream commit

**Файли:**
- `src/amperite/sm86/**/*.cu` (перевірено — містять коментарі з джерелами)
- `README.md` (секції About, Overlay & Upstream Sync — вже містять розмежування)
- `amperite/README.md` (існує, описує архітектуру)

---

## Завдання 1.3: Ліцензії моделей та пакетів ✅ ВИКОНАНО

**Критерії виконання:**
- [x] Створено `MODELS_LICENSES.md` (2350 bytes)
- [x] Задокументовано: Tencent HY License 1.0 (Hy4)
- [x] Задокументовано: Qwen Community License 1.0 (Qwen)
- [x] Вказано, що MIT стосується лише коду
- [x] Додано таблицю з усіма моделями та їх ліцензіями

**Файли:**
- `MODELS_LICENSES.md` (створено)

---

## Додатково: Етап 3 — Чистота репозиторію (частково) ✅

**Виконано в цьому же комміті:**
- [x] Видалено з git: `amperite-v0.2.1-archive-20261214.tar.gz`
- [x] Видалено з git: `basalt.pid`, `basalt-split.pid`, `hy4-3gpu-nvme.pid`, `qwen4-gpu0-nvme.pid`, `qwen4-gpu1-nvme.pid`
- [x] Оновлено `.gitignore`: додано `*.pid`, `*.tar.gz`, `*.tar.gz.broken-*`

---

**Дата виконання:** 2026-12-16

**Commit:** 7fb6181

**Примітки:**
- Завдання 1.1 виконано повністю (THIRD_PARTY_LICENSES, 328 рядків)
- Завдання 1.2 виконано: авторство вже розмежоване в коді та документації
- Завдання 1.3 виконано повністю (MODELS_LICENSES.md)
- Бонус: виконано Етап 3 (чищення репо, commits 7fb6181 + b21b8da)