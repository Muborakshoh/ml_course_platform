@echo off
REM MLOps Academy - Быстрый Старт (Windows)

echo 🚀 MLOps Academy - Быстрый Старт
echo ==================================
echo.

REM Проверить виртуальное окружение
if not exist "backend\venv" (
    echo ❌ Виртуальное окружение не найдено. Выполните setup.bat сначала.
    exit /b 1
)

REM Активировать окружение
echo 📦 Активация виртуального окружения...
call backend\venv\Scripts\activate.bat

REM Перейти в папку backend
cd backend

REM Запустить Flask API
echo 🔧 Запуск Flask API (порт 5000)...
start "Flask API" python app.py
timeout /t 3 /nobreak

REM Запустить Dashboard
echo 📊 Запуск Analytics Dashboard (порт 8050)...
start "Analytics Dashboard" python dashboard.py

cd ..

echo.
echo ==================================
echo ✅ Все сервисы запущены!
echo ==================================
echo.
echo 📍 Доступные адреса:
echo   • Frontend (фронтенд):      http://localhost
echo   • API (основной сервер):    http://localhost:5000
echo   • Dashboard (аналитика):    http://localhost:8050
echo.
echo 💡 Подсказка: используйте Ctrl+C в каждом окне для остановки сервиса
echo.
pause
