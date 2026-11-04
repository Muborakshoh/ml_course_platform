# 🎯 MLOps Academy - Полная Структура Проекта

## 📁 Файловая Структура:

```
ml_course_platform/
│
├── 📄 Frontend Files (Фронтенд)
│   ├── index.html            # Главная страница
│   ├── login.html            # Страница входа
│   ├── courses.html          # Каталог курсов
│   ├── pricing.html          # Тарифы
│   ├── about.html            # О проекте
│   ├── start.html            # Начало
│   ├── app.js                # Основной JavaScript
│   └── styles.css            # Стили
│
├── 🔧 Backend (Новое!)
│   ├── app.py                     # Flask API (порт 5000)
│   ├── dashboard.py               # Analytics Dashboard (порт 8050)
│   ├── data_analysis.ipynb        # Jupyter Notebook
│   ├── api_client.js              # JS API Client для фронтенда
│   ├── api_client.py              # Python API Client
│   ├── init_test_data.py          # Создание тестовых данных
│   ├── mlops_academy.db           # SQLite База данных (автоматически создается)
│   │
│   ├── 📦 Конфигурация
│   │   ├── requirements.txt       # Python зависимости
│   │   ├── .env                   # Переменные окружения
│   │   └── .gitignore            # Git ignore
│   │
│   ├── 🚀 Скрипты запуска
│   │   ├── setup.sh               # Инициализация (macOS/Linux)
│   │   ├── setup.bat              # Инициализация (Windows)
│   │   ├── start_all.sh           # Запуск всех сервисов (macOS/Linux)
│   │   └── start_all.bat          # Запуск всех сервисов (Windows)
│   │
│   ├── 📚 Документация
│   │   └── README.md              # Полная документация бекенда
│   │
│   └── venv/                      # Виртуальное окружение Python
│       └── [зависимости]
│
└── 📄 BACKEND_SETUP.md            # Эта документация
```

## 🎯 Компоненты Проекта:

### 1️⃣ Flask REST API (`app.py`)
**Функции:**
- ✅ User Management (регистрация, вход)
- ✅ Course Management (создание, получение)
- ✅ Enrollment Management (запись на курсы)
- ✅ Analytics API (статистика)
- ✅ SQLite Database (SQLAlchemy ORM)
- ✅ CORS поддержка

**Порт:** 5000
**URL:** `http://localhost:5000/api`

### 2️⃣ Analytics Dashboard (`dashboard.py`)
**Функции:**
- 📊 Real-time KPI Cards
- 📈 Registration Trend Chart
- 📚 Course Popularity Chart
- 🔄 Auto-refresh (30 сек)
- 🎨 Beautiful UI (Dash + Plotly)

**Порт:** 8050
**URL:** `http://localhost:8050`

### 3️⃣ Jupyter Notebook (`data_analysis.ipynb`)
**Функции:**
- 📓 Data Analysis & Exploration
- 📊 Course Statistics
- 📈 Registration Trends
- 🎨 Visualizations (Plotly)
- 💾 API Integration

**URL:** `http://localhost:8888`

### 4️⃣ Database (`mlops_academy.db`)
**Таблицы:**
- `users` - Пользователи
- `courses` - Курсы
- `enrollments` - Регистрации

### 5️⃣ API Clients
- **JavaScript:** `api_client.js` для фронтенда
- **Python:** `api_client.py` для других сервисов

---

## 🚀 Установка и Запуск:

### Шаг 1: Инициализация

**На macOS/Linux:**
```bash
cd backend
chmod +x setup.sh start_all.sh
./setup.sh
```

**На Windows:**
```cmd
cd backend
setup.bat
```

Это создаст:
- ✅ Виртуальное окружение Python
- ✅ Установит все зависимости
- ✅ Инициализирует БД

### Шаг 2: Запуск Сервисов

**На macOS/Linux:**
```bash
./start_all.sh
```

**На Windows:**
```cmd
start_all.bat
```

### Шаг 3: Проверка

Откройте в браузере:
- API: http://localhost:5000/api/health
- Dashboard: http://localhost:8050
- Jupyter: http://localhost:8888

---

## 🧪 Создание Тестовых Данных:

```bash
cd backend
source venv/bin/activate  # На macOS/Linux
python init_test_data.py
```

Создаст:
- 5 пользователей (alice, bob, charlie, diana, eve)
- 5 курсов
- Случайные регистрации

Пароль для всех: **pass123**

---

## 📊 API Endpoints:

### Health Check
```
GET /api/health
```

### Users
```
POST   /api/users/register          # Регистрация
POST   /api/users/login             # Вход
GET    /api/users                   # Все пользователи
GET    /api/users/<user_id>         # Один пользователь
```

### Courses
```
GET    /api/courses                 # Все курсы
GET    /api/courses/<course_id>     # Один курс
POST   /api/courses                 # Создать курс
```

### Enrollments
```
POST   /api/enrollments                        # Записать на курс
GET    /api/enrollments/<user_id>              # Курсы пользователя
PUT    /api/enrollments/<enrollment_id>/progress  # Обновить прогресс
```

