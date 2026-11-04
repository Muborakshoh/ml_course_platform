<template>
  <div class="course-detail">
    <button class="btn-back" @click="$router.push('/courses')">Назад к курсам</button>

    <div v-if="loading" class="loading">Загрузка...</div>
    <div v-else-if="error" class="error">{{ error }}</div>

    <template v-else-if="course">
      <div class="card course-header">
        <div class="course-level" :class="course.level">{{ levelLabel(course.level) }}</div>
        <h1>{{ course.title }}</h1>
        <p class="description">{{ course.description }}</p>
        <div class="course-stats">
          <span>{{ course.duration_hours }} часов</span>
          <span class="price">{{ course.price > 0 ? '$' + course.price : 'Бесплатно' }}</span>
          <span>{{ course.lessons_count || 0 }} уроков</span>
        </div>
        <button class="btn btn-enroll" @click="enroll" :disabled="enrolled">
          {{ enrolled ? 'Вы записаны' : 'Записаться на курс' }}
        </button>
      </div>

      <h2>Содержание курса</h2>
      <div v-if="lessons.length === 0" class="card">
        <p>Уроки пока не добавлены.</p>
      </div>
      <div v-else class="lessons-list">
        <div
          v-for="(lesson, index) in lessons"
          :key="lesson.id"
          class="card lesson-card"
        >
          <div class="lesson-number">{{ index + 1 }}</div>
          <div class="lesson-info">
            <h3>{{ lesson.title }}</h3>
            <p v-if="lesson.duration_minutes">{{ lesson.duration_minutes }} мин</p>
          </div>
        </div>
      </div>
    </template>
  </div>
</template>

<script>
import api from '../api.js'

export default {
  name: 'CourseDetail',
  data() {
    return {
      course: null,
      lessons: [],
      loading: true,
      error: '',
      enrolled: false
    }
  },
  async mounted() {
    const courseId = this.$route.params.id
    try {
      const res = await api.get(`/api/courses/${courseId}`)
      this.course = res.data
      this.lessons = res.data.lessons || []
    } catch (e) {
      this.error = 'Курс не найден'
    } finally {
      this.loading = false
    }
  },
  methods: {
    levelLabel(level) {
      const map = { beginner: 'Начинающий', intermediate: 'Средний', advanced: 'Продвинутый' }
      return map[level] || level
    },
    async enroll() {
      const user = JSON.parse(localStorage.getItem('user') || '{}')
      if (!user.id) {
        this.$router.push('/login')
        return
      }
      try {
        await api.post('/api/enrollments', {
          user_id: user.id,
          course_id: this.course.id
        })
        this.enrolled = true
      } catch (e) {
        alert(e.response?.data?.error || 'Ошибка записи')
      }
    }
  }
}
</script>

<style scoped>
.course-detail {
  max-width: 800px;
}

.btn-back {
  background: none;
  border: none;
  color: #667eea;
  font-size: 1rem;
  cursor: pointer;
  margin-bottom: 1rem;
}

.course-header {
  margin-bottom: 2rem;
}

.course-header h1 {
  color: #333;
  margin: 0.5rem 0 1rem;
}

.description {
  color: #666;
  line-height: 1.6;
  margin-bottom: 1.5rem;
}

.course-stats {
  display: flex;
  gap: 2rem;
  margin-bottom: 1.5rem;
  flex-wrap: wrap;
}

.course-stats span {
  color: #555;
}

.price {
  font-weight: bold;
  color: #764ba2;
  font-size: 1.2rem;
}

.btn-enroll {
  font-size: 1.1rem;
  padding: 0.75rem 2rem;
}

.btn-enroll:disabled {
  background: #48bb78;
  cursor: default;
}

.course-level {
  display: inline-block;
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: bold;
  text-transform: uppercase;
}

.course-level.beginner { background: #c6f6d5; color: #276749; }
.course-level.intermediate { background: #feebc8; color: #c05621; }
.course-level.advanced { background: #fed7d7; color: #c53030; }

.lessons-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.lesson-card {
  display: flex;
  align-items: center;
  gap: 1rem;
  transition: transform 0.2s;
}

.lesson-card:hover {
  transform: translateX(5px);
}

.lesson-number {
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  flex-shrink: 0;
}

.lesson-info h3 {
  color: #333;
  font-size: 1.1rem;
}

.lesson-info p {
  color: #888;
  font-size: 0.9rem;
  margin-top: 0.25rem;
}

.loading, .error {
  text-align: center;
  padding: 3rem;
}
</style>
