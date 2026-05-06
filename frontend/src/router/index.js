import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/admin/Login.vue'),
  },
  {
    path: '/',
    component: () => import('../views/Layout.vue'),
    redirect: '/dashboard',
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('../views/Dashboard.vue'),
        meta: { title: '首页' },
      },
      {
        path: 'readers',
        name: 'Readers',
        component: () => import('../views/reader/ReaderList.vue'),
        meta: { title: '读者管理' },
      },
      {
        path: 'books',
        name: 'Books',
        component: () => import('../views/book/BookList.vue'),
        meta: { title: '图书管理' },
      },
      {
        path: 'borrows',
        name: 'Borrows',
        component: () => import('../views/borrow/BorrowList.vue'),
        meta: { title: '借阅管理' },
      },
      {
        path: 'borrow/new',
        name: 'BorrowNew',
        component: () => import('../views/borrow/BorrowForm.vue'),
        meta: { title: '借书' },
      },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  if (to.path !== '/login' && !token) {
    next('/login')
  } else if (to.path === '/login' && token) {
    next('/dashboard')
  } else {
    next()
  }
})

export default router
