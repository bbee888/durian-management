<template>
  <div class="flex min-h-screen bg-gray-50">
    <!-- 侧边栏 -->
    <aside class="w-64 bg-white border-r border-gray-200 flex flex-col">
      <!-- Logo -->
      <div class="h-16 flex items-center px-6 border-b border-gray-200">
        <h1 class="text-lg font-bold text-gray-800">管理后台</h1>
      </div>

      <!-- 菜单 -->
      <nav class="flex-1 p-4 overflow-y-auto">
        <router-link
          v-for="route in menuRoutes"
          :key="route.path"
          :to="route.path"
          class="flex items-center gap-3 px-4 py-3 rounded text-gray-600 hover:bg-gray-100 transition-colors mb-1"
          active-class="bg-blue-50 text-blue-600 font-medium"
        >
          <el-icon><component :is="route.meta?.icon" /></el-icon>
          <span>{{ route.meta?.title }}</span>
        </router-link>
      </nav>

      <!-- 底部用户信息 -->
      <div class="p-4 border-t border-gray-200">
        <div class="flex items-center gap-3">
          <div class="w-8 h-8 rounded-full bg-blue-500 flex items-center justify-center text-white font-medium">
            {{ adminInfo?.real_name?.charAt(0) || 'A' }}
          </div>
          <div class="flex-1 min-w-0">
            <p class="text-sm font-medium text-gray-800 truncate">{{ adminInfo?.real_name }}</p>
            <p class="text-xs text-gray-500 truncate">{{ adminInfo?.username }}</p>
          </div>
          <el-dropdown @command="handleCommand">
            <el-icon class="cursor-pointer"><ArrowDown /></el-icon>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="profile">个人中心</el-dropdown-item>
                <el-dropdown-item command="logout" divided>退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </div>
    </aside>

    <!-- 主内容区 -->
    <main class="flex-1 flex flex-col">
      <!-- 头部 -->
      <header class="h-16 bg-white border-b border-gray-200 flex items-center justify-between px-6">
        <div class="text-lg font-medium text-gray-800">{{ currentRouteTitle }}</div>
        <div class="flex items-center gap-4">
          <el-icon class="cursor-pointer"><Bell /></el-icon>
        </div>
      </header>

      <!-- 内容 -->
      <div class="flex-1 p-6 overflow-auto">
        <router-view />
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { computed, ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { Monitor, User, UserFilled, Key, Document, Bell, ArrowDown, Coin, Box } from '@element-plus/icons-vue'
import { adminApi } from '@/services'

const route = useRoute()
const router = useRouter()

const adminInfo = ref<any>(null)

const menuRoutes = computed(() => {
  return router.options.routes.find(r => r.path === '/')?.children?.filter((r: any) => r.meta?.title) || []
})

const currentRouteTitle = computed(() => {
  return route.meta?.title || ''
})

const handleCommand = (command: string) => {
  if (command === 'logout') {
    localStorage.removeItem('admin_token')
    localStorage.removeItem('admin_info')
    router.push('/login')
  }
}

onMounted(async () => {
  // 检查是否有token，如果没有token则不尝试获取用户信息
  const token = localStorage.getItem('admin_token')
  if (!token) {
    return
  }

  const stored = localStorage.getItem('admin_info')
  if (stored) {
    adminInfo.value = JSON.parse(stored)
  } else {
    try {
      const res = await adminApi.getCurrentAdmin()
      adminInfo.value = res
      localStorage.setItem('admin_info', JSON.stringify(res))
    } catch (error) {
      console.error(error)
      // token可能已过期，清除本地存储
      localStorage.removeItem('admin_token')
      localStorage.removeItem('admin_info')
    }
  }
})
</script>
