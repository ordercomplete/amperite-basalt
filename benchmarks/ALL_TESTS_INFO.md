# Загальний інформаційний блок тестів локальних моделей
## Amperite / Basalt збірка 2026-12-14 (commit `34a5541`) — систематизовані вимірювання

> **Принцип:** порожня клітинка = «не виміряно», а не вигадане число. Кожен рядок має джерело.
> **Система оцінки (декрет користувача):** швидкість `tok/s` + **середня потужність GPU у Ватах** +
> ефективність `tok/s/W` (або `Дж/токен`). Скрипт: `gpu-power-monitor.sh`, `nvidia-smi --query-gpu=power.draw` 1 Гц.
> Сума потужності = сума всіх задіяних карт. Порівняння — тільки на однакових умовах (GPU, ctx, прошивка, довжина промпта).

---

## ЧАСТИНА 1. Qwen4-35B-A3B — епоха ДО Basalt (Strata / llama.cpp-консоль)

Джерела: `local-model-and-tool-endpoints/references/{qwen4-console-modes,qwen4-mtp-ab-20261206,qn4-gpu0-bench}.md`,
`bench/startbench/speed_results.jsonl`, `GEN/Systems-info/findings/2026-11-18_bench-q4-vs-iq3s.md`.

### 1.1 llama.cpp-консоль (`~/bin/q4-console4.py`, :50007) — Qwen4 GGUF
Тест: warm-up 150 tok + 2×300 tok, той самий промпт, warm KV.

| Варіант (фізичні GPU) | decode tok/s | VRAM | Примітка |
|---|---:|---:|---|
| dual GPU1+GPU2, KV q8_0, **MTP on** | **101–105** | ~114 ГБ | MTP дає +13–16 % (off = 88–92) |
| 1×GPU2, moe=18 (`-ncmoe`) | 58–61 | 22,1 ГБ | 16 — KV не влазить |
| 1×GPU2, mcache=6000 | 62–65 | 18,6 ГБ | |
| 1×GPU1, mcache=6000 | 72–76 | 18,7 ГБ | PCIe Gen4×8 проти ×4 на GPU2 → +20 % |
| **1×GPU1, mcache=10240** | **90–95** | 22,9 ГБ | **чемпіон однокарткового режиму**; 12000 → OOM |
| 1×GPU0, `-cmoe 10240`, MTP on, ctx 512K, KV q4_0 (07.12) | 95–100 | 24,0/24,6 ГБ | фінальна розкладка |
| llama-server :50006 GPU1-only ctx524288 (07.12) | 96–103 | 22,9 ГБ | prefill 7.1k = 1040 tok/s; 14.5k-задача 79–81 tok/s |
| llama-server :50006 GPU0-only 330 Вт (08.12) | 86–99 (медіана ~97) | 22,9 ГБ | cross-check лога 86–101 |
| llama-server 50k/70k/100k long-ctx (08.12) | 48 / 7x / 72 | — | prefill 630 / 632 / 2294* tok/s (*LCP-reuse, див. застереження) |

Потужність decode (консоль): ~35–50 % утилізації, **180–200 Вт**; підвищення ліміту decode не допомагає — вузьке місце RAM/PCIe.

### 1.2 Strata Qwen4 (етап до/паралельно) + суміжні моделі
| Модель / рушій | decode tok/s | Якість | Джерело |
|---|---:|---:|---|
| Strata Qwen4 — **не запускається** на engine 0.1.69: `kernels compiled for 48 blocks vs our 40`, rc=1 | — | — | qwen4-console-modes.md |
| Qwen3.8-Flash-Next **Q4_K_XL** @Strata, GPU1+GPU2, 900 tok | 57,6 | **9/10** (halluc_trap FAIL) | 2026-11-18_bench-q4-vs-iq3s.md |
| Qwen3.8-Flash-Next **IQ3_S** @Strata, GPU1, 900 tok | **71,9** | **10/10** | там само; ККД 0,24 tok/s/W проти 0,11 у Q4 |
| unsloth-UD-Q4_K_XL StartBench (29.11, ctx262144) | 84,7 (visible 30,x) | 5/8 think · 7/8 no-think | bench/startbench/results.jsonl |
| iq3_s StartBench (05.12, 1×GPU2, 300 Вт, ctx524288) | 87,2 (visible 32,7) | 5/8 | cumulative table E4 |
| QN4-Unbound (Balanced) `:8080` GPU0 — 131K+2 слоти | 99,0 sustained | prefill ~37K = 2475 tok/s, 89,4 % експертів у VRAM | qn4-gpu0-bench.md |
| QN4-Unbound 262144, 1 слот | 97,0 | 2468 tok/s, 90,6 % | там само |
| QN4-Unbound 393216+2 слоти | 85,5 | `draft_n: 0` — MTP вимкнено слотами | там само |
| **QN4-Unbound 393216, 1 слот (переможець)** | **97,0** | 2454 tok/s, 88,2 %, prefill 82K/127K = 2322/2264 | там само |

