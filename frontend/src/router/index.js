import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'
import Login from '../views/Login.vue'
import Courses from '../views/Courses.vue'
import CourseDetail from '../views/CourseDetail.vue'
import Dashboard from '../views/Dashboard.vue'
import Terminal from '../views/Terminal.vue'

const routes = [
  { path: '/', name: 'Home', component: Home },
  { path: '/login', name: 'Login', component: Login },
  { path: '/courses', name: 'Courses', component: Courses },
  { path: '/courses/:id', name: 'CourseDetail', component: CourseDetail },
  { path: '/dashboard', name: 'Dashboard', component: Dashboard },
  { path: '/terminal', name: 'Terminal', component: Terminal }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
