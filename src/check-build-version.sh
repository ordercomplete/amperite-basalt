#!/usr/bin/env bash
# Перевірка версії збірки перед запуском
BUILD_INFO="/home/antonio/amperite-build/src/BUILD_INFO.md"
if [ -f "$BUILD_INFO" ]; then
    BUILD_DATE=$(grep "Build date:" "$BUILD_INFO" | sed "s/^Build date: *//")
    GIT_COMMIT=$(grep "Git commit:" "$BUILD_INFO" | cut -d: -f2 | xargs)
    echo "[BUILD] $BUILD_DATE | $GIT_COMMIT"
else
    echo "[BUILD] unknown"
fi