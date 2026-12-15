#!/usr/bin/env bash
# Зупинити Hy4-flash на 3 GPU NVMe
set -u

PIDF=/home/antonio/amperite-build/hy4-3gpu-nvme.pid

echo "=== Зупинка Hy4 3GPU NVMe ==="

if [ -f "$PIDF" ] && kill -0 "$(cat $PIDF)" 2>/dev/null; then
  PID=$(cat $PIDF)
  echo "Знайдено процес (pid $PID). Зупиняю..."
  
  pkill -TERM -P "$PID" 2>/dev/null || true
  kill -TERM "$PID" 2>/dev/null || true
  sleep 5
  
  if kill -0 "$PID" 2>/dev/null; then
    echo "Примусова зупинка..."
    pkill -KILL -P "$PID" 2>/dev/null || true
    kill -KILL "$PID" 2>/dev/null || true
    sleep 2
  fi
  
  rm -f "$PIDF"
  echo "✓ Hy4 3GPU NVMe зупинено."
else
  echo "Hy4 3GPU NVMe не працює."
  
  # підстраховка
  PIDS=$(pgrep -f 'basalt serve --config basalt_config.hy4_3gpu_nvme.json' | tr '\n' ' ')
  if [ -n "$PIDS" ]; then
    echo "Знайдено без pid-файла: $PIDS. Зупиняю..."
    kill -TERM $PIDS 2>/dev/null || true
    sleep 5
    kill -KILL $PIDS 2>/dev/null || true
    echo "✓ Зупинено."
  fi
fi

# Перевіряю порт
sleep 2
if ss -ltn 2>/dev/null | grep -q ':8092 '; then
  echo "⚠ Порт :8092 ще зайнятий."
else
  echo "✓ Порт :8092 звільнився."
fi

echo ""
echo "Стан GPU:"
nvidia-smi --query-gpu=index,memory.used,temperature.gpu --format=csv,noheader
echo ""
echo "RAM:"
free -h | grep Mem
