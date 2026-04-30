<template>
  <div class="flex min-h-screen bg-[#f6f8f6] text-slate-900 font-sans">
    <!-- Sidebar Navigation -->
    <aside
      class="border-r border-[#49ec13]/20 bg-white flex flex-col sticky top-0 h-screen transition-all duration-300"
      :class="isSidebarCollapsed ? 'w-16' : 'w-64'"
    >
      <div class="p-6 flex items-center gap-3 border-b border-[#49ec13]/10" :class="isSidebarCollapsed ? 'justify-center' : ''">
        <div class="bg-[#49ec13] p-2 rounded-lg text-[#152210]">
          <!-- <Database class="w-6 h-6" /> -->
          <el-icon class="w-6 h-6">
            <Menu />
          </el-icon>
        </div>
        <router-link v-show="!isSidebarCollapsed" to="/" class="font-bold text-lg tracking-tight hover:text-primary transition-colors">{{ appTitle }}</router-link>
      </div>

      <nav class="flex-1 p-4 space-y-2">
        <router-link
  v-for="route in routes"
  :key="route.path"
  :to="route.path"
  class="flex items-center rounded-lg text-slate-600 hover:bg-[#49ec13]/10 hover:text-[#49ec13] transition-colors"
  :class="isSidebarCollapsed ? 'justify-center px-1 py-3' : 'gap-3 px-4 py-3'"
  active-class="bg-[#49ec13] text-[#152210] font-semibold"
>
  <component :is="getIconComponent(route.meta?.icon as string)" class="w-5 h-5" />
  <div v-show="!isSidebarCollapsed" class="font-medium text-sm">{{ route.meta?.title }}</div>
</router-link>

      </nav>

      <!-- Empty sidebar bottom -->
    </aside>

    <!-- Main Content Area -->
    <main class="flex-1 flex flex-col min-w-0">
      <!-- Header -->
      <header
        class="h-16 border-b border-[#49ec13]/10 bg-white px-8 flex items-center justify-between sticky top-0 z-10 shadow-sm"
      >
        <div class="flex items-center gap-4">
          <!-- 菜单展开/收缩按钮 -->
           <div class="bg-slate-100 rounded">
            <el-button
            class="!border-0 !bg-transparent !p-2 text-slate-400 hover:text-[#49ec13]"
            :icon="isSidebarCollapsed ? DArrowRight : DArrowLeft"
            @click="toggleSidebar"
          />
           </div>
          
          <div class="flex flex-col">
            <div class="text-lg font-bold">{{ currentRouteTitle }}</div>
            <div class="text-sm text-slate-500">{{ currentDate }}</div>
          </div>
        </div>
        <div class="flex items-center gap-4">
          <!-- 语言切换 -->
          <LanguageSelector />
          
          <!-- 消息通知图标 -->
          <el-badge :value="unreadCount" :hidden="unreadCount === 0" @click="handleMessageClick" class="cursor-pointer">
            <template #content>
              <span class="font-bold">{{ unreadCount }}</span>
            </template>
            <el-button class="!border-0 !bg-transparent !p-2 text-slate-400 hover:text-[#49ec13]" :icon="Bell" />
          </el-badge>
          <!-- User Dropdown -->
          <el-dropdown>
            <div
              class="flex items-center gap-3 px-3 py-2 rounded-lg hover:bg-[#49ec13]/10 cursor-pointer transition-colors"
            >
              <div
                class="w-8 h-8 rounded-full bg-[#49ec13]/30 flex items-center justify-center overflow-hidden"
              >
                <img
                  :src="`https://picsum.photos/seed/${userInfo.username || 'default'}/100/100`"
                  alt="User Profile"
                  class="w-full h-full object-cover"
                  referrerpolicy="no-referrer"
                />
              </div>
              <div class="hidden md:block">
                <p class="text-sm font-bold">{{ userInfo.username }}</p>
                <p class="text-xs text-slate-500">{{ userInfo.company_name || '未设置公司' }}</p>
              </div>
              <el-icon class="text-slate-400">
                <ArrowDown />
              </el-icon>
            </div>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item @click="handleProfileClick">
                  <div class="flex items-center gap-2">
                    <el-icon><User /></el-icon>
                    <span>个人中心</span>
                  </div>
                </el-dropdown-item>
                <el-dropdown-item divided @click="handleLogoutClick">
                  <div class="flex items-center gap-2 text-red-500">
                    <el-icon><SwitchButton /></el-icon>
                    <span>退出登录</span>
                  </div>
                </el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </header>

      <!-- Router View -->
      <router-view v-slot="{ Component }">
        <component :is="Component" />
      </router-view>
    </main>
  </div>
