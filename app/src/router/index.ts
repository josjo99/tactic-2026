import { createRouter, createWebHistory } from 'vue-router'
import Project from '@/pages/Project.vue'
import ProjectListing from '@/pages/Dashboard.vue'
import Exercise from '@/pages/Exercise.vue'
import ExerciseReport from '@pages/ExerciseReport.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      redirect: '/dashboard'
    },
    {
      name: 'dashboard',
      path: '/dashboard', 
      component: ProjectListing
    },
    {
      name: 'project', 
      path: '/projects/:id', 
      component: Project 
    },
    { 
      name: 'exercise',
      path: '/exercise/:id', 
      component: Exercise 
    },
    { 
      name: 'exercise-report',
      path: '/exercise-report/:id', 
      component: ExerciseReport 
    }, 
  ]
})

export default router
