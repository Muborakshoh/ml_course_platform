#!/bin/bash

# MLOps Academy Backend Setup Script
# Автоматическая настройка окружения и запуск бекенда

echo "🚀 MLOps Academy Backend Setup"
echo "=================================="

# Проверить Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 не установлен. Пожалуйста, установите Python 3.8+"
    exit 1
fi

echo "✓ Python $(python3 --version | cut -d' ' -f2) найден"

# Создать venv если его нет
if [ ! -d "venv" ]; then
    echo "📦 Создание виртуального окружения..."
    python3 -m venv venv
    echo "✓ Виртуальное окружение создано"
fi

# Активировать venv
echo "🔌 Активация виртуального окружения..."
source venv/bin/activate

# Обновить pip
echo "📥 Обновление pip..."
pip install --upgrade pip > /dev/null 2>&1

# Установить зависимости
echo "📚 Установка зависимостей..."
pip install -r requirements.txt > /dev/null 2>&1
echo "✓ Зависимости установлены"

# Запустить инициализацию БД
echo ""
echo "🗄️  Инициализация базы данных..."
python3 << END
import app
with app.app.app_context():
    app.init_db()
    print("✓ База данных инициализирована")
END

echo ""
echo "=================================="
echo "✓ Setup Complete!"
echo "=================================="
echo ""
echo "📝 Для запуска используйте:"
echo ""
echo "  1️⃣  Flask API (основной сервер):"
echo "     source venv/bin/activate"
echo "     python app.py"
echo "     → http://localhost:5000"
echo ""
echo "  2️⃣  Analytics Dashboard:"
echo "     source venv/bin/activate"
echo "     python dashboard.py"
echo "     → http://localhost:8050"
echo ""
echo "  3️⃣  Jupyter Notebook (анализ):"
echo "     source venv/bin/activate"
echo "     jupyter notebook"
echo ""
