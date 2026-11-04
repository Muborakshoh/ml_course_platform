import axios from 'axios'

const api = axios.create({
  baseURL: '/api'
})

// Добавляем JWT токен к каждому запросу
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

// Обработка 401 (токен истёк)
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token')
      localStorage.removeItem('user')
      window.dispatchEvent(new Event('storage'))
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export default api
