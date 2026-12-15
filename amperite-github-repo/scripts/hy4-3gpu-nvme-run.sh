#!/usr/bin/env bash
# Запустити Hy4-flash на 3 GPU (1,0,2: main=GPU1, peer=GPU0,2) з NVMe диска
set -u

PACK=/media/antonio/ComfyUI/basalt-models/Hy4-flash-NVFP4.basalt
NEED_BYTES=158746168309
SRC=/home/antonio/amperite-build/src
PY=/home/antonio/amperite-build/.venv-basalt/bin/python
LOG=/home/antonio/amperite-build/hy4-3gpu-nvme-run.log
PIDF=/home/antonio/amperite-build/hy4-3gpu-nvme.pid
CUDA=/home/antonio/.hermes/tools/llamacpp-cuda-12144-linux-x64

die(){ echo "✗ $*"; exit 1; }

# уже запущено?
if [ -f "$PIDF" ] && kill -0 "$(cat $PIDF)" 2>/dev/null; then
  die "Hy4 3GPU NVMe вже працює (pid $(cat $PIDF)) — спочатку зупини."
fi

# пак цілий?
[ -f "$PACK" ] || die "немає паку: $PACK"
sz=$(stat -c %s "$PACK")
[ "$sz" = "$NEED_BYTES" ] || die "пак неповний: $sz байт (має бути $NEED_BYTES)"

# карти мають бути вільні
used=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | awk '{s+=$1} END{print s}')
[ "$used" -lt 3000 ] || { echo "⚠ на картах ще зайнято ${used} MiB VRAM. Тримачі:"; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; die "вивантаж карти повністю"; }

# достатньо вільної RAM?
avail=$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo)
[ "$avail" -ge 65 ] || die "мало RAM: ${avail} GiB вільно (потрібно ≥65)."

# порт вільний?
ss -ltn 2>/dev/null | grep -q ':8092 ' && die ":8092 уже зайнятий"

export LD_LIBRARY_PATH="$CUDA/lib64:${LD_LIBRARY_PATH:-}"
cd "$SRC" || exit 1

echo "Перевірка версії збірки..."
$SRC/check-build-version.sh 2>/dev/null || echo "[BUILD] unknown"
echo "Стартую Hy4-flash: GPU 1,0,2 (main=GPU1, peer) + RAM-тір з NVMe диска"
echo "Завантаження ~2-4 хв (NVMe 2.9 GB/s). Стеж: tail -f $LOG"
nohup ./bin/basalt serve --config basalt_config.hy4_3gpu_nvme.json --python "$PY" >> "$LOG" 2>&1 &
echo $! > "$PIDF"
sleep 6
kill -0 "$(cat $PIDF)" 2>/dev/null || { echo "Упало за 6 с — останні рядки:"; tail -15 "$LOG"; exit 1; }
echo "✓ Запустилось (pid $(cat $PIDF))"
echo "  Панель: http://127.0.0.1:8092/   API: http://127.0.0.1:8092/v1"