**Ключове з епохи Strata:** `--parallel 2` вимикає MTP (`draft_n: 0`); 1 слот повертає драфтер. `iq3_s` перевершив Q4_K_XL і швидкістю, і інтелектом, і енергією. NVFP4-QAD на 30-серії = 32–34 видимі tok/s (FP4 немає — декант у INT8) → не перетестовувати.

---

## ЧАСТИНА 2. Qwen4 у Basalt/Amperite — GPU0, :8089 / :8088 (NVFP4 `.basalt`)

Джерело: `benchmarks/results/qwen4_sequential_20261214_141552.json`, `qwen4_comparison_20261214_141400.json` (заміри 14.12.2026).

| Варіант | Короткий | Середній | Довгий | Якість (сер.) | Потужність / ефективність |
|---|---:|---:|---:|---:|---|
| **GPU0 (`:8089`, NVMe)** | 72,0 | 146,2 | 178,3 | 185,5 | **не виміряно** (oretical power mid-generation not recorded) |
| GPU1 (`:8094`, тестовий) | 162,0 | 229,4 | 218,8 | 228,2 | **не виміряно** |

Примітки: у цій серії довші промпти дають ВИЩІ tok/s (prefill амортизується на довшій генерації);
якість = середнє по 3 завданнях (самоаналіз коду / складна генерація / довга відповідь) з того самого JSON.
Для GPU1 див. також історичний замір llama.cpp GPU1 mcache=10240 = 90–95 tok/s (інший двигун — не змішувати).

---

## ЧАСТИНА 3. Hy4-flash NVFP4 — Basalt/Amperite, :8092

Джерела: `benchmarks/results/benchmark_full_20261214_{134854,135706,140109}.json` (2 GPU),
`hy4-3gpu-newbuild.json` (3 GPU, новий замір 15:39–15:40), `quality_test_20261214_140652.json`.

### 3.1 Варіант A — GPU1+GPU2 (2 карти), попередня збірка, конфіг `basalt_config.hy4-g12*.json`
| Файл-замір | short | medium | long | completion_len | temperature |
|---|---:|---:|---:|---:|---:|
| benchmark_full_134854 | 31,3 | 33,3 | 24,7 | 44,4 | 47,9 |
| benchmark_full_135706 | 27,2 | 30,8 | 24,5 | 43,4 | 49,0 |
| benchmark_full_140109 | 29,7 | 33,0 | 22,1 | 46,2 | 53,8 |
| **середнє 3 замірів** | **29,4** | **32,4** | **23,8** | **44,7** | **50,2** |

Якість (5 тестів, `quality_test_140652`): середнє **48,7 tok/s**.Power/W для цього варіанту — **не виміряно**.

### 3.2 Варіант B — GPU0+GPU1+GPU2 (3 карти), нова збірка, `basalt_config.hy4_3gpu_nvme.json`
Конфіг: main=GPU1 (`gpus: 03:00.0,…`), peer GPU0+GPU2, kv fp8, ctx 262144, expert-cache auto,
resident-budget 64 GiB, ram-reserve 8192 MiB, conversation-cache 8192 MiB, `vision: dynamic` (додано 14.12).

| Категорія | tok/s | Середня сума 3 GPU | tok/s/W |
|---|---:|---:|---:|
| short (5 запитів) | 48,4 | 604,1 Вт | 0,080 |
| medium (200 tok) | 54,7 | 604,1 Вт | 0,091 |
| long | 36,1 | 604,1 Вт | 0,060 |
| completion_len (50/150/300) | 66,4 | 604,1 Вт | 0,110 |
| temperature (0.1/0.7/1.0) | 69,7 | 604,1 Вт | 0,115 |
| **середнє 13 запитів** | **57,0** | 604,1 Вт | **0,094** |

По картах: GPU0 189,0 Вт · GPU1 261,3 Вт · GPU2 153,8 Вт. 90 семплів, `power-8092.log`.

### 3.3 Порівняння «2 карти → 3 карти»
⚠ **Не A/B однієї конфігурації:** старі заміри — GPU1+GPU2 (budget 48/50), новий — 3 карти (budget 64).
Різниця пояснюється додаванням третьої карти й іншим бюджетом, а не тільки зміною коду.

| Категорія | 2 GPU (сер. 3 заміри) | 3 GPU (нова) | Різниця |
|---|---:|---:|---:|
| short | 29,4 | 48,4 | +64,6 % |
| medium | 32,4 | 54,7 | +68,8 % |
| long | 23,8 | 36,1 | +51,7 % |
| completion_len | 44,7 | 66,4 | +48,5 % |
| temperature | 50,2 | 69,7 | +38,8 % |

