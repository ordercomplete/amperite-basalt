#!/usr/bin/env bash
# Зупинити Basalt Qwen4 на GPU0 NVMe
set -u

PIDF=/home/antonio/amperite-build/qwen4-gpu0-nvme.pid

if [ -f "$PIDF" ] && kill -0 "$(cat $PIDF)" 2>/dev/null; then
  PID=$(cat $PIDF)
  echo "Зупиняю Qwen4 GPU0 NVMe (pid $PID)..."
  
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
  echo "✓ Qwen4 GPU0 NVMe зупинено."
else
  echo "Qwen4 GPU0 NVMe не працює."
fi

# Перевіряю порт
sleep 2
if ss -ltn 2>/dev/null | grep -q ':8089 '; then
  echo "⚠ Порт :8089 ще зайнятий."
else
  echo "✓ Порт :8089 звільнився."
fi

echo ""
echo "Стан GPU:"
nvidia-smi --query-gpu=index,memory.used,temperature.gpu --format=csv,noheader
