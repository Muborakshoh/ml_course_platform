<template>
  <div class="courses-page">
    <h1>Все курсы</h1>

    <div class="filters">
      <input
        v-model="search"
        type="text"
        placeholder="Поиск курсов..."
        class="search-input"
      >
      <select v-model="filterLevel" class="filter-select">
        <option value="">Все уровни</option>
        <option value="beginner">Начинающий</option>
        <option value="intermediate">Средний</option>
        <option value="advanced">Продвинутый</option>
      </select>
    </div>

    <div v-if="loading" class="loading">Загрузка курсов...</div>

    <div v-else-if="error" class="error">{{ error }}</div>

    <div v-else class="grid">
      <div
        v-for="course in filteredCourses"
        :key="course.id"
        class="card course-card"
        @click="$router.push(`/courses/${course.id}`)"
      >
        <div class="course-level" :class="course.level">{{ levelLabel(course.level) }}</div>
        <h3>{{ course.title }}</h3>
        <p>{{ course.description }}</p>
        <div class="course-meta">
          <span>{{ course.duration_hours }} ч</span>
          <span class="price">{{ course.price > 0 ? '$' + course.price : 'есплатно' }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../api.js'

export default {
  name: 'Courses',
  data() {
    return {
      courses: [],
      loading: true,
      error: '',
      search: '',
      filterLevel: ''
    }
  },
  computed: {
    filteredCourses() {
      return this.courses.filter(c => {
        const matchesSearch = c.title.toLowerCase().includes(this.search.toLowerCase())
        const matchesLevel = !this.filterLevel || c.level === this.filterLevel
        return matchesSearch && matchesLevel
      })
    }
  },
  async mounted() {
    try {
      const res = await api.get('/api/courses')
      this.courses = res.data.courses || res.data
    } catch (e) {
      this.error = 'Не удалось загрузить курсы'
    } finally {
      this.loading = false
    }
  },
  methods: {
    levelLabel(level) {
      const map = { beginner: 'Начинающий', intermediate: 'Средний', advanced: 'Продвинутый' }
      return map[level] || level
    }
  }
}
</script>

<style scoped>
.courses-page h1 {
  margin-bottom: 1.5rem;
}

.filters {
  display: flex;
  gap: 1rem;
  margin-bottom: 2rem;
  flex-wrap: wrap;
}

.search-input, .filter-select {
  padding: 0.75rem 1rem;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 1rem;
}

.search-input {
  flex: 1;
  min-width: 250px;
}

.filter-select {
  min-width: 150px;
}

.course-card {
  cursor: pointer;
  transition: transform 0.3s, box-shadow 0.3s;
}

.course-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 25px rgba(0,0,0,0.12);
}

.course-level {
  display: inline-block;
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: bold;
  margin-bottom: 0.75rem;
  text-transform: uppercase;
}

.course-level.beginner { background: #c6f6d5; color: #276749; }
.course-level.intermediate { background: #feebc8; color: #c05621; }
.course-level.advanced { background: #fed7d7; color: #c53030; }

.course-card h3 {
  color: #667eea;
  margin-bottom: 0.5rem;
}

.course-card p {
  color: #666;
  margin-bottom: 1rem;
  line-height: 1.5;
}

.course-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.price {
  font-weight: bold;
  color: #764ba2;
  font-size: 1.1rem;
}

.loading, .error {
  text-align: center;
  padding: 3rem;
  font-size: 1.2rem;
}

.error { color: #c53030; }
</style>