</template>

<script setup lang="ts">
import { computed, ref, onMounted, onUnmounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { useI18n } from 'vue-i18n';
import {
  Monitor,
  Grid,
  VideoPlay,
  Clock,
  Bell,
  User,
  Menu,
  ArrowDown,
  SwitchButton,
  DArrowLeft,
  DArrowRight,
  Crop,
  Orange,
  Pear,
  TakeawayBox,
} from '@element-plus/icons-vue';
import LanguageSelector from '../LanguageSelector.vue';

const { t } = useI18n();

const route = useRoute();
const router = useRouter();

const appTitle = import.meta.env.VITE_APP_TITLE;

// 用户信息
const userInfo = ref<any>({
  username: '',
  company_name: '',
  contact_name: '',
  contact_phone: ''
});

// 未读消息数量
const unreadCount = ref(0);

// 侧边栏折叠状态
const isSidebarCollapsed = ref(false);

// 加载用户信息
const loadUserInfo = () => {
  const userStr = localStorage.getItem('user-info');
  if (userStr) {
    try {
      userInfo.value = JSON.parse(userStr);
    } catch (e) {
      console.error('解析用户信息失败:', e);
    }
  }
};

// 加载未读消息数
const loadUnreadCount = async () => {
  try {
    const { userApi } = await import('@/api');
    console.log('正在加载未读消息数...');
    const res: any = await userApi.getMessages({
      page: 1,
      size: 1,
      only_unread: true
    });
    console.log('未读消息API响应:', res);
    unreadCount.value = res.unread_count || 0;
    console.log('设置未读消息数:', unreadCount.value);
  } catch (error) {
    console.error('加载未读消息数失败:', error);
  }
};

// 点击消息图标跳转到消息中心
const handleMessageClick = () => {
  router.push('/message-center');
};

// 切换侧边栏展开/收缩
const toggleSidebar = () => {
  isSidebarCollapsed.value = !isSidebarCollapsed.value;
};

// 用于实时更新的日期
const currentTime = ref(new Date());
let timer: number | null = null;

onMounted(() => {
  // 加载用户信息
  loadUserInfo();
  // 加载未读消息数（仅在进入管理中心时调用一次）
  loadUnreadCount();

  //更新一次时间
  timer = window.setInterval(() => {
    currentTime.value = new Date();
  }, 60000);
});

onUnmounted(() => {
  if (timer) {
    clearInterval(timer);
  }
});

const routes = computed(() => {
  return router.options.routes.filter(r => r.meta?.title && !r.meta?.hidden && !r.meta?.public);
});

const currentRouteTitle = computed(() => {
  return route.meta?.title || '榴莲分拣系统';
});

const currentDate = computed(() => {
  const now = currentTime.value;
  const year = now.getFullYear();
  const month = String(now.getMonth() + 1).padStart(2, '0');
  const day = String(now.getDate()).padStart(2, '0');
  const weekdays = ['日', '一', '二', '三', '四', '五', '六'];
  const weekday = weekdays[now.getDay()];

  return `${year}年${month}月${day}日 星期${weekday}`;
});

const getIconComponent = (iconName: string) => {
  const iconMap: Record<string, any> = {
    Monitor: Monitor,
    Grid: Grid,
    VideoPlay: VideoPlay,
    Clock: Clock,
    Bell: Bell,
    User: User,
    Crop: Crop,
    Orange: Orange,
    Pear: Pear,
    TakeawayBox: TakeawayBox,
  };
  return iconMap[iconName] || Monitor;
};

// 处理下拉菜单项点击
const handleProfileClick = () => {
  router.push('/profile')
};

// 退出登录
const handleLogoutClick = async () => {
  try {
    // 清除本地存储
    localStorage.removeItem('auth-token');
    localStorage.removeItem('user-info');

    // 跳转到登录页
    router.push('/login');
  } catch (error) {
    console.error('退出登录失败:', error);
  }
};

</script>

<style>
/* @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap'); */

body {
  font-family: 'Inter', sans-serif;
}
</style>
