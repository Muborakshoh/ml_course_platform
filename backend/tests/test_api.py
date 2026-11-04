"""
Тесты для MLOps Academy API
Запуск: pytest test_api.py -v
"""

import pytest
import sys
import os

# Добавляем backend в путь
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app import app, db, User, Course, Enrollment, Lesson


@pytest.fixture
def client():
    """Создаёт тестовый клиент Flask с SQLite в памяти"""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['JWT_SECRET_KEY'] = 'test-secret-key'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            # Создаём тестовые курсы
            course1 = Course(title='Test Course 1', description='Desc 1', level='beginner', duration_hours=10, price=10)
            course2 = Course(title='Test Course 2', description='Desc 2', level='advanced', duration_hours=20, price=20)
            db.session.add_all([course1, course2])
            db.session.commit()
        yield client
        with app.app_context():
            db.drop_all()


@pytest.fixture
def admin_user(client):
    """Создаёт админа и возвращает токен"""
    res = client.post('/api/auth/register', json={
        'username': 'admin',
        'email': 'admin@test.com',
        'password': 'admin123',
        'full_name': 'Admin User'
    })
    # Проверяем, что регистрация прошла
    assert res.status_code == 201, f"Admin registration failed: {res.get_json()}"
    
    with app.app_context():
        user = User.query.filter_by(username='admin').first()
        user.role = 'admin'
        db.session.commit()
    
    login = client.post('/api/auth/login', json={
        'username': 'admin',
        'password': 'admin123'
    })
    assert login.status_code == 200, f"Admin login failed: {login.get_json()}"
    return login.get_json()['access_token']


@pytest.fixture
def student_user(client):
    """Создаёт студента и возвращает токен"""
    res = client.post('/api/auth/register', json={
        'username': 'student',
        'email': 'student@test.com',
        'password': 'student123',
        'full_name': 'Student User'
    })
    assert res.status_code == 201, f"Student registration failed: {res.get_json()}"
    
    login = client.post('/api/auth/login', json={
        'username': 'student',
        'password': 'student123'
    })
    assert login.status_code == 200, f"Student login failed: {login.get_json()}"
    return login.get_json()['access_token']

# ==================== HEALTH ====================

def test_health_check(client):
    res = client.get('/api/health')
    assert res.status_code == 200
    data = res.get_json()
    assert data['status'] == 'ok'


# ==================== REGISTRATION ====================

def test_register_success(client):
    res = client.post('/api/auth/register', json={
        'username': 'newuser',
        'email': 'new@test.com',
        'password': 'password123',
        'full_name': 'New User'
    })
    assert res.status_code == 201
    data = res.get_json()
    assert data['message'] == 'User registered successfully'
    assert data['user']['username'] == 'newuser'
    assert data['user']['role'] == 'student'


def test_register_duplicate_username(client):
    client.post('/api/auth/register', json={
        'username': 'dupuser',
        'email': 'dup1@test.com',
        'password': 'password123',
        'full_name': 'Dup'
    })
    res = client.post('/api/auth/register', json={
        'username': 'dupuser',
        'email': 'dup2@test.com',
        'password': 'password123',
        'full_name': 'Dup2'
    })
    assert res.status_code == 409
    assert 'already exists' in res.get_json()['error']


def test_register_duplicate_email(client):
    client.post('/api/auth/register', json={
        'username': 'user1',
        'email': 'same@test.com',
        'password': 'password123',
        'full_name': 'User1'
    })
    res = client.post('/api/auth/register', json={
        'username': 'user2',
        'email': 'same@test.com',
        'password': 'password123',
        'full_name': 'User2'
    })
    assert res.status_code == 409


def test_register_short_password(client):
    res = client.post('/api/auth/register', json={
        'username': 'shortpass',
        'email': 'short@test.com',
        'password': '123',
        'full_name': 'Short'
    })
    assert res.status_code == 400
    assert 'at least 6' in res.get_json()['error']


def test_register_invalid_email(client):
    res = client.post('/api/auth/register', json={
        'username': 'badmail',
        'email': 'not-an-email',
        'password': 'password123',
        'full_name': 'Bad'
    })
    assert res.status_code == 400
    assert 'Invalid email' in res.get_json()['error']


def test_register_missing_fields(client):
    res = client.post('/api/auth/register', json={
        'username': 'onlyname'
    })
    assert res.status_code == 400


# ==================== LOGIN ====================

def test_login_success(client, student_user):
    # student_user фикстура уже создаёт и логинит, проверим отдельно
    res = client.post('/api/auth/login', json={
        'username': 'student',
        'password': 'student123'
    })
    assert res.status_code == 200
    data = res.get_json()
    assert 'access_token' in data
    assert data['token_type'] == 'Bearer'
    assert data['user']['username'] == 'student'


def test_login_wrong_password(client):
    client.post('/api/auth/register', json={
        'username': 'wrongpass',
        'email': 'wrong@test.com',
        'password': 'correct123',
        'full_name': 'Wrong'
    })
    res = client.post('/api/auth/login', json={
        'username': 'wrongpass',
        'password': 'wrong123'
    })
    assert res.status_code == 401
    assert 'Invalid' in res.get_json()['error']


