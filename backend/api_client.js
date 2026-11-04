/**
 * MLOps Academy API Client - JavaScript/TypeScript версия
 * Используйте этот файл в фронтенде для интеграции с бекенд API
 */

class MLOpsAPIClient {
  constructor(baseUrl = 'http://localhost:5001/api') {
    this.baseUrl = baseUrl;
    this.userId = null;
    this.token = null;
  }

  // ==================== USER METHODS ====================

  async register(username, email, password, fullName) {
    return this.post('/users/register', {
      username,
      email,
      password,
      full_name: fullName
    });
  }

  async login(username, password) {
    const response = await this.post('/users/login', { username, password });
    if (response && response.user) {
      this.userId = response.user.id;
    }
    return response;
  }

  async getUser(userId) {
    return this.get(`/users/${userId}`);
  }

  // ==================== COURSE METHODS ====================

  async getCourses() {
    return this.get('/courses');
  }

  async getCourse(courseId) {
    return this.get(`/courses/${courseId}`);
  }

  async createCourse(title, description, level = 'beginner', durationHours = 0, price = 0) {
    return this.post('/courses', {
      title,
      description,
      level,
      duration_hours: durationHours,
      price
    });
  }

  // ==================== ENROLLMENT METHODS ====================

  async enrollCourse(userId, courseId) {
    return this.post('/enrollments', {
      user_id: userId,
      course_id: courseId
    });
  }

  async getUserEnrollments(userId) {
    return this.get(`/enrollments/${userId}`);
  }

  async updateProgress(enrollmentId, progress) {
    return this.put(`/enrollments/${enrollmentId}/progress`, { progress });
  }

  // ==================== ANALYTICS METHODS ====================

  async getStats() {
    return this.get('/analytics/stats');
  }

  async getCoursesPopularity() {
    return this.get('/analytics/courses-popularity');
  }

  async getUsersByDate() {
    return this.get('/analytics/users-by-date');
  }

  // ==================== HTTP METHODS ====================

  async get(endpoint) {
    return this.fetch(endpoint, { method: 'GET' });
  }

  async post(endpoint, data) {
    return this.fetch(endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data)
    });
  }

  async put(endpoint, data) {
    return this.fetch(endpoint, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data)
    });
  }

  async fetch(endpoint, options = {}) {
    const url = this.baseUrl + endpoint;
    try {
      const response = await fetch(url, options);
      
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}: ${response.statusText}`);
      }
      
      return await response.json();
    } catch (error) {
      console.error(`API Error [${endpoint}]:`, error);
      return { error: error.message };
    }
  }
}

// Пример использования в HTML
/*
<script src="api_client.js"></script>
<script>
  const api = new MLOpsAPIClient();

  // Регистрация
  async function handleRegister() {
    const result = await api.register('john', 'john@example.com', 'password', 'John Doe');
    console.log(result);
  }

  // Получить курсы
  async function loadCourses() {
    const courses = await api.getCourses();
    console.log(courses);
  }

  // Логин
  async function handleLogin() {
    const result = await api.login('john', 'password');
    if (result.user) {
      console.log('Успешный вход:', result.user);
    }
  }
</script>
*/
