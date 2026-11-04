<template>
  <div class="dashboard">
    <h1>Дашборд</h1>

    <div v-if="loading" class="loading">Загрузка статистики...</div>

    <template v-else>
      <div class="stats-grid">
        <div class="stat-card">
          <div class="stat-icon">👥</div>
          <div class="stat-number">{{ stats.total_users }}</div>
          <div class="stat-label">Пользователей</div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">📚</div>
          <div class="stat-number">{{ stats.total_courses }}</div>
          <div class="stat-label">Курсов</div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">📝</div>
          <div class="stat-number">{{ stats.total_enrollments }}</div>
          <div class="stat-label">Записей</div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">✅</div>
          <div class="stat-number">{{ stats.completion_rate }}%</div>
          <div class="stat-label">Завершено</div>
        </div>
      </div>

      <div class="card progress-card">
        <h2>Средний прогресс</h2>
        <div class="progress-bar-container">
          <div class="progress-bar" :style="{ width: stats.avg_progress + '%' }"></div>
        </div>
        <p>{{ stats.avg_progress }}% — средний прогресс по всем курсам</p>
      </div>

      <div class="card">
        <h2>Популярность курсов</h2>
        <div v-if="popularity.length === 0" class="empty">Нет данных</div>
        <div v-else class="popularity-list">
          <div
            v-for="course in popularity"
            :key="course.course_id"
            class="popularity-item"
          >
            <span class="course-title">{{ course.title }}</span>
            <div class="enroll-bar">
              <div
                class="enroll-fill"
                :style="{ width: maxEnrollments ? (course.enrollments / maxEnrollments * 100) + '%' : '0%' }"
              ></div>
            </div>
            <span class="enroll-count">{{ course.enrollments }}</span>
          </div>
        </div>
      </div>
    </template>
  </div>
</template>

<script>
import api from '../api.js'

export default {
  name: 'Dashboard',
  data() {
    return {
      stats: {},
      popularity: [],
      loading: true
    }
  },
  computed: {
    maxEnrollments() {
      return Math.max(...this.popularity.map(c => c.enrollments), 1)
    }
  },
  async mounted() {
    try {
      const [statsRes, popRes] = await Promise.all([
        api.get('/api/analytics/stats'),
        api.get('/api/analytics/courses-popularity')
      ])
      this.stats = statsRes.data
      this.popularity = popRes.data
    } catch (e) {
      console.error('Ошибка загрузки дашборда:', e)
    } finally {
      this.loading = false
    }
  }
}
</script>

<style scoped>
.dashboard h1 {
  margin-bottom: 2rem;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 1.5rem;
  margin-bottom: 2rem;
}

.stat-card {
  background: white;
  border-radius: 12px;
  padding: 1.5rem;
  text-align: center;
  box-shadow: 0 2px 8px rgba(0,0,0,0.08);
  transition: transform 0.3s;
}

.stat-card:hover {
  transform: translateY(-5px);
}

.stat-icon {
  font-size: 2.5rem;
  margin-bottom: 0.5rem;
}

.stat-number {
  font-size: 2rem;
  font-weight: bold;
  color: #667eea;
}

.stat-label {
  color: #666;
  margin-top: 0.25rem;
}

.progress-card {
  margin-bottom: 2rem;
}

.progress-card h2 {
  margin-bottom: 1rem;
}

.progress-bar-container {
  width: 100%;
  height: 24px;
  background: #e2e8f0;
  border-radius: 12px;
  overflow: hidden;
  margin-bottom: 0.5rem;
}

.progress-bar {
  height: 100%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 12px;
  transition: width 1s ease;
}

.popularity-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  margin-top: 1rem;
}

.popularity-item {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.course-title {
  min-width: 200px;
  font-weight: 500;
}

.enroll-bar {
  flex: 1;
  height: 20px;
  background: #e2e8f0;
  border-radius: 10px;
  overflow: hidden;
}

.enroll-fill {
  height: 100%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 10px;
  transition: width 1s ease;
}

.enroll-count {
  min-width: 40px;
  text-align: right;
  font-weight: bold;
  color: #667eea;
}

.empty {
  color: #888;
  text-align: center;
  padding: 2rem;
}

.loading {
  text-align: center;
  padding: 3rem;
  font-size: 1.2rem;
}
</style>