def test_login_nonexistent_user(client):
    res = client.post('/api/auth/login', json={
        'username': 'nobody',
        'password': 'password123'
    })
    assert res.status_code == 401


def test_login_missing_fields(client):
    res = client.post('/api/auth/login', json={
        'username': 'onlyuser'
    })
    assert res.status_code == 400


# ==================== JWT / AUTH ====================

def test_get_current_user(client, student_user):
    res = client.get('/api/auth/me', headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.status_code == 200
    data = res.get_json()
    assert data['username'] == 'student'
    assert data['role'] == 'student'


def test_get_current_user_no_token(client):
    res = client.get('/api/auth/me')
    assert res.status_code == 401


def test_get_current_user_invalid_token(client):
    res = client.get('/api/auth/me', headers={
        'Authorization': 'Bearer invalidtoken'
    })
    assert res.status_code == 422


# ==================== ROLES / ADMIN ====================

def test_get_all_users_as_admin(client, admin_user):
    res = client.get('/api/users', headers={
        'Authorization': f'Bearer {admin_user}'
    })
    assert res.status_code == 200
    data = res.get_json()
    assert 'users' in data
    assert len(data['users']) >= 1


def test_get_all_users_as_student(client, student_user):
    res = client.get('/api/users', headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.status_code == 403
    assert 'Доступ запрещен' in res.get_json()['error']


def test_get_all_users_no_auth(client):
    res = client.get('/api/users')
    assert res.status_code == 401


# ==================== COURSES ====================

def test_get_courses_public(client):
    res = client.get('/api/courses')
    assert res.status_code == 200
    data = res.get_json()
    assert 'courses' in data
    assert len(data['courses']) == 2


def test_get_course_detail(client):
    res = client.get('/api/courses/1')
    assert res.status_code == 200
    data = res.get_json()
    assert data['title'] == 'Test Course 1'
    assert 'lessons' in data


def test_get_course_not_found(client):
    res = client.get('/api/courses/999')
    assert res.status_code == 404


def test_create_course_as_admin(client, admin_user):
    res = client.post('/api/courses', json={
        'title': 'Admin Course',
        'description': 'Created by admin',
        'level': 'intermediate',
        'duration_hours': 15,
        'price': 25
    }, headers={
        'Authorization': f'Bearer {admin_user}'
    })
    assert res.status_code == 201
    data = res.get_json()
    assert data['course']['title'] == 'Admin Course'


def test_create_course_as_student(client, student_user):
    res = client.post('/api/courses', json={
        'title': 'Student Course'
    }, headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.status_code == 403


def test_create_course_no_auth(client):
    res = client.post('/api/courses', json={
        'title': 'No Auth Course'
    })
    assert res.status_code == 401


def test_create_course_missing_title(client, admin_user):
    res = client.post('/api/courses', json={
        'description': 'No title'
    }, headers={
        'Authorization': f'Bearer {admin_user}'
    })
    assert res.status_code == 400


# ==================== LESSONS ====================

def test_get_lessons(client):
    # Создаём урок
    with app.app_context():
        lesson = Lesson(course_id=1, title='Lesson 1', content='Content', order=1, duration_minutes=30)
        db.session.add(lesson)
        db.session.commit()

    res = client.get('/api/courses/1/lessons')
    assert res.status_code == 200
    data = res.get_json()
    assert len(data) == 1
    assert data[0]['title'] == 'Lesson 1'


def test_create_lesson_as_admin(client, admin_user):
    res = client.post('/api/courses/1/lessons', json={
        'title': 'New Lesson',
        'content': 'Lesson content',
        'duration_minutes': 45
    }, headers={
        'Authorization': f'Bearer {admin_user}'
    })
    assert res.status_code == 201
    assert res.get_json()['lesson']['title'] == 'New Lesson'


def test_create_lesson_as_student(client, student_user):
    res = client.post('/api/courses/1/lessons', json={
        'title': 'Student Lesson'
    }, headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.status_code == 403


# ==================== ENROLLMENTS ====================

def test_create_enrollment(client, student_user):
    res = client.post('/api/enrollments', json={
        'course_id': 1
    }, headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.status_code == 201
    data = res.get_json()
    assert data['enrollment']['course_id'] == 1


def test_create_duplicate_enrollment(client, student_user):
    client.post('/api/enrollments', json={'course_id': 1}, headers={
        'Authorization': f'Bearer {student_user}'
    })
    res = client.post('/api/enrollments', json={'course_id': 1}, headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.status_code == 409
    assert 'Already enrolled' in res.get_json()['error']


def test_create_enrollment_no_auth(client):
    res = client.post('/api/enrollments', json={'course_id': 1})
    assert res.status_code == 401


def test_get_my_enrollments(client, student_user):
    client.post('/api/enrollments', json={'course_id': 1}, headers={
        'Authorization': f'Bearer {student_user}'
    })
    res = client.get('/api/enrollments/my', headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.status_code == 200
    data = res.get_json()
    assert len(data) == 1


def test_update_progress(client, student_user):
    # Создаём запись
    enroll_res = client.post('/api/enrollments', json={'course_id': 1}, headers={
        'Authorization': f'Bearer {student_user}'
    })
    enroll_id = enroll_res.get_json()['enrollment']['id']

    res = client.put(f'/api/enrollments/{enroll_id}/progress', json={
        'progress': 75
    }, headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.status_code == 200
    assert res.get_json()['enrollment']['progress'] == 75


def test_update_progress_to_100_completes(client, student_user):
    enroll_res = client.post('/api/enrollments', json={'course_id': 1}, headers={
        'Authorization': f'Bearer {student_user}'
    })
    enroll_id = enroll_res.get_json()['enrollment']['id']

    res = client.put(f'/api/enrollments/{enroll_id}/progress', json={
        'progress': 100
    }, headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.status_code == 200
    data = res.get_json()['enrollment']
    assert data['progress'] == 100
    assert data['completed'] is True
    assert data['completed_at'] is not None


def test_update_progress_invalid_value(client, student_user):
    enroll_res = client.post('/api/enrollments', json={'course_id': 1}, headers={
        'Authorization': f'Bearer {student_user}'
    })
    enroll_id = enroll_res.get_json()['enrollment']['id']

    res = client.put(f'/api/enrollments/{enroll_id}/progress', json={
        'progress': 'not-a-number'
    }, headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.status_code == 400


# ==================== ANALYTICS ====================

def test_analytics_stats(client):
    res = client.get('/api/analytics/stats')
    assert res.status_code == 200
    data = res.get_json()
    assert 'total_users' in data
    assert 'total_courses' in data
    assert 'avg_progress' in data


def test_courses_popularity(client):
    res = client.get('/api/analytics/courses-popularity')
    assert res.status_code == 200
    data = res.get_json()
    assert isinstance(data, list)
    assert len(data) == 2


# ==================== CODE EXECUTOR ====================

def test_code_execute_authorized(client, student_user):
    res = client.post('/api/code/execute', json={
        'code': 'print(2 + 2)'
    }, headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.status_code == 200
    data = res.get_json()
    assert data['success'] is True
    assert '4' in data['output']


def test_code_execute_no_auth(client):
    res = client.post('/api/code/execute', json={
        'code': 'print("hello")'
    })
    assert res.status_code == 401


def test_code_execute_timeout(client, student_user):
    res = client.post('/api/code/execute', json={
        'code': 'while True: pass'
    }, headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.status_code == 408
    assert 'timed out' in res.get_json()['error']


def test_code_execute_pandas(client, student_user):
    res = client.post('/api/code/execute', json={
        'code': 'import pandas as pd; df = pd.DataFrame({"A": [1,2,3]}); print(df.shape)'
    }, headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.status_code == 200
    data = res.get_json()
    assert data['success'] is True


def test_code_libraries_list(client):
    res = client.get('/api/code/libraries')
    assert res.status_code == 200
    data = res.get_json()
    assert 'data' in data
    assert 'pandas' in data['data']


# ==================== PAGINATION & FILTERS ====================

def test_courses_pagination(client):
    res = client.get('/api/courses?page=1&per_page=1')
    assert res.status_code == 200
    data = res.get_json()
    assert len(data['courses']) == 1
    assert data['total'] == 2


def test_courses_filter_by_level(client):
    res = client.get('/api/courses?level=advanced')
    assert res.status_code == 200
    data = res.get_json()
    assert len(data['courses']) == 1
    assert data['courses'][0]['level'] == 'advanced'


def test_courses_search(client):
    res = client.get('/api/courses?q=Course 1')
    assert res.status_code == 200
    data = res.get_json()
    assert len(data['courses']) == 1
    assert 'Course 1' in data['courses'][0]['title']


# ==================== EDGE CASES ====================

def test_register_invalid_username(client):
    res = client.post('/api/auth/register', json={
        'username': 'ab',  # слишком короткий
        'email': 'shortuser@test.com',
        'password': 'password123',
        'full_name': 'Short'
    })
    assert res.status_code == 400


def test_course_negative_price(client, admin_user):
    res = client.post('/api/courses', json={
        'title': 'Free Course',
        'price': -10
    }, headers={
        'Authorization': f'Bearer {admin_user}'
    })
    assert res.status_code == 201
    # Цена не может быть отрицательной, должна стать 0
    assert res.get_json()['course']['price'] == 0


def test_progress_clamped(client, student_user):
    enroll_res = client.post('/api/enrollments', json={'course_id': 1}, headers={
        'Authorization': f'Bearer {student_user}'
    })
    enroll_id = enroll_res.get_json()['enrollment']['id']

    # Прогресс > 100 должен быть обрезан
    res = client.put(f'/api/enrollments/{enroll_id}/progress', json={
        'progress': 150
    }, headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.get_json()['enrollment']['progress'] == 100

    # Прогресс < 0 должен быть обрезан
    res = client.put(f'/api/enrollments/{enroll_id}/progress', json={
        'progress': -50
    }, headers={
        'Authorization': f'Bearer {student_user}'
    })
    assert res.get_json()['enrollment']['progress'] == 0
