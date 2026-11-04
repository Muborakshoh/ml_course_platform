# MLOps Academy Backend Setup Guide

## 📋 Структура Бекенда

```
backend/
├── app.py                 # Flask API (порт 5000)
├── terminal.html          # 🆕 Code Terminal в браузере
├── dashboard.py          # Dash Analytics Dashboard (порт 8050)
├── data_analysis.ipynb   # Jupyter Notebook для анализа данных
├── requirements.txt      # Python зависимости
├── .env                  # Переменные окружения
├── .gitignore           # Git ignore файл
└── venv/                # Виртуальное окружение
```

## 🚀 Быстрый Старт

### 1. Установка Python зависимостей

```bash
cd backend

# Создать виртуальное окружение (первый раз)
python3 -m venv venv

# Активировать окружение
source venv/bin/activate  # На macOS/Linux
# или
venv\Scripts\activate     # На Windows

# Установить зависимости
pip install -r requirements.txt
```

### 2. Запуск Flask API (Основной Сервер)

```bash
# Убедитесь, что venv активирована
python app.py
```

**API будет доступен по адресу:** `http://localhost:5000`

**Проверить здоровье API:**
```bash
curl http://localhost:5000/api/health
```

### 2.5 🆕 Code Terminal (Интерактивный Python в Браузере)

```bash
# Terminal открыть в браузере
http://localhost:5000/terminal
```

**Функции:**
- 📝 Редактор кода с подсветкой синтаксиса
- ▶ Выполнение Python кода прямо в браузере
- 📊 Встроенный вывод результатов
- 🔄 Сброс окружения
- 📚 Готовые примеры кода
- 🎯 Интеграция с API

**Доступные библиотеки:**
- pandas, numpy - анализ данных
- plotly - графики
- requests - работа с API
- datetime - работа со временем

### 3. Запуск Analytics Dashboard

В отдельном терминале:

```bash
source venv/bin/activate  # Активировать venv
python dashboard.py
```

**Dashboard будет доступен по адресу:** `http://localhost:8050`

### 4. Запуск Jupyter Notebook

В отдельном терминале:

```bash
source venv/bin/activate  # Активировать venv
jupyter notebook
```

Откроется браузер. Найдите файл `data_analysis.ipynb` и откройте его.

## 📚 API Документация

### Основные Endpoints

#### Health Check
- `GET /api/health` - Проверка статуса сервера

#### Code Execution (🆕 Python Terminal)
- `POST /api/code/execute` - Выполнить Python код
  ```json
  {
    "code": "import pandas as pd\nprint(pd.__version__)"
  }
  ```
- `POST /api/code/reset` - Сбросить окружение
- `GET /api/code/libraries` - Список доступных библиотек

#### Пользователи (Users)
- `POST /api/users/register` - Регистрация нового пользователя
  ```json
  {
    "username": "john_doe",
    "email": "john@example.com",
    "password": "secure_password",
    "full_name": "John Doe"
  }
  ```

- `POST /api/users/login` - Вход в систему
  ```json
  {
    "username": "john_doe",
    "password": "secure_password"
  }
  ```

- `GET /api/users` - Получить всех пользователей
- `GET /api/users/<user_id>` - Получить информацию о пользователе

#### Курсы (Courses)
- `GET /api/courses` - Получить все курсы
- `GET /api/courses/<course_id>` - Получить информацию о курсе
- `POST /api/courses` - Создать новый курс (админ)
  ```json
  {
    "title": "Advanced ML",
    "description": "Продвинутые техники",
    "level": "advanced",
    "duration_hours": 40,
    "price": 59.99
  }
  ```

#### Регистрация на курсы (Enrollments)
- `POST /api/enrollments` - Записать пользователя на курс
  ```json
  {
    "user_id": 1,
    "course_id": 1
  }
  ```

- `GET /api/enrollments/<user_id>` - Получить курсы пользователя
- `PUT /api/enrollments/<enrollment_id>/progress` - Обновить прогресс

#### Аналитика (Analytics)
- `GET /api/analytics/stats` - Основная статистика
- `GET /api/analytics/users-by-date` - Регистрации по датам
- `GET /api/analytics/courses-popularity` - Популярность курсов

## 🗄️ База Данных

### Таблицы

**users** - Таблица пользователей
- id (INTEGER PRIMARY KEY)
- username (STRING UNIQUE)
- email (STRING UNIQUE)
- password_hash (STRING)
- full_name (STRING)
- created_at (DATETIME)
- updated_at (DATETIME)
- is_active (BOOLEAN)

**courses** - Таблица курсов
- id (INTEGER PRIMARY KEY)
- title (STRING)
- description (TEXT)
- level (STRING)
- duration_hours (INTEGER)
- price (FLOAT)
- created_at (DATETIME)
- updated_at (DATETIME)

**enrollments** - Таблица регистраций на курсы
- id (INTEGER PRIMARY KEY)
- user_id (INTEGER FK)
- course_id (INTEGER FK)
- enrolled_at (DATETIME)
- progress (INTEGER 0-100)
- completed (BOOLEAN)
- completed_at (DATETIME)

## 🎨 Dashboard Features

Analytics Dashboard предоставляет:

