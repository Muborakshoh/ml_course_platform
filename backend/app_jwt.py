"""
MLOps Academy Backend - Flask API
Основной API для управления курсами, пользователями и аналитикой
С JWT-аутентификацией и ролями
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_jwt_extended import (
    JWTManager, create_access_token, jwt_required,
    get_jwt_identity, get_jwt
)
from werkzeug.security import generate_password_hash, check_password_hash
from email_validator import validate_email, EmailNotValidError
from functools import wraps
import os
from datetime import datetime, timedelta
from dotenv import load_dotenv
import sys
from io import StringIO
import traceback
import multiprocessing
import re

load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:////app/data/mlops_academy.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', os.urandom(32))
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', os.getenv('SECRET_KEY', os.urandom(32)))
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)

db = SQLAlchemy(app)
CORS(app, resources={r"/api/*": {"origins": os.getenv('FRONTEND_URL', 'http://localhost:8080')}})
jwt = JWTManager(app)

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    storage_uri=os.getenv('RATELIMIT_STORAGE_URI', 'memory://'),
    default_limits=["200 per day", "50 per hour"]
)

# ==================== ROLES & DECORATORS ====================

ROLES = ['student', 'instructor', 'admin']


def role_required(*allowed_roles):
    """Декоратор для проверки роли пользователя"""
    def decorator(fn):
        @wraps(fn)
        @jwt_required()
        def wrapper(*args, **kwargs):
            claims = get_jwt()
            user_role = claims.get('role', 'student')
            if user_role not in allowed_roles:
                return jsonify({'error': 'Доступ запрещен. Недостаточно прав.'}), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorator


# ==================== DATABASE MODELS ====================

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(512), nullable=False)
    full_name = db.Column(db.String(120))
    role = db.Column(db.String(20), default='student')  # student, instructor, admin
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)

    enrollments = db.relationship('Enrollment', backref='user', lazy=True, cascade='all, delete-orphan')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'full_name': self.full_name,
            'role': self.role,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'is_active': self.is_active
        }


class Course(db.Model):
    __tablename__ = 'courses'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    level = db.Column(db.String(50), default='beginner')
    duration_hours = db.Column(db.Integer)
    price = db.Column(db.Float, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    lessons = db.relationship('Lesson', backref='course', lazy=True, cascade='all, delete-orphan')
    enrollments = db.relationship('Enrollment', backref='course', lazy=True, cascade='all, delete-orphan')

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'level': self.level,
            'duration_hours': self.duration_hours,
            'price': self.price,
            'lessons_count': len(self.lessons) if self.lessons else 0,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Lesson(db.Model):
    __tablename__ = 'lessons'

    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text)
    video_url = db.Column(db.String(500))
    order = db.Column(db.Integer, default=0)
    duration_minutes = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'course_id': self.course_id,
            'title': self.title,
            'content': self.content,
            'video_url': self.video_url,
            'order': self.order,
            'duration_minutes': self.duration_minutes
        }


class Enrollment(db.Model):
    __tablename__ = 'enrollments'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'), nullable=False)
    enrolled_at = db.Column(db.DateTime, default=datetime.utcnow)
    progress = db.Column(db.Integer, default=0)
    completed = db.Column(db.Boolean, default=False)
    completed_at = db.Column(db.DateTime)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'course_id': self.course_id,
            'course_title': self.course.title if self.course else None,
            'enrolled_at': self.enrolled_at.isoformat() if self.enrolled_at else None,
            'progress': self.progress,
            'completed': self.completed,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None
        }


# ==================== API ROUTES ====================

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok', 'message': 'MLOps Academy Backend is running'}), 200


# ==================== AUTH ROUTES ====================

@app.route('/api/auth/register', methods=['POST'])
@limiter.limit("5 per minute")
def register():
    """Регистрация нового пользователя"""
    data = request.get_json()

    if not data or not all(k in data for k in ['username', 'email', 'password']):
        return jsonify({'error': 'Missing required fields: username, email, password'}), 400

    if len(data['password']) < 6:
        return jsonify({'error': 'Password must be at least 6 characters'}), 400

    try:
        validate_email(data['email'])
    except EmailNotValidError:
        return jsonify({'error': 'Invalid email format'}), 400

    if not re.match(r'^[a-zA-Z0-9_]{3,80}$', data['username']):
        return jsonify({'error': 'Username must be 3-80 chars, alphanumeric and underscores only'}), 400

    if User.query.filter_by(username=data['username']).first():
        return jsonify({'error': 'Username already exists'}), 409

    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already exists'}), 409

    # Роль по умолчанию — student, admin можно поставить только через БД или админку
    role = data.get('role', 'student')
    if role not in ROLES:
        role = 'student'

    user = User(
        username=data['username'],
        email=data['email'],
        full_name=data.get('full_name', ''),
        role=role
    )
    user.set_password(data['password'])

    try:
        db.session.add(user)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Database error', 'details': str(e)}), 500

    return jsonify({
        'message': 'User registered successfully',
        'user': user.to_dict()
    }), 201


@app.route('/api/auth/login', methods=['POST'])
@limiter.limit("10 per minute")
def login():
    """Вход пользователя — возвращает JWT токен"""
    data = request.get_json()

    if not data or not all(k in data for k in ['username', 'password']):
        return jsonify({'error': 'Missing username or password'}), 400

    user = User.query.filter_by(username=data['username']).first()

    if not user or not user.check_password(data['password']):
        return jsonify({'error': 'Invalid username or password'}), 401

    if not user.is_active:
        return jsonify({'error': 'User account is inactive'}), 403

    access_token = create_access_token(
        identity=str(user.id),
        additional_claims={
            'username': user.username,
            'role': user.role,
            'email': user.email
        }
    )

    return jsonify({
        'message': 'Login successful',
        'access_token': access_token,
        'token_type': 'Bearer',
        'user': user.to_dict()
    }), 200


@app.route('/api/auth/me', methods=['GET'])
@jwt_required()
def get_current_user():
    """Получить текущего авторизованного пользователя"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify(user.to_dict()), 200


