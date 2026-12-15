#!/usr/bin/env bash
# Перезапустити Hy4-flash на 3 GPU NVMe
set -u

echo "=== Перезапуск Hy4 3GPU NVMe ==="
/home/antonio/bin/hy4-3gpu-nvme-stop.sh
echo ""
echo "Очікування 3 секунди..."
sleep 3
/home/antonio/bin/hy4-3gpu-nvme-run.sh
