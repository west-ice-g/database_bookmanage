import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/admin/Login.vue'),
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/reader/Register.vue'),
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
        path: 'books',
        name: 'Books',
        component: () => import('../views/book/BookList.vue'),
        meta: { title: '图书管理', role: 'admin' },
      },
      {
        path: 'readers',
        name: 'Readers',
        component: () => import('../views/reader/ReaderList.vue'),
        meta: { title: '读者管理', role: 'admin' },
      },
      {
        path: 'borrows',
        name: 'Borrows',
        component: () => import('../views/borrow/BorrowList.vue'),
        meta: { title: '借阅记录', role: 'admin' },
      },
      {
        path: 'borrow/new',
        name: 'BorrowNew',
        component: () => import('../views/borrow/BorrowForm.vue'),
        meta: { title: '借书登记', role: 'admin' },
      },
      {
        path: 'my-borrows',
        name: 'MyBorrows',
        component: () => import('../views/reader/MyBorrows.vue'),
        meta: { title: '我的借阅', role: 'reader' },
      },
      {
        path: 'my-profile',
        name: 'MyProfile',
        component: () => import('../views/reader/ReaderProfile.vue'),
        meta: { title: '个人中心', role: 'reader' },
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
  const role = localStorage.getItem('role')

  // 未登录只能访问登录和注册页
  if (to.path !== '/login' && to.path !== '/register' && !token) {
    next('/login')
    return
  }

  // 已登录访问登录/注册页 → 重定向到首页
  if ((to.path === '/login' || to.path === '/register') && token) {
    next('/dashboard')
    return
  }

  // 管理员路由：读者不能访问
  if (to.meta.role === 'admin' && role === 'reader') {
    next('/dashboard')
    return
  }

  // 读者路由：管理员不能访问
  if (to.meta.role === 'reader' && role !== 'reader') {
    next('/dashboard')
    return
  }

  next()
})

export default router
