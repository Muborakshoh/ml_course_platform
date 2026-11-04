# 🐍 Code Terminal - Руководство

## Что это?

**Code Terminal** это интерактивный Python интерпретатор прямо в браузере. Вы можете писать и выполнять Python код без установки IDE или Jupyter.

## Как открыть?

1. Запустите бекенд:
   ```bash
   cd backend
   ./start_all.sh  # или python app.py
   ```

2. Откройте в браузере:
   ```
   http://localhost:5000/terminal
   ```

## Интерфейс

```
┌─────────────────────────────┬─────────────────────────────┐
│  Code Editor                │  Output                     │
│  (левая панель)             │  (правая панель)            │
│                             │                             │
│ import pandas as pd         │ ✓ Code executed             │
│ df = pd.DataFrame(...)      │                             │
│ print(df.head())            │ DataFrame output here       │
│                             │                             │
│ Ctrl+Enter для выполнения   │ Errors (красный)            │
└─────────────────────────────┴─────────────────────────────┘
```

## Основные действия

### Выполнить код

**Способ 1: Кнопка**
- Нажмите кнопку `▶ Execute` над редактором

**Способ 2: Клавиатура**
- Используйте `Ctrl + Enter` (Windows/Linux)
- Используйте `Cmd + Enter` (macOS)

### Очистить редактор

- Нажмите кнопку `Clear`

### Очистить консоль

- Нажмите кнопку `Clear` в панели Output

### Сбросить окружение

- Нажмите кнопку `⟲ Reset`
- Все переменные будут удалены
- Окружение переинициализируется

## Доступные библиотеки

```python
# Уже импортированы и готовы к использованию:
import pandas as pd       # Анализ данных
import numpy as np        # Числовые вычисления
import plotly.express as px    # Графики
import plotly.graph_objects as go  # Продвинутые графики
from datetime import datetime, timedelta  # Работа со временем
import requests           # HTTP запросы
import json               # Работа с JSON

# API URL уже определен:
API_URL = 'http://localhost:5000/api'
```

## Примеры кода

### Пример 1: Получить данные с API

```python
import requests
import json

# Получить все курсы
response = requests.get(f'{API_URL}/courses')
courses = response.json()

print(f"Всего курсов: {len(courses)}")
print("\nПервый курс:")
print(json.dumps(courses[0], indent=2))
```

**Результат:**
```
Всего курсов: 5

Первый курс:
{
  "id": 1,
  "title": "MLOps Fundamentals",
  "level": "beginner",
  "price": 29.99
}
```

---

### Пример 2: Получить статистику платформы

```python
# Получить статистику
response = requests.get(f'{API_URL}/analytics/stats')
stats = response.json()

print("📊 Platform Statistics:")
print(f"  • Users: {stats['total_users']}")
print(f"  • Courses: {stats['total_courses']}")
print(f"  • Enrollments: {stats['total_enrollments']}")
print(f"  • Completion Rate: {stats['completion_rate']:.1f}%")
print(f"  • Average Progress: {stats['avg_progress']:.1f}%")
```

---

### Пример 3: Анализ данных с Pandas

```python
import pandas as pd

# Создать DataFrame
data = {
    'course_id': [1, 2, 3, 4, 5],
    'title': ['MLOps', 'ML Advanced', 'Data Science', 'Python', 'Deep Learning'],
    'price': [29.99, 59.99, 39.99, 34.99, 79.99],
    'level': ['beginner', 'advanced', 'beginner', 'beginner', 'advanced']
}

df = pd.DataFrame(data)

print("DataFrame:")
print(df)

print("\nОписание:")
print(df.describe())

print("\nСредняя цена по уровню:")
print(df.groupby('level')['price'].mean())
```

**Результат:**
```
DataFrame:
   course_id            title   price      level
0           1           MLOps   29.99   beginner
1           2      ML Advanced   59.99   advanced
2           3     Data Science   39.99   beginner
...

Описание:
       course_id      price
count         5.0  5.000000
mean          3.0 48.794000
std           1.4 19.537944
...

Средняя цена по уровню:
beginner    34.99
advanced    69.99
```

---

### Пример 4: Регистрация пользователя

