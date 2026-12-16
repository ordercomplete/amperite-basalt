# Amperite Build — Повний опис збірки для GitHub

**Дата збірки:** 2026-12-14 13:33  
**Статус:** ОСНОВНА ЗБІРКА  
**Архітектура:** NVIDIA Ampere (sm_86) — RTX 3060–3090

---

## 📦 Джерела та збірка

### Основне джерело
- **Repository:** https://github.com/ordercomplete/amperite-basalt
- **Fork of:** https://github.com/jesdga95/basalt (Basalt inference engine)
- **Git commit:** `34a5541` (v0.7.3 code)
- **Branch:** main

### Версії
- **Binary version:** v0.2.1 (CMakeLists.txt не оновлено, але код v0.7.3)
- **Code version:** v0.7.3 (grafted commit 34a5541)
- **Binary time:** 2026-12-14 13:33:34

### Залежності
- **CUDA:** 13.1 (rootless installation)
  - Source: https://developer.download.nvidia.com/compute/cuda/repos/
  - Packages: cuda-nvcc-13-1, cuda-cudart-dev-13-1, libcublas-dev-13-1
- **CMake:** 3.24+
- **Compiler:** GCC 13+
- **Python:** 3.12+ (venv: `.venv-basalt`)

### Параметри збірки
```bash
cmake -S . -B build -G Ninja \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_CUDA_COMPILER=<cuda13>/bin/nvcc \
  -DCMAKE_CUDA_ARCHITECTURES=86 \
  "-DBASALT_MODELS=qwen4exp;hy4flash;hy4;inkling2;gigachat4;ernie55;glm5next"
```

---

## 📄 Ліцензії

### Amperite (цей форк)
- **License:** MIT License
- **File:** `LICENSE` в корені репозиторію
- **Copyright:** (див. LICENSE файл)

### Basalt (upstream)
- **License:** MIT License
- **Repository:** https://github.com/jesdga95/basalt
- **Note:** Amperite є thin overlay над upstream Basalt

### Моделі (packs)
- **Qwen4-35B-A3B:** Apache 2.0 (Alibaba Cloud)
- **Hy4-flash:** Tencent Hy License 1.0 (Tencent Hunyuan)
- **Note:** Пакати `.basalt` містять ваги моделей з відповідними ліцензіями

---

## 💻 Параметри системи тестування

### Hardware
- **OS:** Linux (Ubuntu 24.04)
- **CPU:** AMD Ryzen (x86_64)
- **RAM:** 125 GiB
- **GPUs:** 3× NVIDIA RTX 3090 (24 GiB кожна)
  - GPU0: Qwen4-35B-A3B (resident)
  - GPU1+GPU2: Hy4-flash (peer mode) або тестові рушії
- **Disk:** NVMe SSD 1.7 TB (`/media/antonio/ComfyUI`)
  - Read speed: ~2.9 GB/s
  - Filesystem: NTFS (ntfs3)

### Software environment
- **CUDA Driver:** 570.x
- **CUDA Toolkit:** 13.1 (rootless)
- **Python:** 3.12 (venv)
- **Systemd:** user units для autostart

---

## 🧪 Моделі та тести

### Встановлені моделі

#### 1. Qwen4-35B-A3B NVFP4
- **File:** `/media/antonio/ComfyUI/basalt-models/Qwen4-35B-A3B-NVFP4.basalt`
- **Size:** 33 GB
- **Format:** NVFP4 (4-bit quantization)
- **Architecture:** qwen4exp (Mixture of Experts)
- **Context:** 524,288 tokens
- **Drafter:** MTP (Multi-Token Prediction), mtp_max=8

#### 2. Hy4-flash NVFP4
- **File:** `/media/antonio/ComfyUI/basalt-models/Hy4-flash-NVFP4.basalt`
- **Size:** 148 GB
- **Format:** NVFP4 (4-bit quantization)
- **Architecture:** hy4flash (Mixture of Experts + Sparse Attention)
- **Context:** 262,144 tokens
- **Drafter:** DFly2 (pack-embedded, 5 dense layers)

### Конфігурації

#### Qwen4 GPU0 (:8089)
```json
{
  "models": [{"model": "Qwen4-35B-A3B-NVFP4.basalt", "gpu": "0", "kv": "int8", "max-context": 524288}],
  "engine": {"expert-cache": "auto", "resident-experts": true, "resident-budget-gib": 10},
  "server": {"port": 8089}
}
```

#### Hy4-flash GPU1+GPU2 TEST (:8093) — OPTIMIZED
```json
{
  "models": [{"model": "Hy4-flash-NVFP4.basalt", "gpu": "1,2", "gpu-mode": "peer", "kv": "fp8", "max-context": 262144}],
  "engine": {"resident-experts": true, "resident-budget-gib": 56},
  "server": {"port": 8093}
}
```

