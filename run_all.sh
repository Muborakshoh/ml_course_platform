#!/usr/bin/env bash
set -euo pipefail

# run_all.sh - Запуск всех сервисов проекта (корень репозитория)
# - Создаёт виртуальное окружение в ./backend/.venv
# - Устанавливает зависимости (по умолчанию)
# - Запускает backend и dashboard в фоне
# Поддерживает флаги: --no-install, --dry-run

HERE_DIR=$(cd "$(dirname "$0")" && pwd)
BACKEND_DIR="$HERE_DIR/backend"
VENV_DIR="$BACKEND_DIR/.venv"
REQUIREMENTS_FILE="$BACKEND_DIR/requirements.txt"
DRY_RUN=false
NO_INSTALL=false

for arg in "$@"; do
  case $arg in
    --dry-run) DRY_RUN=true; shift ;;
    --no-install) NO_INSTALL=true; shift ;;
    *) shift ;;
  esac
done

echo "📁 Project: $HERE_DIR"

if [ "$DRY_RUN" = true ]; then
  echo "-- DRY RUN: команды не будут выполняться, только показаны --"
fi

# Проверки
if ! command -v python3 >/dev/null 2>&1; then
  echo "❌ python3 не найден. Установите Python 3.8+ и повторите." >&2
  exit 1
fi

# Создать директорию логов
mkdir -p "$BACKEND_DIR/logs"

# Создать/активировать виртуальное окружение
if [ ! -d "$VENV_DIR" ]; then
  echo "🐍 Создаю виртуальное окружение в $VENV_DIR"
  if [ "$DRY_RUN" = true ]; then
    echo "python3 -m venv '$VENV_DIR'"
  else
    python3 -m venv "$VENV_DIR"
  fi
fi

ACTIVATE_CMD="source $VENV_DIR/bin/activate"

if [ "$DRY_RUN" = true ]; then
  echo "$ACTIVATE_CMD"
else
  # shellcheck disable=SC1090
  source "$VENV_DIR/bin/activate"
fi

# Установка зависимостей
if [ "$NO_INSTALL" = false ]; then
  if [ -f "$REQUIREMENTS_FILE" ]; then
    echo "📦 Устанавливаю зависимости из $REQUIREMENTS_FILE"
    if [ "$DRY_RUN" = true ]; then
      echo "pip install -r '$REQUIREMENTS_FILE'"
    else
      pip install -r "$REQUIREMENTS_FILE"
    fi
  else
    echo "⚠️  requirements.txt не найден в $BACKEND_DIR, пропускаю установку"
  fi
else
  echo "⚠️  Пропуск установки пакетов (--no-install)"
fi

# Экспорт переменных окружения (если есть .env, загрузим его)
if [ -f "$BACKEND_DIR/.env" ]; then
  echo "🔐 Загружаю переменные из backend/.env"
  if [ "$DRY_RUN" = true ]; then
    echo "set -o allexport; source $BACKEND_DIR/.env; set +o allexport"
  else
    # shellcheck disable=SC1090
    set -o allexport; source "$BACKEND_DIR/.env"; set +o allexport
  fi
fi

# Команды запуска
BACKEND_CMD="cd '$BACKEND_DIR' && python -u app.py"
DASHBOARD_CMD="cd '$BACKEND_DIR' && python -u dashboard.py"

echo "\n▶ Запуск сервисов (логи -> backend/logs/)"
if [ "$DRY_RUN" = true ]; then
  echo "[DRY] $BACKEND_CMD > logs/backend.log 2>&1 &"
  echo "[DRY] $DASHBOARD_CMD > logs/dashboard.log 2>&1 &"
  exit 0
fi

# Запуск backend
echo "🔧 Запуск Backend (Flask)"
nohup bash -lc "$BACKEND_CMD" > "$BACKEND_DIR/logs/backend.log" 2>&1 &
BACKEND_PID=$!
sleep 1
if ! kill -0 "$BACKEND_PID" >/dev/null 2>&1; then
  echo "❌ Backend не запустился, смотрите $BACKEND_DIR/logs/backend.log" >&2
else
  echo "✓ Backend запущен (PID: $BACKEND_PID)"
fi

# Запуск dashboard (если файл существует)
if [ -f "$BACKEND_DIR/dashboard.py" ]; then
  echo "📊 Запуск Dashboard"
  nohup bash -lc "$DASHBOARD_CMD" > "$BACKEND_DIR/logs/dashboard.log" 2>&1 &
  DASHBOARD_PID=$!
  sleep 1
  if ! kill -0 "$DASHBOARD_PID" >/dev/null 2>&1; then
    echo "⚠️  Dashboard не запустился или не обнаружен, смотрите $BACKEND_DIR/logs/dashboard.log"
  else
    echo "✓ Dashboard запущен (PID: $DASHBOARD_PID)"
  fi
else
  echo "ℹ️  dashboard.py не найден в $BACKEND_DIR, пропускаю запуск Dashboard"
fi

# Показать финальную информацию
echo "\n📍 Доступные URL (по умолчанию):"
echo "  • Backend API: http://localhost:5000"
echo "  • Code Terminal: http://localhost:5000/terminal"
echo "  • Dashboard: http://localhost:8050"

echo "\n🔍 Логи:"
echo "  • Backend: $BACKEND_DIR/logs/backend.log"
echo "  • Dashboard: $BACKEND_DIR/logs/dashboard.log"

echo "\nЧтобы остановить: run 'pkill -f app.py' и 'pkill -f dashboard.py' или используйте stop_all.sh"

exit 0
