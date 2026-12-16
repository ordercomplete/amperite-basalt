# Скрипт повного бенчмарку Amperite з фіксацією піків

Запускає модель на всіх GPU, вимірює decode/prefill на різних довжинах запитів,
фіксує peak значення, зберігає детально.

## Використання

```bash
# Hy4-flash на 3 GPU (порт 8092)
python3 benchmarks/full_benchmark.py --port 8092 --model hy4-flash --gpus 3

# Qwen4 на 1 GPU (порт 8089)
python3 benchmarks/full_benchmark.py --port 8089 --model qwen4 --gpus 1

# З фіксацією потужності
python3 benchmarks/full_benchmark.py --port 8092 --model hy4-flash --gpus 3 --power-log
```

## Що вимірює

1. **Short prompts** (25-50 токенів) — decode + prefill
2. **Medium prompts** (200-500 токенів) — decode + prefill  
3. **Long prompts** (1000-2000 токенів) — decode + prefill
4. **Long generations** (500-2000 токенів виводу) — decode peak
5. **Mixed workloads** — імітація реальних задач (створення файлів, аналіз коду)
6. **Peak tracking** — максимальні значення decode/prefill за весь тест

## Формат виводу

```json
{
  "timestamp": "2026-12-16T00:53:00",
  "model": "hy4-flash",
  "gpus": 3,
  "port": 8092,
  "results": {
    "short": {...},
    "medium": {...},
    "long": {...},
    "peak_decode": 130.0,
    "peak_prefill": 1250.0,
    "avg_decode": 57.0,
    "avg_prefill": 109.0
  }
}
```