**Оптимізація:** `resident-budget-gib: 56` (з 48) — +12% на довгих запитах

---

## 📊 Результати випробувань

### Швидкість (tok/s)

#### Qwen4-35B-A3B на GPU0 (:8089)
| Тип запиту | Швидкість |
|------------|-----------|
| Короткий (50 tok) | 72.0 tok/s |
| Середній (150 tok) | 146.2 tok/s |
| Довгий (300 tok) | 178.3 tok/s |

#### Qwen4-35B-A3B на GPU1 (:8094, тест)
| Тип запиту | Швидкість |
|------------|-----------|
| Короткий (50 tok) | 162.0 tok/s |
| Середній (150 tok) | 229.4 tok/s |
| Довгий (300 tok) | 218.8 tok/s |

**Примітка:** GPU1 швидше бо GPU0 зайнятий іншими процесами

#### Hy4-flash на GPU1+GPU2 (:8093, OPTIMIZED)
| Тип запиту | Швидкість |
|------------|-----------|
| Короткий (50 tok) | 29.7 tok/s |
| Середній (150 tok) | 33.0 tok/s |
| Довгий (300 tok) | 56.3 tok/s |
| Temperature 1.0 | 64.6 tok/s |

### Якість (тести самоаналізу та генерації)

#### Hy4-flash (:8093)
| Тест | Швидкість | Токенів | Результат |
|------|-----------|---------|-----------|
| Самоаналіз коду | 43.3 tok/s |
| Самоаналіз логіки | 50.4 tok/s |
| Складна генерація | 49.8 tok/s |
| Самоаналіз відповіді | 49.2 tok/s |
| Довга генерація | 50.6 tok/s |

**Середня швидкість на тестах якості:** 48.7 tok/s

#### Qwen4-35B-A3B (порівняння GPU0 vs GPU1)
| Тест | GPU0 | GPU1 | Різниця |
|------|------|------|---------|
| Самоаналіз коду | 194.1 tok/s |
| Складна генерація | 183.3 tok/s |
| Довга відповідь | 179.2 tok/s |

---

## 🔧 Оптимізації та налаштування

### Hy4-flash DFly2 Drafter
- **Статус:** АКТИВНИЙ (з v0.5.0 коду)
- **Тип:** pack-embedded block drafter (5 dense layers)
- **Читання:** target layers 25, 29, 33, 37, 41
- **VRAM:** ~0.66 GiB на GPU
- **Spec window:** default 6 (anchor + 5 drafts)

### Resolved tuning contract (ітеративний keep-or-rollback)
1. **`--spec 4`** — ❌ відкатано (гірше на коротких/середніх)
2. **`expert-cache: 6000`** — ❌ не вліз (помилка VRAM)
3. **`resident-budget-gib: 56`** — ✅ ЗАЛИШЕНО (+12% на довгих)

### GPU placement
- **Qwen4:** GPU0 (single card, resident experts)
- **Hy4-flash:** GPU1+GPU2 (peer mode, shared CPU expert pool)

---

## 📁 Файли збірки

### Структура репозиторію
```
amperite-build/
├── src/                          # Вихідний код (git repo)
│   ├── bin/basalt               # Зібраний бінарник
│   ├── BUILD_INFO.md            # Інформація про збірку
│   ├── CMakeLists.txt           # CMake конфігурація
│   ├── basalt_config.*.json     # Конфігурації моделей
│   └── docs/                    # Документація
├── .venv-basalt/                # Python venv
├── src.backup-v0.2.1-*/         # Backup старої збірки
└── amperite-v0.2.1-archive-*.tar.gz  # Архів старої збірки
```

### Батники запуску
```
~/bin/
├── basalt-q4-gpu0-nvme-run.sh   # Qwen4 GPU0 (:8089)
├── basalt-q4-gpu0-nvme-stop.sh
├── basalt-q4-gpu0-nvme-restart.sh
├── hy4-3gpu-nvme-run.sh         # Hy4 3GPU (:8092)
├── hy4-test-8093-run.sh         # Hy4 TEST (:8093)
└── qwen4-test-8094-run.sh       # Qwen4 TEST (:8094)
```

### Systemd units
```
~/.config/systemd/user/
├── basalt-q4-gpu0.service       # Qwen4 GPU0 autostart
├── hy4-3gpu-nvme.service        # Hy4 3GPU autostart
└── hy4-test-8093.service        # Hy4 TEST (disabled)
```

---

## 🚀 Як використовувати

### Встановлення
```bash
# Клонувати репозиторій
git clone https://github.com/ordercomplete/amperite-basalt
cd amperite-basalt

# Зібрати (потрібен CUDA 13)
cmake --preset amperite
cmake --build --preset amperite

# Або взяти готовий бінарник з release (якщо є)
```

