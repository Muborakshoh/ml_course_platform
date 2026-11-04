"""
MLOps Academy Frontend-Backend Integration Helper
Вспомогательный файл для интеграции фронтенда с бекенд API
"""

class APIClient:
    """Класс для работы с API"""
    
    def __init__(self, base_url='http://localhost:5001/api'):
        self.base_url = base_url
        self.user_id = None
        self.token = None
    
    # ==================== USER METHODS ====================
    
    async def register(self, username, email, password, full_name):
        """Регистрация пользователя"""
        endpoint = f'{self.base_url}/users/register'
        payload = {
            'username': username,
            'email': email,
            'password': password,
            'full_name': full_name
        }
        return await self._post(endpoint, payload)
    
    async def login(self, username, password):
        """Вход пользователя"""
        endpoint = f'{self.base_url}/users/login'
        payload = {'username': username, 'password': password}
        response = await self._post(endpoint, payload)
        if response and 'user' in response:
            self.user_id = response['user']['id']
        return response
    
    async def get_user(self, user_id):
        """Получить информацию о пользователе"""
        endpoint = f'{self.base_url}/users/{user_id}'
        return await self._get(endpoint)
    
    # ==================== COURSE METHODS ====================
    
    async def get_courses(self):
        """Получить все курсы"""
        endpoint = f'{self.base_url}/courses'
        return await self._get(endpoint)
    
    async def get_course(self, course_id):
        """Получить информацию о курсе"""
        endpoint = f'{self.base_url}/courses/{course_id}'
        return await self._get(endpoint)
    
    async def create_course(self, title, description, level='beginner', duration_hours=0, price=0):
        """Создать новый курс"""
        endpoint = f'{self.base_url}/courses'
        payload = {
            'title': title,
            'description': description,
            'level': level,
            'duration_hours': duration_hours,
            'price': price
        }
        return await self._post(endpoint, payload)
    
    # ==================== ENROLLMENT METHODS ====================
    
    async def enroll_course(self, user_id, course_id):
        """Записать пользователя на курс"""
        endpoint = f'{self.base_url}/enrollments'
        payload = {'user_id': user_id, 'course_id': course_id}
        return await self._post(endpoint, payload)
    
    async def get_user_enrollments(self, user_id):
        """Получить курсы пользователя"""
        endpoint = f'{self.base_url}/enrollments/{user_id}'
        return await self._get(endpoint)
    
    async def update_progress(self, enrollment_id, progress):
        """Обновить прогресс в курсе"""
        endpoint = f'{self.base_url}/enrollments/{enrollment_id}/progress'
        payload = {'progress': progress}
        return await self._put(endpoint, payload)
    
    # ==================== ANALYTICS METHODS ====================
    
    async def get_stats(self):
        """Получить статистику"""
        endpoint = f'{self.base_url}/analytics/stats'
        return await self._get(endpoint)
    
    async def get_courses_popularity(self):
        """Получить популярность курсов"""
        endpoint = f'{self.base_url}/analytics/courses-popularity'
        return await self._get(endpoint)
    
    async def get_users_by_date(self):
        """Получить регистрации по датам"""
        endpoint = f'{self.base_url}/analytics/users-by-date'
        return await self._get(endpoint)
    
    # ==================== HTTP METHODS ====================
    
    async def _get(self, url):
        """GET запрос"""
        try:
            response = await fetch(url)
            if response.ok:
                return await response.json()
            else:
                return {'error': f'HTTP {response.status}'}
        except Exception as e:
            return {'error': str(e)}
    
    async def _post(self, url, data):
        """POST запрос"""
        try:
            response = await fetch(url, {
                'method': 'POST',
                'headers': {'Content-Type': 'application/json'},
                'body': JSON.stringify(data)
            })
            if response.ok:
                return await response.json()
            else:
                return {'error': f'HTTP {response.status}'}
        except Exception as e:
            return {'error': str(e)}
    
    async def _put(self, url, data):
        """PUT запрос"""
        try:
            response = await fetch(url, {
                'method': 'PUT',
                'headers': {'Content-Type': 'application/json'},
                'body': JSON.stringify(data)
            })
            if response.ok:
                return await response.json()
            else:
                return {'error': f'HTTP {response.status}'}
        except Exception as e:
            return {'error': str(e)}
