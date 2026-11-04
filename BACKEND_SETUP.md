# 🎉 MLOps Academy - Backend Successfully Added!

## 📦 Что было добавлено:

### 1. **Flask REST API** (`app.py`)
- ✅ Управление пользователями (регистрация, вход)
- ✅ Управление курсами (создание, получение)
- ✅ Управление регистрациями (enrollment)
- ✅ Analytics endpoints
- ✅ SQLite база данных (SQLAlchemy ORM)
- ✅ CORS поддержка для фронтенда

**API Base URL:** `http://localhost:5000/api`

### 2. **Analytics Dashboard** (`dashboard.py`)
- 📊 Real-time KPI cards (пользователи, курсы, регистрации)
- 📈 Графики регистраций по датам
- 📚 Популярность курсов
- 🔄 Auto-refresh каждые 30 секунд
- 🎨 Красивый интерфейс с Dash + Plotly

**Dashboard URL:** `http://localhost:8050`

### 3. **Jupyter Notebook** (`data_analysis.ipynb`)
- 📓 Анализ данных пользователей
- 📊 Статистика курсов
- 📈 Тренды регистраций
- 🎨 Визуализация с Plotly
- 💾 Интеграция с API

### 4. **Database Schema**
3 таблицы:
- **users** - пользователи (username, email, password, full_name)
- **courses** - курсы (title, description, level, duration, price)
- **enrollments** - регистрации (user_id, course_id, progress, completed)

### 5. **Setup Scripts**
- `setup.sh` / `setup.bat` - автоматическая инициализация
- `start_all.sh` / `start_all.bat` - запуск всех сервисов
- `init_test_data.py` - создание тестовых данных

### 6. **API Client Libraries**
- `api_client.js` - JavaScript класс для фронтенда
- `api_client.py` - Python класс для других сервисов

### 7. **Configuration & Documentation**
- `.env` - переменные окружения
- `requirements.txt` - Python зависимости
- `README.md` - полная документация

---

## 🚀 Быстрый Старт:

### macOS/Linux:
```bash
cd backend
chmod +x setup.sh start_all.sh
./setup.sh
./start_all.sh
```

### Windows:
```cmd
cd backend
setup.bat
start_all.bat
```

---

## 📍 После Запуска:

1. **Frontend:** http://localhost (или port 8000/3000)
2. **API Server:** http://localhost:5000
3. **Analytics:** http://localhost:8050
4. **Code Terminal:** http://localhost:5000/terminal 🆕
5. **Jupyter:** http://localhost:8888

---

## 🔌 Интеграция с Фронтендом:

Добавьте в свой `app.js` или создайте новый файл:

```javascript
// Подключить API client
const api = new MLOpsAPIClient('http://localhost:5000/api');

// Регистрация
async function register() {
  const result = await api.register('username', 'email@example.com', 'password', 'Full Name');
  console.log(result);
}

// Получить курсы
async function loadCourses() {
  const courses = await api.getCourses();
  console.log(courses);
}

// Логин
async function login() {
  const result = await api.login('username', 'password');
  console.log(result);
}
```

Скопируйте `backend/api_client.js` в папку фронтенда и подключите:
```html
<script src="api_client.js"></script>
```

---

## 📊 API Endpoints:

### Users
- `POST /api/users/register` - Регистрация
- `POST /api/users/login` - Вход
- `GET /api/users` - Все пользователи
- `GET /api/users/<id>` - Пользователь

### Courses
- `GET /api/courses` - Все курсы
- `GET /api/courses/<id>` - Курс
- `POST /api/courses` - Создать курс

### Enrollments
- `POST /api/enrollments` - Записать на курс
- `GET /api/enrollments/<user_id>` - Курсы пользователя
- `PUT /api/enrollments/<id>/progress` - Обновить прогресс

### Analytics
- `GET /api/analytics/stats` - Статистика
- `GET /api/analytics/courses-popularity` - Популярность
- `GET /api/analytics/users-by-date` - Регистрации по датам

---

## 🧪 Тестовые Данные:

```bash
cd backend
python init_test_data.py
```

**Создастся:**
- 5 пользователей (alice, bob, charlie, diana, eve)
- 5 курсов
- Случайные регистрации и прогресс

**Пароль для всех:** `pass123`

---

## 📁 Структура Проекта:

```
ml_course_platform/
├── backend/
│   ├── app.py                 # Flask API
│   ├── dashboard.py          # Analytics Dashboard
│   ├── data_analysis.ipynb   # Jupyter Notebook
│   ├── api_client.js         # JavaScript API client
│   ├── api_client.py         # Python API client
│   ├── init_test_data.py     # Тестовые данные
│   ├── requirements.txt      # Зависимости
│   ├── .env                  # Конфиг
│   ├── setup.sh / setup.bat  # Инициализация
│   ├── start_all.sh / start_all.bat # Запуск
│   └── README.md             # Документация
├── index.html
├── app.js
├── login.html
├── courses.html
└── ... другие файлы фронтенда
```

---

## 🆘 Решение Проблем:

**API не запускается:**
```bash
# Проверить Python
python3 --version

# Переустановить зависимости
cd backend
pip install -r requirements.txt --force-reinstall
```

**Port уже используется:**
```bash
# Найти процесс
lsof -i :5000

# Убить процесс
kill -9 <PID>
```

**Import errors:**
```bash
# Убедитесь, что venv активирована
which python  # Должна быть в venv/bin
```

---

## 🎯 Следующие Шаги:

1. ✅ Развернуть на production (Heroku, Azure, AWS)
2. ✅ Добавить JWT аутентификацию
3. ✅ Улучшить валидацию данных
4. ✅ Написать unit tests
5. ✅ Добавить логирование
6. ✅ Настроить CI/CD

---

## 📚 Дополнительные Ресурсы:

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Dash Documentation](https://dash.plotly.com/)
- [Jupyter Documentation](https://jupyter.org/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)

---

**✅ Backend готов к использованию!** 🎉

Начните с запуска `setup.sh` / `setup.bat`, затем `start_all.sh` / `start_all.bat`