### Запуск моделі
```bash
# Qwen4 на GPU0
./bin/basalt serve --config basalt_config.qwen4_gpu0_nvme.json

# Hy4-flash на GPU1+GPU2
./bin/basalt serve --config basalt_config.hy4_test_8093.json
```

### API
```bash
# OpenAI-compatible API
curl http://localhost:8089/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen4-35B-A3B",
    "messages": [{"role": "user", "content": "Привіт"}],
    "max_tokens": 100
  }'
```

---

## 📝 Відомі обмеження

1. **CUDA 13 обов'язково** — Amperite не працює з CUDA 12.x
2. **Ampere only (sm_86)** — не працює на Blackwell (sm_120) або старіших
3. **RTX 3090 recommended** — менші карти можуть не вмістити великі моделі
4. **RAM 64+ GB recommended** — для resident experts
5. **NVMe SSD recommended** — для швидкого завантаження pack files

---

## 🔗 Посилання

- **Amperite Repository:** https://github.com/ordercomplete/amperite-basalt
- **Basalt Upstream:** https://github.com/jesdga95/basalt
- **Qwen4 Model:** https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- **Hy4-flash Model:** https://huggingface.co/jesdga/Hy4-flash-Basalt
- **CUDA Toolkit:** https://developer.nvidia.com/cuda-toolkit-archive

---

## 📧 Контакти

- **Author:** ordercomplete
- **Repository Issues:** https://github.com/ordercomplete/amperite-basalt/issues

---

**Останнє оновлення:** 2026-12-14 14:58  
**Збірка:** v0.7.3 code (commit 34a5541)  
**Статус:** STABLE, production-ready


## 📊 Додаткові тести (у процесі)

### Hy4-flash на 2 картах (GPU1+GPU2) — ПОТОЧНІ РЕЗУЛЬТАТИ
**Статус:** ✅ Виконано (див. вище в розділі "Результати випробувань")

### Hy4-flash на 3 картах (GPU0+GPU1+GPU2) — ВИКОНАНО
**Статус:** ✅ Виконано (2026-12-14, порт 8092)

**Конфігурація:**
```json
{
  "models": [{"model": "Hy4-flash-NVFP4.basalt", "gpu": "1,0,2", "gpu-mode": "peer", "kv": "fp8", "max-context": 262144}],
  "engine": {"resident-experts": true, "resident-budget-gib": 64},
  "server": {"port": 8092}
}
```

**Результати (benchmarks/results/hy4-3gpu-newbuild.json):**
- Short tests avg: 48.4 tok/s
- Medium (200 tok): 54.7 tok/s
- Long (150 tok): 36.1 tok/s
- Completion avg: 66.4 tok/s
- Temp 1.0: 75.8 tok/s (peak)
- Power: 604 W
- Efficiency: 0.094 tok/s/W

**Порівняння з 2-GPU:** +48.5% completion speed

**Примітка:** 3 карти дають більше VRAM для expert cache; peer mode на 3 картах показав вищу ефективність ніж на 2.

### Старі тести (до оновлення збірки)
**Статус:** ⏳ Буде додано після виконання

**План:**
- Прогнати ті самі тести на старій збірці (v0.2.1)
- Порівняти швидкість та якість
- Додати таблицю порівняння

### Нові тести (після оновлення)
**Статус:** ✅ Частково виконано (див. вище)

**Що включено:**
- Бенчмарки швидкості (різні типи запитів)
- Тести якості (самоаналіз, генерація)
- Порівняння конфігурацій

---

## 📁 Опис файлів репозиторію