```python
# Создать нового пользователя
new_user = {
    'username': 'john_doe',
    'email': 'john@example.com',
    'password': 'secure_password123',
    'full_name': 'John Doe'
}

response = requests.post(f'{API_URL}/users/register', json=new_user)

if response.status_code == 201:
    result = response.json()
    print("✓ User registered successfully!")
    print(f"User ID: {result['user']['id']}")
    print(f"Username: {result['user']['username']}")
else:
    print(f"Error: {response.json()}")
```

---

### Пример 5: Записать пользователя на курс

```python
# Данные для регистрации
enrollment = {
    'user_id': 1,        # ID пользователя
    'course_id': 1       # ID курса
}

response = requests.post(f'{API_URL}/enrollments', json=enrollment)

if response.status_code == 201:
    print("✓ User enrolled successfully!")
    result = response.json()
    print(f"Enrollment ID: {result['enrollment']['id']}")
    print(f"Course: {result['enrollment']['course_title']}")
else:
    print(f"Error: {response.json()}")
```

---

### Пример 6: Визуализация данных

```python
import pandas as pd
import requests
import plotly.express as px

# Получить популярность курсов
response = requests.get(f'{API_URL}/analytics/courses-popularity')
data = response.json()

# Создать DataFrame
df = pd.DataFrame(data)

# Создать график (в браузере)
fig = px.bar(df, x='title', y='enrollments',
             title='Course Popularity',
             labels={'title': 'Course', 'enrollments': 'Enrollments'},
             color='enrollments')

print("Graph created! (displayed below)")
```

---

## Советы и трюки

### 💡 Сохранение переменных

Все переменные сохраняются между выполнениями кода:

```python
# Первое выполнение
x = 10

# Второе выполнение
print(x + 5)  # ✓ Выведет 15
```

### 💡 Многострочный код

Вы можете писать полноценные программы:

```python
def calculate_average(numbers):
    return sum(numbers) / len(numbers)

scores = [85, 92, 78, 95, 88]
avg = calculate_average(scores)
print(f"Average: {avg:.2f}")
```

### 💡 Обработка ошибок

```python
try:
    result = requests.get(f'{API_URL}/users/999')
    user = result.json()
except Exception as e:
    print(f"Error: {e}")
```

### 💡 Просмотр больших данных

```python
import pandas as pd

df = pd.DataFrame({'col1': range(100), 'col2': range(100, 200)})

# Показать только первые 5 строк
print(df.head())

# Показать последние 3 строки
print(df.tail(3))

# Количество строк
print(f"Total rows: {len(df)}")
```

---

## Ограничения

### ⚠️ Не поддерживается

- ❌ GUI фреймворки (tkinter, PyQt)
- ❌ Фоновые процессы (threading)
- ❌ Загрузка файлов на диск
- ❌ Прямое отображение matplotlib графиков (только plotly)

### ✅ Альтернативы

- Используйте **plotly** для интерактивных графиков
- Выводите данные как **текст** или **JSON**
- Используйте **pandas** для таблиц

---

## Клавиатурные сокращения

| Клавиша | Действие |
|---------|----------|
| `Ctrl/Cmd + Enter` | Выполнить код |
| `Tab` | Добавить отступ (4 пробела) |
| `Ctrl + A` | Выделить всё |
| `Ctrl + C` | Копировать |
| `Ctrl + V` | Вставить |

---

## Поиск неисправностей

### Код не выполняется

1. Проверьте синтаксис Python
2. Убедитесь что нажали **Execute** или **Ctrl+Enter**
3. Смотрите ошибки в панели Output (красный текст)

### API недоступен

```
requests.exceptions.ConnectionError
```

**Решение:**
- Убедитесь что Flask API запущен (`http://localhost:5000/api/health`)
- Перезагрузите браузер

### Библиотека не найдена

```
ModuleNotFoundError: No module named 'xxx'
```

**Решение:**
- Может быть пакет не установлен
- Нажмите `⟲ Reset` чтобы переинициализировать

---

## 📚 Дополнительные ресурсы

- [Pandas Documentation](https://pandas.pydata.org/)
- [Numpy Documentation](https://numpy.org/)
- [Plotly Documentation](https://plotly.com/python/)
- [Requests Documentation](https://requests.readthedocs.io/)

---

**Создано:** 8 июня 2026  
**Версия:** 1.0.0
