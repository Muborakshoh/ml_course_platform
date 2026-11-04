<template>
  <div class="login-page">
    <div class="login-card">
      <h2>Вход в аккаунт</h2>

      <div class="tabs">
        <button
          :class="['tab-btn', { active: mode === 'login' }]"
          @click="mode = 'login'; error = ''; success = ''"
        >
          Вход
        </button>
        <button
          :class="['tab-btn', { active: mode === 'register' }]"
          @click="mode = 'register'; error = ''; success = ''"
        >
          Регистрация
        </button>
      </div>

      <form @submit.prevent="handleSubmit">
        <div class="form-group">
          <label>Имя пользователя</label>
          <input v-model="form.username" type="text" required placeholder="username">
        </div>

        <div class="form-group" v-if="mode === 'register'">
          <label>Email</label>
          <input v-model="form.email" type="email" required placeholder="email@example.com">
        </div>

        <div class="form-group" v-if="mode === 'register'">
          <label>Полное имя</label>
          <input v-model="form.full_name" type="text" required placeholder="Иван Иванов">
        </div>

        <div class="form-group">
          <label>Пароль</label>
          <input v-model="form.password" type="password" required placeholder="******">
        </div>

        <div class="error" v-if="error">{{ error }}</div>
        <div class="success" v-if="success">{{ success }}</div>

        <button type="submit" class="btn btn-full" :disabled="loading">
          {{ loading ? 'Загрузка...' : (mode === 'login' ? 'Войти' : 'Зарегистрироваться') }}
        </button>
      </form>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'Login',
  data() {
    return {
      mode: 'login',
      loading: false,
      error: '',
      success: '',
      form: {
        username: '',
        email: '',
        password: '',
        full_name: ''
      }
    }
  },
  methods: {
    async handleSubmit() {
      this.error = ''
      this.success = ''
      this.loading = true

      try {
        if (this.mode === 'login') {
          const res = await axios.post('/api/auth/login', {
            username: this.form.username,
            password: this.form.password
          })
          // СОХРАНЯЕМ JWT ТОКЕН
          localStorage.setItem('access_token', res.data.access_token)
          localStorage.setItem('user', JSON.stringify(res.data.user))
          this.success = 'Успешный вход! Перенаправление...'
          setTimeout(() => {
            this.$router.push('/')
            window.dispatchEvent(new Event('storage'))
          }, 1500)
        } else {
          await axios.post('/api/auth/register', this.form)
          this.success = 'Регистрация успешна! Теперь войдите.'
          this.mode = 'login'
          this.form.password = ''
        }
      } catch (e) {
        this.error = e.response?.data?.error || 'Ошибка сервера'
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

<style scoped>
.login-page {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 70vh;
}

.login-card {
  background: white;
  border-radius: 16px;
  padding: 2.5rem;
  width: 100%;
  max-width: 420px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.1);
}

.login-card h2 {
  text-align: center;
  margin-bottom: 1.5rem;
  color: #333;
}

.tabs {
  display: flex;
  margin-bottom: 1.5rem;
  border-radius: 8px;
  overflow: hidden;
  background: #f0f0f0;
}

.tab-btn {
  flex: 1;
  padding: 0.75rem;
  border: none;
  background: transparent;
  cursor: pointer;
  font-size: 1rem;
  transition: background 0.3s;
}

.tab-btn.active {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.form-group {
  margin-bottom: 1rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.4rem;
  font-weight: 500;
  color: #555;
}

.form-group input {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 1rem;
  transition: border-color 0.3s;
}

.form-group input:focus {
  outline: none;
  border-color: #667eea;
}

.btn-full {
  width: 100%;
  margin-top: 1rem;
}

.error {
  color: #e53e3e;
  background: #fed7d7;
  padding: 0.75rem;
  border-radius: 8px;
  margin-top: 1rem;
}

.success {
  color: #276749;
  background: #c6f6d5;
  padding: 0.75rem;
  border-radius: 8px;
  margin-top: 1rem;
}
</style>
