@echo off
REM MLOps Academy Backend Setup Script for Windows

echo 🚀 MLOps Academy Backend Setup
echo ==================================

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python не установлен. Пожалуйста, установите Python 3.8+
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✓ Python %PYTHON_VERSION% найден

REM Create venv if not exists
if not exist "venv" (
    echo 📦 Создание виртуального окружения...
    python -m venv venv
    echo ✓ Виртуальное окружение создано
)

REM Activate venv
echo 🔌 Активация виртуального окружения...
call venv\Scripts\activate.bat

REM Update pip
echo 📥 Обновление pip...
python -m pip install --upgrade pip >nul 2>&1

REM Install dependencies
echo 📚 Установка зависимостей...
pip install -r requirements.txt >nul 2>&1
echo ✓ Зависимости установлены

REM Initialize database
echo.
echo 🗄️  Инициализация базы данных...
python -c "import app; app.init_db()"
echo ✓ База данных инициализирована

echo.
echo ==================================
echo ✓ Setup Complete!
echo ==================================
echo.
echo 📝 Для запуска используйте:
echo.
echo  1️⃣  Flask API (основной сервер^):
echo     venv\Scripts\activate.bat
echo     python app.py
echo     → http://localhost:5000
echo.
echo  2️⃣  Analytics Dashboard:
echo     venv\Scripts\activate.bat
echo     python dashboard.py
echo     → http://localhost:8050
echo.
echo  3️⃣  Jupyter Notebook (анализ^):
echo     venv\Scripts\activate.bat
echo     jupyter notebook
echo.
