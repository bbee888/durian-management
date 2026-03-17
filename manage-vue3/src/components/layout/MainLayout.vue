<template>
  <div class="flex min-h-screen bg-[#f6f8f6] text-slate-900 font-sans">
    <!-- Sidebar Navigation -->
    <aside class="w-64 border-r border-[#49ec13]/20 bg-white flex flex-col sticky top-0 h-screen">
      <div class="p-6 flex items-center gap-3 border-b border-[#49ec13]/10">
        <div class="bg-[#49ec13] p-2 rounded-lg text-[#152210]">
          <!-- <Database class="w-6 h-6" /> -->
          <el-icon class="w-6 h-6">
            <Menu />
          </el-icon>
        </div>
        <h1 class="font-bold text-lg tracking-tight">榴莲分拣系统</h1>
      </div>

      <nav class="flex-1 p-4 space-y-2">
        <router-link
          v-for="route in routes"
          :key="route.path"
          :to="route.path"
          class="flex items-center gap-3 px-4 py-3 rounded-lg text-slate-600 hover:bg-[#49ec13]/10 hover:text-[#49ec13] transition-colors"
          active-class="bg-[#49ec13] text-[#152210] font-semibold"
        >
          <component :is="getIconComponent(route.meta?.icon as string)" class="w-5 h-5" />
          <span class="font-medium text-sm">{{ route.meta?.title }}</span>
        </router-link>
        <div class="flex flex-col gap-2" v-if="route.path === '/start-sorting'">
                        <details
                            class="group rounded-lg border border-slate-100 dark:border-slate-800 bg-slate-50/50 dark:bg-slate-800/50 px-3 py-2"
                            open="">
                            <summary
                                class="flex cursor-pointer items-center justify-between text-xs font-semibold text-slate-700 dark:text-slate-300">
                                算法
                                <span
                                    class="material-symbols-outlined text-sm group-open:rotate-180 transition-transform"><el-icon><ArrowDown /></el-icon></span>
                            </summary>
                            <div class="mt-3 space-y-3">
                                <div class="flex flex-col gap-1">
                                    <span class="text-[12px] text-slate-500 uppercase">头数</span>
                                    <el-select v-model="total">
                                    <el-option
                                      v-for="item in itemsOptions"
                                      :key="item.value"
                                      :label="item.label"
                                      :value="item.value"
                                    />
                                  </el-select>
                                </div>
                                <div class="flex flex-col gap-1">
                                    <span class="text-[12px] text-slate-500 uppercase">总重量(克)</span>
                                    <el-input v-model="weight" style="width: 100%" placeholder="请输入总重量" />
                                </div>
                                <div class="flex flex-col gap-1">
                                    <span class="text-[12px] text-slate-500 uppercase">正负误差(克)</span>
                                  <el-input v-model="mistake" style="width: 100%" placeholder="请输入误差数字" />
                                </div>
                                <div class="flex flex-col gap-1">
                                  <div class="flex items-center gap-1">
                                    <span class="text-[12px] text-slate-500 uppercase">算法选择</span>
                                    <el-popover
                                      title="Title"
                                      content="算法介绍"
                                      placement="right"
                                    >
                                      <template #reference>
                                        <el-icon size="14"><InfoFilled /></el-icon>
                                      </template>
                                    </el-popover>
                                  </div>

                                    <el-select v-model="algorithm">
                                    <el-option
                                      v-for="item in algorithmOptions"
                                      :key="item.value"
                                      :label="item.label"
                                      :value="item.value"
                                    />
                                  </el-select>
                                </div>
                                <button
                                    class="w-full mt-2 py-2 bg-slate-200 dark:bg-slate-700 text-slate-700 dark:text-slate-200 text-xs font-bold rounded-lg hover:bg-slate-300 dark:hover:bg-slate-600 transition-colors">
                                    生成
                                </button>
                            </div>
                        </details>
                    </div>
      </nav>

      <!-- Empty sidebar bottom -->
    </aside>

    <!-- Main Content Area -->
    <main class="flex-1 flex flex-col min-w-0">
      <!-- Header -->
      <header
        class="h-16 border-b border-[#49ec13]/10 bg-white px-8 flex items-center justify-between sticky top-0 z-10 shadow-sm"
      >
        <div class="flex flex-col">
          <div class="text-lg font-bold">{{ currentRouteTitle }}</div>
          <div class="text-sm text-slate-500">{{ currentDate }}</div>
        </div>
        <div class="flex items-center gap-4">
          <div
            class="flex items-center gap-2 text-[#49ec13] bg-[#49ec13]/10 px-3 py-1 rounded-full text-xs font-medium"
          >
            <span class="relative flex h-2 w-2">
              <span
                class="animate-ping absolute inline-flex h-full w-full rounded-full bg-[#49ec13] opacity-75"
              ></span>
              <span class="relative inline-flex rounded-full h-2 w-2 bg-[#49ec13]"></span>
            </span>
            System Online
          </div>
          <button class="p-2 text-slate-400 hover:text-[#49ec13] transition-colors">
            <Bell class="w-5 h-5" />
          </button>
          <!-- User Dropdown -->
          <el-dropdown>
            <div
              class="flex items-center gap-3 px-3 py-2 rounded-lg hover:bg-[#49ec13]/10 cursor-pointer transition-colors"
            >
              <div
                class="w-8 h-8 rounded-full bg-[#49ec13]/30 flex items-center justify-center overflow-hidden"
              >
                <img
                  src="https://picsum.photos/seed/admin/100/100"
                  alt="User Profile"
                  class="w-full h-full object-cover"
                  referrerpolicy="no-referrer"
                />
              </div>
              <div class="hidden md:block">
                <p class="text-sm font-bold">Admin User</p>
                <p class="text-xs text-slate-500">System Operator</p>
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
      <router-view />
    </main>
  </div>
</template>

<script setup lang="ts">
import { computed, ref, onMounted, onUnmounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import {
  Monitor,
  Grid,
  VideoPlay,
  Clock,
  User,
  Menu,
  Bell,
  ArrowDown,
  SwitchButton,
} from '@element-plus/icons-vue';

const route = useRoute();
const router = useRouter();

// 用于实时更新的日期
const currentTime = ref(new Date());
let timer: number | null = null;

onMounted(() => {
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
  return router.options.routes.filter(r => r.meta?.title);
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
    User: User,
  };
  return iconMap[iconName] || Monitor;
};

// 处理下拉菜单项点击
const handleProfileClick = () => {
  console.log('个人中心 clicked');
  //这里可以跳转到个人中心页面
  // router.push('/profile')
};

const handleLogoutClick = () => {
  console.log('退出登录 clicked');
  //这里可以处理退出登录逻辑
  // 例如：清除用户信息、跳转到登录页面等
};

// 算法表单
const total = ref(6)
const weight = ref(18000)
const itemsOptions = [
  {
    value: 5,
    label: '5头',
  },
  {
    value: 6,
    label: '6头',
  },
  {
    value: 7,
    label: '7头',
  },
  {
    value: 8,
    label: '8头',
  },
  {
    value: 9,
    label: '9头',
  },
]
const algorithm = ref(1)
const mistake = ref(200)
const algorithmOptions = [
  {
    value: 1,
    label: '算法1',
  },
  {
    value: 2,
    label: '算法2',
  },
  {
    value: 3,
    label: '算法3',
  },
]
</script>

<style>
/* @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap'); */

body {
  font-family: 'Inter', sans-serif;
}
</style>
