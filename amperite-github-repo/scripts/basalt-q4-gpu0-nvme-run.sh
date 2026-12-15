#!/usr/bin/env bash
# basalt-q4-gpu0-nvme-run.sh — foreground ExecStart для systemd basalt-q4-gpu0.service.
# Запускає Basalt Qwen4-35B-A3B NVFP4 з NVMe диска на GPU0, порт :8089.
echo "Перевірка версії збірки..."
$SRC/check-build-version.sh 2>/dev/null || echo "[BUILD] unknown"
# systemd очікує foreground-процес (не nohup), тому exec замість фонового запуску.
set -u

MODEL=/media/antonio/ComfyUI/basalt-models/Qwen4-35B-A3B-NVFP4.basalt
SRC=/home/antonio/amperite-build/src
PY=/home/antonio/amperite-build/.venv-basalt/bin/python
CUDA=/home/antonio/.hermes/tools/llamacpp-cuda-12144-linux-x64
CONFIG=basalt_config.qwen4_gpu0_nvme.json

die(){ echo "✗ $*" >&2; exit 1; }

# Перевіряю чи модель існує
[ -f "$MODEL" ] || die "Модель не знайдена: $MODEL"

# Перевіряю CUDA
export LD_LIBRARY_PATH="$CUDA:${LD_LIBRARY_PATH:-}"
ldd "$SRC/bin/basalt" 2>/dev/null | grep -q 'not found' && die "CUDA бібліотеки не знайдені"

cd "$SRC" || exit 1

# Якщо порт вже зайнятий — не дублюю
if ss -ltn 2>/dev/null | grep -q ':8089 '; then
  echo "Порт :8089 вже зайнятий — пропускаю"
  exit 0
fi

echo "=== Basalt Qwen4 NVMe → GPU0, :8089 ==="
exec "$SRC/bin/basalt" serve --config "$CONFIG" --python "$PY"