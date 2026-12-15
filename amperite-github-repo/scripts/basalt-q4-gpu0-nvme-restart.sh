#!/usr/bin/env bash
# Перезапустити Basalt Qwen4 на GPU0 NVMe
set -u

echo "=== Перезапуск Qwen4 GPU0 NVMe ==="
/home/antonio/bin/basalt-q4-gpu0-nvme-stop.sh
echo ""
echo "Очікування 3 секунди..."
sleep 3
/home/antonio/bin/basalt-q4-gpu0-nvme-start.sh
