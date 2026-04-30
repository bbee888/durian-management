import { createRouter, createWebHistory } from 'vue-router'
import type { RouteRecordRaw } from 'vue-router'

const routes: RouteRecordRaw[] = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue'),
    meta: { title: '登录' }
  },
  {
    path: '/',
    component: () => import('../components/Layout.vue'),
    redirect: '/dashboard',
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('../views/Dashboard.vue'),
        meta: { title: '仪表盘', icon: 'Monitor' }
      },
      {
        path: 'users',
        name: 'UserManagement',
        component: () => import('../views/UserManagement/index.vue'),
        meta: { title: '用户管理', icon: 'User' }
      },
      {
        path: 'admins',
        name: 'AdminManagement',
        component: () => import('../views/AdminManagement/index.vue'),
        meta: { title: '管理员管理', icon: 'UserFilled' }
      },
      {
        path: 'roles',
        name: 'RoleManagement',
        component: () => import('../views/RoleManagement.vue'),
        meta: { title: '角色权限', icon: 'Key' }
      },
      {
        path: 'dicts',
        name: 'DictManagement',
        component: () => import('../views/DictManagement/index.vue'),
        meta: { title: '字典管理', icon: 'Document' }
      },
      {
        path: 'plans',
        name: 'PlanManagement',
        component: () => import('../views/PlanManagement/index.vue'),
        meta: { title: '套餐管理', icon: 'Coin' }
      },
      {
        path: 'messages',
        name: 'MessageManagement',
        component: () => import('../views/MessageManagement/index.vue'),
        meta: { title: '消息管理', icon: 'Bell' }
      },
      {
        path: 'logs',
        name: 'LogManagement',
        component: () => import('../views/LogManagement.vue'),
        meta: { title: '操作日志', icon: 'List' }
      },
      {
        path: 'cost-accounting',
        name: 'CostAccountingManagement',
        component: () => import('../views/CostAccounting/index.vue'),
        meta: { title: '成本核算', icon: 'Calculator' }
      },
      {
        path: 'weight-collection',
        name: 'WeightCollectionManagement',
        component: () => import('../views/WeightCollection/index.vue'),
        meta: { title: '重量采集', icon: 'Scale' }
      },
      {
        path: 'durian-batches',
        name: 'DurianBatchManagement',
        component: () => import('../views/DurianBatchManagement/index.vue'),
        meta: { title: '榴莲批次', icon: 'Box' }
      }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫
router.beforeEach((to, from, next) => {
  if (to.meta?.title) {
    document.title = `${to.meta.title} - 管理后台`
  }

  const token = localStorage.getItem('admin_token')

  // 精确匹配登录页面
  if (to.path === '/login') {
    if (token) {
      // 已登录用户访问登录页，跳转到后台
      next('/dashboard')
    } else {
      // 未登录用户访问登录页，放行
      next()
    }
  } else if (!token) {
    // 其他页面需要登录，未登录则跳转到登录页
    next('/login')
  } else {
    // 已登录用户访问其他页面，放行
    next()
  }
})

export default router