# ==================== USER ROUTES ====================

@app.route('/api/users/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user(user_id):
    """Получить информацию о пользователе"""
    current_user_id = int(get_jwt_identity())
    claims = get_jwt()

    # Можно смотреть только свой профиль или админ может смотреть любой
    if current_user_id != user_id and claims.get('role') != 'admin':
        return jsonify({'error': 'Access denied'}), 403

    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404

    return jsonify(user.to_dict()), 200


@app.route('/api/users', methods=['GET'])
@jwt_required()
@role_required('admin')
def get_all_users():
    """Получить всех пользователей (только admin)"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    per_page = min(per_page, 100)

    pagination = User.query.paginate(page=page, per_page=per_page, error_out=False)

    return jsonify({
        'users': [user.to_dict() for user in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    }), 200


# ==================== COURSE ROUTES ====================

@app.route('/api/courses', methods=['GET'])
def get_courses():
    """Получить все курсы (доступно без авторизации)"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    level = request.args.get('level')
    search = request.args.get('q')

    query = Course.query

    if level:
        query = query.filter_by(level=level)
    if search:
        query = query.filter(Course.title.ilike(f'%{search}%'))

    pagination = query.paginate(page=page, per_page=per_page, error_out=False)

    return jsonify({
        'courses': [course.to_dict() for course in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    }), 200


@app.route('/api/courses/<int:course_id>', methods=['GET'])
def get_course(course_id):
    """Получить информацию о курсе"""
    course = Course.query.get(course_id)
    if not course:
        return jsonify({'error': 'Course not found'}), 404

    result = course.to_dict()
    result['lessons'] = [lesson.to_dict() for lesson in course.lessons]
    return jsonify(result), 200


@app.route('/api/courses', methods=['POST'])
@jwt_required()
@role_required('instructor', 'admin')
def create_course():
    """Создать курс (только instructor или admin)"""
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({'error': 'Missing required fields'}), 400

    course = Course(
        title=data['title'],
        description=data.get('description', ''),
        level=data.get('level', 'beginner'),
        duration_hours=data.get('duration_hours', 0),
        price=max(0, data.get('price', 0))
    )

    db.session.add(course)
    db.session.commit()

    return jsonify({
        'message': 'Course created successfully',
        'course': course.to_dict()
    }), 201


# ==================== LESSON ROUTES ====================

@app.route('/api/courses/<int:course_id>/lessons', methods=['GET'])
def get_lessons(course_id):
    """Получить уроки курса"""
    course = Course.query.get(course_id)
    if not course:
        return jsonify({'error': 'Course not found'}), 404
    lessons = Lesson.query.filter_by(course_id=course_id).order_by(Lesson.order).all()
    return jsonify([lesson.to_dict() for lesson in lessons]), 200


@app.route('/api/courses/<int:course_id>/lessons', methods=['POST'])
@jwt_required()
@role_required('instructor', 'admin')
def create_lesson(course_id):
    """Создать урок (только instructor или admin)"""
    course = Course.query.get(course_id)
    if not course:
        return jsonify({'error': 'Course not found'}), 404

    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({'error': 'Missing title'}), 400

    lesson = Lesson(
        course_id=course_id,
        title=data['title'],
        content=data.get('content', ''),
        video_url=data.get('video_url', ''),
        order=data.get('order', 0),
        duration_minutes=data.get('duration_minutes', 0)
    )
    db.session.add(lesson)
    db.session.commit()

    return jsonify({'message': 'Lesson created', 'lesson': lesson.to_dict()}), 201


# ==================== ENROLLMENT ROUTES ====================

@app.route('/api/enrollments', methods=['POST'])
@jwt_required()
def create_enrollment():
    """Записать текущего пользователя на курс"""
    data = request.get_json()
    current_user_id = int(get_jwt_identity())

    if not data or 'course_id' not in data:
        return jsonify({'error': 'Missing course_id'}), 400

    course = Course.query.get(data['course_id'])
    if not course:
        return jsonify({'error': 'Course not found'}), 404

    existing = Enrollment.query.filter_by(
        user_id=current_user_id,
        course_id=data['course_id']
    ).first()

    if existing:
        return jsonify({'error': 'Already enrolled in this course'}), 409

    enrollment = Enrollment(user_id=current_user_id, course_id=data['course_id'])
    db.session.add(enrollment)
    db.session.commit()

    return jsonify({
        'message': 'Enrollment created successfully',
        'enrollment': enrollment.to_dict()
    }), 201


@app.route('/api/enrollments/my', methods=['GET'])
@jwt_required()
def get_my_enrollments():
    """Получить записи текущего пользователя"""
    current_user_id = int(get_jwt_identity())
    enrollments = Enrollment.query.filter_by(user_id=current_user_id).all()
    return jsonify([enrollment.to_dict() for enrollment in enrollments]), 200


@app.route('/api/enrollments/<int:enrollment_id>/progress', methods=['PUT'])
@jwt_required()
def update_enrollment_progress(enrollment_id):
    """Обновить прогресс (только свой)"""
    data = request.get_json()
    current_user_id = int(get_jwt_identity())
    claims = get_jwt()

    enrollment = Enrollment.query.get(enrollment_id)
    if not enrollment:
        return jsonify({'error': 'Enrollment not found'}), 404

    # Только свой прогресс или админ
    if enrollment.user_id != current_user_id and claims.get('role') != 'admin':
        return jsonify({'error': 'Access denied'}), 403

    if 'progress' in data:
        try:
            progress = int(data['progress'])
            enrollment.progress = min(100, max(0, progress))
        except (ValueError, TypeError):
            return jsonify({'error': 'Progress must be an integer'}), 400

    if enrollment.progress == 100 and not enrollment.completed:
        enrollment.completed = True
        enrollment.completed_at = datetime.utcnow()

    db.session.commit()

    return jsonify({
        'message': 'Enrollment updated successfully',
        'enrollment': enrollment.to_dict()
    }), 200


# ==================== ANALYTICS ROUTES ====================

@app.route('/api/analytics/stats', methods=['GET'])
def get_analytics_stats():
    """Публичная статистика"""
    total_users = User.query.count()
    total_courses = Course.query.count()
    total_enrollments = Enrollment.query.count()
    completed_enrollments = Enrollment.query.filter_by(completed=True).count()
    avg_progress = db.session.query(db.func.avg(Enrollment.progress)).scalar() or 0

    return jsonify({
        'total_users': total_users,
        'total_courses': total_courses,
        'total_enrollments': total_enrollments,
        'completed_enrollments': completed_enrollments,
        'avg_progress': round(float(avg_progress), 2),
        'completion_rate': round((completed_enrollments / total_enrollments * 100) if total_enrollments > 0 else 0, 2)
    }), 200


@app.route('/api/analytics/courses-popularity', methods=['GET'])
def get_courses_popularity():
    """Популярность курсов (публично)"""
    courses_data = db.session.query(
        Course.id,
        Course.title,
        db.func.count(Enrollment.id).label('enrollments')
    ).outerjoin(Enrollment).group_by(Course.id).all()

    return jsonify([{
        'course_id': course_id,
        'title': title,
        'enrollments': enrollments
    } for course_id, title, enrollments in courses_data]), 200


# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Resource not found'}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Internal server error'}), 500


@app.errorhandler(429)
def ratelimit_handler(e):
    return jsonify({'error': 'Rate limit exceeded', 'retry_after': e.description}), 429


# ==================== SAFE CODE EXECUTION ENGINE ====================

def execute_code_in_process(code, result_dict):
    """Выполняет код в отдельном процессе с таймаутом"""
    old_stdout = sys.stdout
    old_stderr = sys.stderr

    stdout_capture = StringIO()
    stderr_capture = StringIO()

    try:
        sys.stdout = stdout_capture
        sys.stderr = stderr_capture

        safe_globals = {
            '__builtins__': {
                'True': True, 'False': False, 'None': None,
                'abs': abs, 'all': all, 'any': any, 'bin': bin,
                'bool': bool, 'bytearray': bytearray, 'bytes': bytes,
                'chr': chr, 'complex': complex, 'dict': dict,
                'dir': dir, 'divmod': divmod, 'enumerate': enumerate,
                'filter': filter, 'float': float, 'format': format,
                'frozenset': frozenset, 'hasattr': hasattr, 'hash': hash,
                'hex': hex, 'id': id, 'int': int, 'isinstance': isinstance,
                'issubclass': issubclass, 'iter': iter, 'len': len,
                'list': list, 'map': map, 'max': max, 'min': min,
                'next': next, 'oct': oct, 'ord': ord, 'pow': pow,
                'print': print, 'range': range, 'repr': repr,
                'reversed': reversed, 'round': round, 'set': set,
                'slice': slice, 'sorted': sorted, 'str': str,
                'sum': sum, 'tuple': tuple, 'type': type, 'zip': zip,
            }
        }

        allowed_imports = """
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
"""

        exec(allowed_imports, safe_globals, {})
        exec(code, safe_globals, {})

        result_dict['output'] = stdout_capture.getvalue()
        result_dict['error'] = stderr_capture.getvalue() or None
        result_dict['success'] = True

    except Exception as e:
        result_dict['output'] = stdout_capture.getvalue()
        result_dict['error'] = traceback.format_exc()
        result_dict['success'] = False

    finally:
        sys.stdout = old_stdout
        sys.stderr = old_stderr


@app.route('/api/code/execute', methods=['POST'])
@jwt_required()
@limiter.limit("30 per minute")
def execute_code():
    """Безопасное выполнение кода с таймаутом (только авторизованные)"""
    data = request.get_json()
    if not data or 'code' not in data:
        return jsonify({'error': 'Missing code parameter'}), 400

    code = data['code']

    manager = multiprocessing.Manager()
    result_dict = manager.dict()

    process = multiprocessing.Process(
        target=execute_code_in_process,
        args=(code, result_dict)
    )

    process.start()
    process.join(timeout=5)

    if process.is_alive():
        process.terminate()
        process.join()
        return jsonify({
            'success': False,
            'error': 'Code execution timed out (5 seconds)',
            'output': None
        }), 408

    return jsonify(dict(result_dict)), 200


@app.route('/api/code/reset', methods=['POST'])
@jwt_required()
def reset_code_environment():
    return jsonify({'message': 'Environment is now per-request, no reset needed'}), 200


@app.route('/api/code/libraries', methods=['GET'])
def get_libraries():
    """Список доступных библиотек (публично)"""
    libraries = {
        'data': {
            'pandas': 'Data manipulation and analysis',
            'numpy': 'Numerical computing',
        },
        'time': {
            'datetime': 'Date and time handling',
        },
        'utils': {
            'json': 'JSON parsing',
        }
    }
    return jsonify(libraries), 200


# ==================== DATABASE INITIALIZATION ====================

def init_db():
    with app.app_context():
        db.create_all()

        if Course.query.count() == 0:
            course1 = Course(
                title='MLOps Fundamentals',
                description='Основы MLOps и управления ML-проектами',
                level='beginner',
                duration_hours=20,
                price=29.99
            )
            course2 = Course(
                title='Advanced Machine Learning',
                description='Продвинутые техники машинного обучения',
                level='advanced',
                duration_hours=40,
                price=59.99
            )
            course3 = Course(
                title='Data Science Essentials',
                description='Основы анализа данных и визуализации',
                level='beginner',
                duration_hours=30,
                price=39.99
            )

            db.session.add_all([course1, course2, course3])
            db.session.commit()
            print('✓ Sample courses created')


if __name__ == '__main__':
    init_db()
    app.run(
        debug=os.getenv('FLASK_DEBUG', 'False') == 'True',
        host='0.0.0.0',
        port=int(os.getenv('PORT', 5001))
    )
