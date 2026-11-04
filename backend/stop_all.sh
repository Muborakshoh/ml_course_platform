#!/usr/bin/env bash
set -euo pipefail

# stop_all.sh - Остановить backend и dashboard
BACKEND_DIR=$(cd "$(dirname "$0")" && pwd)

echo "Останавливаю процессы app.py и dashboard.py (если они запущены)"

# Попытка корректно убить процессы
pkill -f "python.*app.py" || true
pkill -f "python.*dashboard.py" || true

# Очистить nohup файлы, если есть
sleep 1

echo "Готово. Проверьте логи в $BACKEND_DIR/logs/"
exit 0