### Analytics
```
GET    /api/analytics/stats                # Статистика
GET    /api/analytics/courses-popularity   # Популярность курсов
GET    /api/analytics/users-by-date        # Регистрации по датам
```

---

## 💻 Примеры Использования:

### JavaScript в HTML:

```html
<script src="backend/api_client.js"></script>
<script>
  const api = new MLOpsAPIClient();

  // Регистрация
  async function signup() {
    const result = await api.register('john', 'john@example.com', 'pass', 'John Doe');
    console.log(result);
  }

  // Логин
  async function signin() {
    const result = await api.login('john', 'pass');
    if (result.user) {
      console.log('Вход успешен:', result.user);
    }
  }

  // Получить курсы
  async function showCourses() {
    const courses = await api.getCourses();
    console.log(courses);
  }

  // Записать на курс
  async function enrollCourse() {
    const result = await api.enrollCourse(1, 1); // user_id=1, course_id=1
    console.log(result);
  }
</script>
```

### cURL примеры:

```bash
# Регистрация
curl -X POST http://localhost:5000/api/users/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john",
    "email": "john@example.com",
    "password": "password123",
    "full_name": "John Doe"
  }'

# Логин
curl -X POST http://localhost:5000/api/users/login \
  -H "Content-Type: application/json" \
  -d '{"username": "john", "password": "password123"}'

# Получить курсы
curl http://localhost:5000/api/courses

# Статистика
curl http://localhost:5000/api/analytics/stats
```

---

## 🔧 Настройка Переменных Окружения:

Файл `backend/.env`:

```
FLASK_ENV=development          # development или production
FLASK_APP=app.py               # Основной файл приложения
DATABASE_URL=sqlite:///mlops_academy.db  # URL БД
SECRET_KEY=dev-secret          # Измените на production!
DEBUG=True                     # Отключите на production
```

---

## 📋 Требуемые Пакеты:

Все установятся автоматически через `requirements.txt`:

- **Flask 2.3.3** - Веб-фреймворк
- **Flask-SQLAlchemy 3.0.5** - ORM для БД
- **Flask-CORS 4.0.0** - CORS поддержка
- **Dash 2.14.1** - Dashboard
- **Plotly 5.16.1** - Графики
- **Pandas 2.0.3** - Анализ данных
- **Jupyter 1.0.0** - Notebook
- **Requests 2.31.0** - HTTP запросы

---

## 🐛 Решение Проблем:

### Port уже используется

```bash
# Найти процесс на порту 5000
lsof -i :5000

# Убить процесс
kill -9 <PID>
```

### Import errors

```bash
# Убедитесь, что venv активирована
which python  # Должна показать venv/bin/python

# Переустановите
pip install -r requirements.txt --force-reinstall
```

### Database issues

```bash
# Удалить и пересоздать БД
rm backend/mlops_academy.db
python backend/app.py  # БД создастся автоматически
```

### Dashboard не загружается

```bash
# Проверить Flask API
curl http://localhost:5000/api/health

# Перезагрузить Dashboard
kill процесс
python backend/dashboard.py
```

---

## 📈 Интеграция с Фронтендом:

### 1. Подключить API Client

В папку фронтенда скопируйте `backend/api_client.js`

### 2. В HTML добавьте:

```html
<script src="api_client.js"></script>
```

### 3. Используйте в JavaScript:

```javascript
const api = new MLOpsAPIClient('http://localhost:5000/api');

// Все методы готовы к использованию
await api.register(...);
await api.login(...);
await api.getCourses();
// и т.д.
```

---

## 🎯 Следующие Шаги:

1. ✅ **Тестирование** - Запустить `init_test_data.py`
2. ✅ **Интеграция** - Подключить API Client в фронтенде
3. ✅ **Безопасность** - Добавить JWT аутентификацию
4. ✅ **Validation** - Улучшить валидацию данных
5. ✅ **Testing** - Написать unit tests
6. ✅ **Deployment** - Развернуть на production

---

## 📚 Документация:

- [Flask Docs](https://flask.palletsprojects.com/)
- [Dash Docs](https://dash.plotly.com/)
- [Jupyter Docs](https://jupyter.org/)
- [SQLAlchemy Docs](https://docs.sqlalchemy.org/)
- [Plotly Docs](https://plotly.com/python/)

---

## ✅ Готово!

Все компоненты добавлены и готовы к использованию:

1. 🔧 **Flask API** с полной функциональностью
2. 📊 **Analytics Dashboard** с real-time метриками
3. 📓 **Jupyter Notebook** для анализа данных
4. 🗄️ **SQLite БД** с 3 таблицами
5. 🔌 **API Clients** для интеграции
6. 🚀 **Скрипты** для быстрого старта

**Начните с:** `cd backend && ./setup.sh && ./start_all.sh`

---

**Дата создания:** 8 июня 2026  
**Версия:** 1.0.0  
**Статус:** ✅ Готово к использованию
