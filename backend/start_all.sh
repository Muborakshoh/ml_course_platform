#!/bin/bash

# MLOps Academy - Быстрый Старт
# Этот скрипт запускает все компоненты приложения

echo "🚀 MLOps Academy - Быстрый Старт"
echo "=================================="
echo ""

# Функции для обработки сигналов
trap cleanup EXIT INT TERM

cleanup() {
    echo ""
    echo "⏹️  Остановка всех сервисов..."
    kill $FLASK_PID $DASHBOARD_PID 2>/dev/null
    exit 0
}

# Активировать виртуальное окружение
echo "📦 Активация виртуального окружения..."
if [ ! -d "backend/venv" ]; then
    echo "❌ Виртуальное окружение не найдено. Выполните setup.sh сначала."
    exit 1
fi

source backend/venv/bin/activate

# Запустить Flask API в фоне
echo "🔧 Запуск Flask API (порт 5000)..."
cd backend
python app.py > flask.log 2>&1 &
FLASK_PID=$!
echo "✓ Flask API запущен (PID: $FLASK_PID)"

# Подождать инициализации БД
sleep 2

# Запустить Dashboard в фоне
echo "📊 Запуск Analytics Dashboard (порт 8050)..."
python dashboard.py > dashboard.log 2>&1 &
DASHBOARD_PID=$!
echo "✓ Dashboard запущен (PID: $DASHBOARD_PID)"

cd ..

echo ""
echo "=================================="
echo "✅ Все сервисы запущены!"
echo "=================================="
echo ""
echo "📍 Доступные адреса:"
echo "  • Frontend (фронтенд):      http://localhost (port 80 или 8000)"
echo "  • API (основной сервер):    http://localhost:5000"
echo "  • Dashboard (аналитика):    http://localhost:8050"
echo ""
echo "📝 Логи:"
echo "  • Flask:     backend/flask.log"
echo "  • Dashboard: backend/dashboard.log"
echo ""
echo "⌨️  Нажмите Ctrl+C для остановки всех сервисов"
echo ""

# Показать логи в реальном времени
echo "📋 Live logs (Flask API):"
tail -f backend/flask.log &
TAIL_PID=$!

wait $FLASK_PID
