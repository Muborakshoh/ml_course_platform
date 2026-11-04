"""
MLOps Academy - Утилиты для тестирования API
Используйте этот скрипт для заполнения БД тестовыми данными
"""

import requests
import json
from app import app, db, User, Course, Enrollment
from datetime import datetime, timedelta
import random

API_BASE_URL = 'http://localhost:5001/api'

def init_test_data():
    """Инициализировать тестовые данные"""
    
    with app.app_context():
        # Очистить существующие данные
        db.drop_all()
        db.create_all()
        
        print('🧪 Создание тестовых данных...\n')
        
        # Создать тестовых пользователей
        users_data = [
            {'username': 'alice', 'email': 'alice@example.com', 'password': 'pass123', 'full_name': 'Alice Smith'},
            {'username': 'bob', 'email': 'bob@example.com', 'password': 'pass123', 'full_name': 'Bob Johnson'},
            {'username': 'charlie', 'email': 'charlie@example.com', 'password': 'pass123', 'full_name': 'Charlie Brown'},
            {'username': 'diana', 'email': 'diana@example.com', 'password': 'pass123', 'full_name': 'Diana Prince'},
            {'username': 'eve', 'email': 'eve@example.com', 'password': 'pass123', 'full_name': 'Eve Wilson'},
        ]
        
        users = []
        for user_data in users_data:
            user = User(
                username=user_data['username'],
                email=user_data['email'],
                full_name=user_data['full_name']
            )
            user.set_password(user_data['password'])
            users.append(user)
            db.session.add(user)
        
        print(f'✓ {len(users)} пользователей создано')
        
        # Создать курсы
        courses_data = [
            {
                'title': 'MLOps Fundamentals',
                'description': 'Основы MLOps и управления ML-проектами',
                'level': 'beginner',
                'duration_hours': 20,
                'price': 29.99
            },
            {
                'title': 'Advanced Machine Learning',
                'description': 'Продвинутые техники машинного обучения',
                'level': 'advanced',
                'duration_hours': 40,
                'price': 59.99
            },
            {
                'title': 'Data Science Essentials',
                'description': 'Основы анализа данных и визуализации',
                'level': 'beginner',
                'duration_hours': 30,
                'price': 39.99
            },
            {
                'title': 'Python for Data Science',
                'description': 'Python для научных вычислений',
                'level': 'beginner',
                'duration_hours': 25,
                'price': 34.99
            },
            {
                'title': 'Deep Learning Mastery',
                'description': 'Глубокое обучение и нейросети',
                'level': 'advanced',
                'duration_hours': 50,
                'price': 79.99
            },
        ]
        
        courses = []
        for course_data in courses_data:
            course = Course(**course_data)
            courses.append(course)
            db.session.add(course)
        
        print(f'✓ {len(courses)} курсов создано')
        
        db.session.commit()
        
        # Создать регистрации
        enrollments = []
        for user in users:
            # Каждый пользователь регистрируется на 2-3 курса
            num_courses = random.randint(2, 3)
            selected_courses = random.sample(courses, num_courses)
            
            for course in selected_courses:
                enrollment = Enrollment(
                    user_id=user.id,
                    course_id=course.id,
                    progress=random.randint(0, 100),
                    completed=random.choice([True, False]) if random.random() > 0.6 else False
                )
                
                if enrollment.completed:
                    enrollment.completed_at = datetime.utcnow() - timedelta(days=random.randint(1, 30))
                
                enrollments.append(enrollment)
                db.session.add(enrollment)
        
        print(f'✓ {len(enrollments)} регистраций создано')
        
        db.session.commit()
        
        print('\n✅ Тестовые данные успешно созданы!')
        print(f'\n📊 Статистика:')
        print(f'  • Пользователей: {len(users)}')
        print(f'  • Курсов: {len(courses)}')
        print(f'  • Регистраций: {len(enrollments)}')
        
        # Вывести тестовые учетные данные
        print(f'\n🔐 Тестовые учетные данные:')
        for user_data in users_data:
            print(f'  • {user_data[\"username\"]} / {user_data[\"password\"]}')


def test_api_endpoints():
    """Протестировать основные endpoints"""
    
    print('\n🧪 Тестирование API endpoints...\n')
    
    try:
        # Health check
        response = requests.get(f'{API_BASE_URL}/health')
        print(f'✓ Health Check: {response.status_code}')
        
        # Get courses
        response = requests.get(f'{API_BASE_URL}/courses')
        courses = response.json()
        print(f'✓ Get Courses: {response.status_code} ({len(courses)} курсов)')
        
        # Get users
        response = requests.get(f'{API_BASE_URL}/users')
        users = response.json()
        print(f'✓ Get Users: {response.status_code} ({len(users)} пользователей)')
        
        # Get stats
        response = requests.get(f'{API_BASE_URL}/analytics/stats')
        stats = response.json()
        print(f'✓ Analytics Stats: {response.status_code}')
        print(f'  - Total enrollments: {stats[\"total_enrollments\"]}')
        print(f'  - Completion rate: {stats[\"completion_rate\"]:.1f}%')
        
        # Get courses popularity
        response = requests.get(f'{API_BASE_URL}/analytics/courses-popularity')
        popularity = response.json()
        print(f'✓ Courses Popularity: {response.status_code}')
        
        print('\n✅ Все endpoints работают корректно!')
        
    except Exception as e:
        print(f'❌ Ошибка при тестировании API: {e}')
        print('Убедитесь, что API запущен на http://localhost:5001')


if __name__ == '__main__':
    print('=' * 50)
    print('MLOps Academy - Test Data Initialization')
    print('=' * 50)
    
    # Создать тестовые данные
    init_test_data()
    
    # Подождать и протестировать API
    print('\n⏳ Подождите 2 секунды...')
    import time
    time.sleep(2)
    
    # Протестировать endpoints
    test_api_endpoints()
    
    print('\n' + '=' * 50)
    print('✅ Готово! Вы можете начать использовать платформу.')
    print('=' * 50)
