import { createRouter, createWebHistory } from 'vue-router'
import StatisticView from '../views/StatisticView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/statistic',
      name: 'statistic',
      component: StatisticView,
    },
  ],
})

export default router