**DFly2 drafter:** у Hy4 `mtp_max = 0` — це норма; драфтер DFly2, у логах `drafts accepted 70–84 %`.
Після додавання `--vision` (15:52) швидкість не впала: 70–76 tok/s у робочих запитах, `vision=gpu1`, `images=on`.

---

## ЧАСТИНА 4. Зведена таблиця всіх варіантів (однаковий standardized probe де можливо)

| Варіант (модель · GPU · рушій) | Decode tok/s | Потужність | Ефективність | Якість | Статус виміру |
|---|---:|---:|---:|---:|---|
| Qwen4 llama.cpp 1×GPU1 mcache10240 | 90–95 | 180–200 Вт | ~0,5 tok/s/W | — | виміряно (06.12) |
| Qwen4 llama.cpp dual GPU1+2 MTP | 101–105 | ~114 ГБ VRAM, W — | — | — | виміряно |
| Qwen4 Basalt GPU0 :8089 | 72 / 146 / 178 ( short/ser/long) | не виміряно | — | 185,5 | виміряно 14.12 |
| Qwen4 Basalt GPU1 :8094 | 162 / 229 / 219 | не виміряно | — | 228,2 | виміряно 14.12 |
| QN4-Unbound Strata GPU0 393K/1slot | 97,0 | не виміряно | — | — | виміряно 11.12 |
| iq3_s Strata GPU2 350 Вт | 89,9–105,4 | 251 Вт | 2,6 Дж/ток (10,6 Дж/видимий) | 5/8 | виміряно 05.12 |
| iq3_s Strata GPU1+2 300/300 | 141,4–155,0 | 498,5 Вт | 3,5 Дж/ток | 6/8 | еталон Windows 03.12 |
| **Hy4 2×GPU (G1+G2), попередня** | 29,4–50,2 залежно від режиму | не виміряно | — | 48,7 | виміряно 14.12 |
| **Hy4 3×GPU (G0+G1+G2), нова збірка** | **57,0 сер. (36–70)** | **604,1 Вт** | **0,094 tok/s/W** | не виміряно окремо | виміряно 14.12 15:39 |

---

## ЧАСТИНА 5. Методика, застереження, відтворення

1. **Вати — обов'язкова метрика** (декрет): `| Швидкість | X tok/s | Потужність GPU | Y W (середня) | Ефективність | Z tok/s/W | Час на токен | W ms/tok |`.
   Скрипт: `~/bin/gpu-power-monitor.sh <PID> <секунди>` або `nvidia-smi --query-gpu=power.draw --format=csv,noheader,nounits` 1 Гц.
2. **Однакові умови:** однакові GPU/ctx/квант/довжина промпта. Старі заміри Hy4 (2 GPU) і новий (3 GPU) — різна топологія, порівнювати як тренд.
3. **LCP-пастка:** llama.cpp перевикористовує префікс (`selected slot by LCP similarity`), тому 100k-замір показав 2294,9 tok/s prefill проти реальних ~630 — не приймати таке число без cross-check лога (N << prompt_tokens = cache hit).
4. **Архітектурні факти:** GPU0 не має P2P з G1/G2 (NVLink тільки G1↔G2) — 3-картовий *layer-split* у iq3_s давав −45 % decode; у Hy4 **peer-режим** з GPU0 показав приріст (різний механізм, не плутати).
5. **Відтворення (новий 3-GPU замір):**
   ```bash
   python3 benchmarks/scripts/hy4-3gpu-full-benchmark.py 8092 hy4-3gpu-newbuild
   for i in $(seq 1 90); do nvidia-smi --query-gpu=power.draw --format=csv,noheader,nounits | tr '\n' ' '; echo; sleep 1; done > power.log
   ```
6. **Файли-джерела в цій збірці:** `benchmarks/results/*.json`, `benchmarks/scripts/*`, `BENCHMARK_REPORT.md`.
   Зовнішні еталони (не входять у GitHub-збірку, але цитуються): `~/bench/startbench/speed_results.jsonl`,
   `~/amperite-build/src/docs/precision/hy4-flash.md`, навички `code-model-benchmark`, `local-model-and-tool-endpoints`.

---
*Зібрано 2026-12-14 16:18 EET. Усі числа — з реальних файлів/логів; невиміряні клітинки позначено явно.*
*Окремий порівняльний аналіз «до/після модернізації» з перевагами нової збірки — `benchmarks/MODERNIZATION_GAINS.md`.*
*Порівняння ідентичних конфігурацій (стара 2GPU↔нова 2GPU, стара 3GPU↔нова 3GPU, ККД у ватах) — `benchmarks/BUILD_COMPARISON.md`.*