- **KPI Cards** - Основные метрики (пользователи, курсы, регистрации, % завершения)
- **User Registration Trend** - График регистраций по датам
- **Course Popularity Chart** - Популярность курсов по количеству регистраций
- **Auto-refresh** - Автоматическое обновление каждые 30 секунд

## 📊 Jupyter Notebook

`data_analysis.ipynb` включает:

1. Загрузка данных из API
2. Анализ пользователей
3. Статистика курсов
4. Тренды регистраций
5. Анализ уровней курсов
6. Анализ цен
7. Связь между длительностью и ценой
8. Визуализация с Plotly
9. Итоговый отчет

## 🔧 Переменные Окружения (.env)

```
FLASK_ENV=development
FLASK_APP=app.py
DATABASE_URL=sqlite:///mlops_academy.db
SECRET_KEY=your-secret-key-change-in-production
DEBUG=True
```

## 🐛 Решение Проблем

### Port already in use (Порт уже используется)

```bash
# Найти процесс на порту 5000
lsof -i :5000

# Убить процесс
kill -9 <PID>
```

### Import errors (Ошибки импорта)

```bash
# Убедитесь, что venv активирована
which python  # Должен показать путь в venv/bin

# Переустановите зависимости
pip install -r requirements.txt --force-reinstall
```

### Database issues (Проблемы с БД)

```bash
# Удалить старую БД
rm mlops_academy.db

# Перезапустить API (БД создастся автоматически)
python app.py
```

## 📝 Пример использования API (curl)

```bash
# Регистрация пользователя
curl -X POST http://localhost:5000/api/users/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "password123",
    "full_name": "Test User"
  }'

# Получить все курсы
curl http://localhost:5000/api/courses

# Статистика
curl http://localhost:5000/api/analytics/stats
```

## 🌐 Интеграция с Фронтенд

Обновите `app.js` в корневой папке для подключения к API:

```javascript
const API_BASE_URL = 'http://localhost:5000/api';

// Регистрация
async function register(username, email, password, fullName) {
  const response = await fetch(`${API_BASE_URL}/users/register`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username, email, password, full_name: fullName })
  });
  return response.json();
}

// Получить курсы
async function getCourses() {
  const response = await fetch(`${API_BASE_URL}/courses`);
  return response.json();
}
```

## 📚 Дополнительные ресурсы

- Flask Documentation: https://flask.palletsprojects.com/
- Dash Documentation: https://dash.plotly.com/
- Plotly Documentation: https://plotly.com/python/
- Jupyter Documentation: https://jupyter.org/
- SQLAlchemy Documentation: https://docs.sqlalchemy.org/

## 🐍 Code Terminal (Python в Браузере)

### Как использовать:

1. **Открыть терминал:**
   ```
   http://localhost:5000/terminal
   ```

2. **Написать Python код:**
   ```python
   import pandas as pd
   import requests
   
   # Получить курсы с API
   response = requests.get('http://localhost:5000/api/courses')
   courses = response.json()
   
   # Создать DataFrame
   df = pd.DataFrame(courses)
   print(df.head())
   ```

3. **Выполнить:**
   - Нажмите кнопку **▶ Execute**
   - Или используйте **Ctrl/Cmd + Enter**

4. **Результат:**
   - Вывод отобразится справа в панели Output
   - Ошибки подсвечены красным

### Доступные библиотеки:

- **pandas** - Анализ данных
- **numpy** - Числовые вычисления
- **plotly** - Интерактивные графики
- **requests** - HTTP запросы
- **json** - Работа с JSON
- **datetime** - Работа со временем

### Примеры:

**Пример 1: Получить статистику**
```python
import requests
response = requests.get('http://localhost:5000/api/analytics/stats')
stats = response.json()
print(f"Пользователей: {stats['total_users']}")
print(f"Курсов: {stats['total_courses']}")
```

**Пример 2: Анализ данных**
```python
import pandas as pd
data = {'name': ['Alice', 'Bob'], 'score': [85, 92]}
df = pd.DataFrame(data)
print(df.describe())
```

## 🔧 Универсальный запуск (рекомендуется)

Если стандартные скрипты не запускаются, используйте корневой скрипт `run_all.sh`, который автоматически создаёт виртуальное окружение в `backend/.venv`, опционально устанавливает зависимости и запускает сервисы в фоне.

Команды:

```bash
# Выполнить полный запуск (создаст venv и установит пакеты):
./run_all.sh

# Пропустить установку зависимостей (если они уже установлены):
./run_all.sh --no-install

# Показать команды без выполнения (dry-run):
./run_all.sh --dry-run
```

Для корректной остановки сервисов выполните:

```bash
cd backend
./stop_all.sh
```

Логи сохраняются в `backend/logs/`.


## 🎯 Следующие Шаги

1. **Аутентификация** - Добавить JWT tokens для безопасности
2. **Validation** - Улучшить валидацию данных
3. **Testing** - Добавить unit tests
4. **Deployment** - Развернуть на production (Heroku, Azure, AWS)
5. **Monitoring** - Добавить логирование и мониторинг

---

**Создано:** 2026-06-08 | **Версия:** 1.0.0
