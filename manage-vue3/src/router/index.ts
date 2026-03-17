import { createRouter, createWebHistory } from 'vue-router';
import type { RouteRecordRaw } from 'vue-router';

// 页面组件
const Dashboard = () => import('../views/Dashboard.vue');
const DataManagement = () => import('../views/DataManagement.vue');
const StartSorting = () => import('../views/StartSorting.vue');
const History = () => import('../views/History.vue');
const Profile = () => import('../views/Profile.vue');
const TailwindDemo = () => import('../components/TailwindDemo.vue');

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    redirect: '/dashboard',
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: Dashboard,
    meta: {
      title: '仪表盘',
      icon: 'Monitor',
    },
  },
  {
    path: '/data-management',
    name: 'DataManagement',
    component: DataManagement,
    meta: {
      title: '数据管理',
      icon: 'Grid',
    },
  },
  {
    path: '/start-sorting',
    name: 'StartSorting',
    component: StartSorting,
    meta: {
      title: '装箱',
      icon: 'VideoPlay',
    },
  },
  {
    path: '/history',
    name: 'History',
    component: History,
    meta: {
      title: '历史记录',
      icon: 'Clock',
    },
  },
  {
    path: '/profile',
    name: 'Profile',
    component: Profile,
    meta: {
      title: '个人资料',
      icon: 'User',
    },
  },
  // {
  //   path: '/tailwind-demo',
  //   name: 'TailwindDemo',
  //   component: TailwindDemo,
  //   meta: {
  //     title: 'Tailwind 演示',
  //     icon: 'Grid',
  //   },
  // },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

//路守卫
router.beforeEach((to, from, next) => {
  // 设置页面标题
  if (to.meta?.title) {
    document.title = `${to.meta.title} - DurianSort System`;
  }
  next();
});

export default router;
