#!/usr/bin/env bash
# Вимірювання потужності GPU під час генерації
# Використання: ./gpu-power-monitor.sh <PID> <trwałość_sekund>

PID=$1
DURATION=${2:-10}

if [ -z "$PID" ]; then
    echo "Використання: $0 <PID> <секунди>"
    exit 1
fi

echo "Моніторинг потужності GPU (PID $PID, $DURATION с)..."
echo "Час | GPU0 (W) | GPU1 (W) | GPU2 (W) | Сумарно (W)"

for i in $(seq 1 $DURATION); do
    POWER=$(nvidia-smi --query-gpu=power.draw --format=csv,noheader,nounits 2>/dev/null)
    if [ -z "$POWER" ]; then
        echo "$i | помилка reading"
        continue
    fi
    
    IFS=',' read -ra POWERS <<< "$POWER"
    TOTAL=0
    LINE="$i |"
    for p in "${POWERS[@]}"; do
        LINE="$LINE ${p}W |"
        TOTAL=$(echo "$TOTAL + $p" | bc)
    done
    LINE="$LINE ${TOTAL}W"
    echo "$LINE"
    sleep 1
done
