import { createRouter, createWebHistory } from 'vue-router';
import type { RouteRecordRaw } from 'vue-router';

// 页面组件
const Index = () => import('../views/Index/index.vue');
const Dashboard = () => import('../views/Dashboard/index.vue');
const DataManagement = () => import('../views/DataManagement/index.vue');
const BatchManagement = () => import('../views/BatchManagement/index.vue');
const StartSorting = () => import('../views/StartSorting/index.vue');
const MessageCenter = () => import('../views/MessageCenter/index.vue');
const Profile = () => import('../views/profile/index.vue');
const Login = () => import('../views/Login/index.vue');
const Register = () => import('../views/Register/index.vue');
const CostAccounting = () => import('../views/CostAccounting/index.vue');
const Collection = () => import('../views/Collection/index.vue');

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    name: 'Index',
    component: Index,
    meta: {
      title: '首页',
      icon: 'Home',
      hidden: true,
      public: true
    },
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: Dashboard,
    meta: {
      title: '仪表盘',
      icon: 'Grid',
    },
  },
  {
    path: '/batch-management',
    name: 'BatchManagement',
    component: BatchManagement,
    meta: {
      title: '批次管理',
      icon: 'Crop',
    },
  },
  {
    path: '/data-management',
    name: 'DataManagement',
    component: DataManagement,
    meta: {
      title: '榴莲管理',
      icon: 'Pear',
    },
  },

  {
    path: '/start-sorting',
    name: 'StartSorting',
    component: StartSorting,
    meta: {
      title: '装箱',
      icon: 'TakeawayBox',
    },
  },
  {
    path: '/cost-accounting',
    name: 'CostAccounting',
    component: CostAccounting,
    meta: {
      title: '成本核算',
      icon: 'Money',
      public: true
    },
  },
  {
    path: '/collection',
    name: 'Collection',
    component: Collection,
    meta: {
      title: '重量采集',
      icon: 'Scale',
      public: true
    },
  },
  {
    path: '/message-center',
    name: 'MessageCenter',
    component: MessageCenter,
    meta: {
      title: '消息中心',
      icon: 'Bell',
      hidden: true, // 隐藏在左侧菜单中
    },
  },
  {
    path: '/profile',
    name: 'Profile',
    component: Profile,
    meta: {
      title: '个人资料',
      icon: 'User',
      hidden: true, // 不显示在左侧菜单
    },
  },
  {
    path: '/login',
    name: 'Login',
    component: Login,
    meta: {
      title: '登录',
      hidden: true, // 不显示在左侧菜单
      public: true, // 标记为公共路由
    },
  },
  {
    path: '/register',
    name: 'Register',
    component: Register,
    meta: {
      title: '注册',
      hidden: true, // 不显示在左侧菜单
      public: true, // 标记为公共路由
    },
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

// 标记路由守卫是否已完成首次验证
let isGuardReady = false;

// 路由守卫
router.beforeEach((to, from, next) => {
  // 设置页面标题
  if (to.meta?.title) {
    document.title = `${to.meta.title} - ${import.meta.env.VITE_APP_TITLE}`;
  }

  const token = localStorage.getItem('auth-token');
  const publicRoutes = ['/login', '/register', '/'];

  // 如果访问的是公共页面,放行
  if (publicRoutes.includes(to.path)) {
    // 已登录用户访问登录页或注册页,直接返回首页,避免渲染公共页面组件
    if ((to.path === '/login' || to.path === '/register') && token) {
      next('/dashboard');
      return;
    }
    isGuardReady = true;
    next();
    return;
  } else {
    // 需要登录的页面
    if (!token) {
      // 未登录，跳转到登录页
      next('/login');
      return;
    }
    // 已登录，放行
    isGuardReady = true;
    next();
    return;
  }
});

export default router;
