<template>
  <div class="home">
    <section class="hero">
      <h1>MLOps Academy</h1>
      <p class="subtitle">Платформа для обучения Machine Learning и MLOps</p>
      <router-link to="/courses" class="btn btn-large">Начать обучение</router-link>
    </section>

    <section class="features">
      <h2>Что мы предлагаем</h2>
      <div class="grid">
        <div class="card feature-card">
          <div class="icon">📚</div>
          <h3>Курсы по ML</h3>
          <p>От основ до продвинутых тем: MLOps, Data Science, Deep Learning</p>
        </div>
        <div class="card feature-card">
          <div class="icon">💻</div>
          <h3>Интерактивный терминал</h3>
          <p>Пиши и выполняй Python-код прямо в браузере с pandas и numpy</p>
        </div>
        <div class="card feature-card">
          <div class="icon">📊</div>
          <h3>Аналитика прогресса</h3>
          <p>Отслеживай свой прогресс и завершенные курсы в дашборде</p>
        </div>
      </div>
    </section>

    <section class="stats" v-if="stats">
      <h2>Статистика платформы</h2>
      <div class="grid stats-grid">
        <div class="stat-card">
          <div class="stat-number">{{ stats.total_users }}</div>
          <div class="stat-label">Пользователей</div>
        </div>
        <div class="stat-card">
          <div class="stat-number">{{ stats.total_courses }}</div>
          <div class="stat-label">Курсов</div>
        </div>
        <div class="stat-card">
          <div class="stat-number">{{ stats.total_enrollments }}</div>
          <div class="stat-label">Записей на курсы</div>
        </div>
        <div class="stat-card">
          <div class="stat-number">{{ stats.completion_rate }}%</div>
          <div class="stat-label">Завершено курсов</div>
        </div>
      </div>
    </section>
  </div>
</template>

<script>
import api from '../api.js'

export default {
  name: 'Home',
  data() {
    return {
      stats: null
    }
  },
  async mounted() {
    try {
      const res = await api.get('/api/analytics/stats')
      this.stats = res.data
    } catch (e) {
      console.error('Не удалось загрузить статистику:', e)
    }
  }
}
</script>

<style scoped>
.hero {
  text-align: center;
  padding: 4rem 2rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 16px;
  margin-bottom: 3rem;
}

.hero h1 {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.subtitle {
  font-size: 1.3rem;
  opacity: 0.9;
  margin-bottom: 2rem;
}

.btn-large {
  font-size: 1.2rem;
  padding: 1rem 2.5rem;
}

.features h2, .stats h2 {
  text-align: center;
  margin-bottom: 2rem;
  font-size: 2rem;
}

.feature-card {
  text-align: center;
  padding: 2rem;
  transition: transform 0.3s;
}

.feature-card:hover {
  transform: translateY(-5px);
}

.icon {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.feature-card h3 {
  margin-bottom: 0.5rem;
  color: #667eea;
}

.stats {
  margin-top: 3rem;
}

.stat-card {
  background: white;
  border-radius: 12px;
  padding: 2rem;
  text-align: center;
  box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}

.stat-number {
  font-size: 2.5rem;
  font-weight: bold;
  color: #667eea;
}

.stat-label {
  color: #666;
  margin-top: 0.5rem;
}
</style>