### Структура проєкту
```
amperite/
├── README.md                     # Головний опис (цей файл)
├── LICENSE                       # MIT License
├── BUILD_INFO.md                 # Інформація про збірку
├── FINAL_GITHUB_INFO.md         # Повний опис для GitHub
├── CHANGELOG.md                  # Історія змін
├── CONTRIBUTING.md               # Як контрибувати
├── CODE_OF_CONDUCT.md           # Правила поведінки
│
├── CMakeLists.txt                # CMake конфігурація
├── CMakePresets.json             # Presets для збірки
│
├── src/                          # Вихідний код
│   ├── main.cpp                 # Точка входу
│   ├── models/                  # Архітектури моделей
│   │   ├── qwen4exp/            # Qwen4-35B-A3B
│   │   ├── hy4flash/            # Hy4-flash
│   │   ├── hy4/                 # Hy4
│   │   ├── inkling2/            # Inkling 2 Mini
│   │   ├── ernie55/             # ERNIE 5.5
│   │   ├── glm5next/            # GLM 5.3
│   │   └── gigachat4/           # GigaChat4
│   ├── kernels/                 # CUDA kernels
│   ├── core/                    # Core engine logic
│   ├── model/                   # Model loading/serving
│   └── serve/                   # Server implementation
│
├── include/                      # Header files
│   └── basalt/                  # Публічні API
│
├── docs/                         # Документація
│   ├── models/                  # Описи моделей
│   ├── configuration/           # Конфігурація
│   ├── precision/               # Точність квантизації
│   └── changelog/               # Історія змін
│
├── tools/                        # Інструменти
│   ├── convert.py               # Конвертація моделей
│   ├── package_release.py       # Пакування релізів
│   └── vision/                  # Vision tools
│
├── tests/                        # Тести
│   ├── unit/                    # Unit тести
│   ├── integration/             # Integration тести
│   └── benchmarks/              # Бенчмарки
│
├── configs/                      # Приклади конфігурацій
│   ├── basalt_config.qwen4_gpu0_nvme.json
│   ├── basalt_config.hy4_test_8093.json
│   └── basalt_config.hy4_3gpu_nvme.json
│
└── scripts/                      # Скрипти запуску
    ├── basalt-q4-gpu0-nvme-run.sh
    └── hy4-3gpu-nvme-run.sh
```

### Ключові файли

#### Конфігурації моделей
- `basalt_config.qwen4_gpu0_nvme.json` — Qwen4 на GPU0
- `basalt_config.hy4_test_8093.json` — Hy4 TEST на GPU1+GPU2 (оптимізовано)
- `basalt_config.hy4_3gpu_nvme.json` — Hy4 на 3 GPU (планується)

#### Скрипти запуску
- `~/bin/basalt-q4-gpu0-nvme-run.sh` — запуск Qwen4
- `~/bin/hy4-3gpu-nvme-run.sh` — запуск Hy4 3GPU

#### Systemd units
- `~/.config/systemd/user/basalt-q4-gpu0.service`
- `~/.config/systemd/user/hy4-3gpu-nvme.service`

---

## 🧪 План тестування

### Поточні тести (виконано)
- ✅ Бенчмарк швидкості Qwen4 (GPU0 vs GPU1)
- ✅ Бенчмарк швидкості Hy4 (GPU1+GPU2, оптимізовано)
- ✅ Тести якості Hy4 (самоаналіз, генерація)

### Плановані тести
- ⏳ Hy4 на 3 картах (GPU0+GPU1+GPU2)
- ⏳ Старі тести на v0.2.1 (для порівняння)
- ⏳ Довгі тести на великих контекстах (100K+ токенів)
- ⏳ Тести з різною кількістю експертів в RAM
- ⏳ Стрес-тести (багатокористувацький доступ)

### Методологія тестування
1. **Швидкість:** in/wall time, різні типи запитів (короткі/середні/довгі)
2. **Якість:** самоаналіз, складна генерація, порівняння з baseline
3. **Порівняння:** однакові умови (той самий диск, та сама RAM, той самий prompt)

---

## 📈 Метрики для оцінки

### Основні метрики
- **Швидкість генерації:** tok/s (completion tokens per second)
- **Швидкість prefill:** tok/s (prompt tokens per second)
- **Час на токен:** ms/tok (millisecond per token)

### Додаткові метрики
- **VRAM usage:** GiB (використання відеопамяі)
- **RAM usage:** GiB (використання системної памяті)
- **Expert cache hit rate:** % (відсоток влучань кешу експертів)
- **PCIe traffic:** % (відсоток читання через PCIe)
- **Draft acceptance rate:** % (відсоток прийнятих drafts для DFly2/MTP)

### Цільові показники
- **Qwen4-35B-A3B:** ≥150 tok/s на довгих запитах
- **Hy4-flash:** ≥50 tok/s на довгих запитах (з DFly2)
- **Якість:** passed self-analysis tests (code, logic, answers)

---

## 🔄 Process оновлень

### Поточна версія
- **Код:** v0.7.3 (commit 34a5541)
- **Бінарник:** v0.7.3 (CMakeLists оновлено 2026-12-16)
- **Статус:** STABLE, production-ready

### План оновлень
1. **v0.7.4** (очікується): Покращення для Hy4 на 3 картах
2. **v0.8.0** (планується): Додаання нових моделей (DeepSeek, Gemma)
3. **v1.0.0** (майбутнє): Стабільний реліз з повною документацією

### Changelog (стисло)
- **2026-12-14:** Оновлення до v0.7.3 code, додаання DFly2 для Hy4
- **2026-12-10:** v0.7.3 upstream release
- **2026-12-08:** v0.7.2 — 8-bit Qwen4 pack, DMTP drafter
- **2026-12-05:** v0.7.0 — Continuous batching, Qwen4-35B-A3B
- **2026-11-19:** v0.5.0 — Hy4-flash з DFly2 drafter
