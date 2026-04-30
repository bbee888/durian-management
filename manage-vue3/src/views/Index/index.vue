<template>
  <div class="min-h-screen bg-slate-50 dark:bg-slate-900 flex flex-col items-center justify-center p-6">
    <!-- 右上角导航栏 -->
    <div class="fixed top-0 right-0 p-6 flex items-center gap-4 z-50">
      <LanguageSelector />
      <template v-if="!isLoggedIn">
        <router-link 
          to="/login" 
          class="px-4 py-2 text-sm font-medium text-slate-700 dark:text-slate-300 hover:text-primary transition-colors"
        >
          {{ t('login.login') }}
        </router-link>
        <router-link 
          to="/register" 
          class="px-4 py-2 text-sm font-medium bg-primary text-slate-900 rounded-lg hover:bg-primary/90 transition-colors"
        >
          {{ t('login.register') }}
        </router-link>
      </template>
    </div>

    <!-- 主容器 -->
    <div class="w-full max-w-6xl flex flex-col items-center gap-12">
      <!-- 标题区域 -->
      <div class="text-center">
        <h1 class="text-3xl md:text-5xl font-black bg-gradient-to-r from-blue-500 via-purple-500 to-pink-500 text-transparent bg-clip-text">
          榴莲管理系统
        </h1>
      </div>

      <!-- 应用卡片网格 -->
      <div class="grid grid-cols-2 sm:grid-cols-2 lg:grid-cols-4 gap-6 w-full max-w-5xl">
        <!-- 成本核算计算器 -->
        <AppCard 
          :icon="'ri-calculator-line'"
          :title="t('index.costCalculator')"
          @click="navigateTo('/cost-accounting')"
        />

        <!-- 收货管理系统 -->
        <AppCard 
          :icon="'ri-truck-line'"
          :title="t('index.receiveSystem')"
          @click="navigateTo('/collection')"
        />

        <!-- 装箱分拣系统 -->
        <AppCard 
          :icon="'ri-box-3-line'"
          :title="t('index.packingSystem')"
          @click="navigateTo('/start-sorting')"
        />

        <!-- 3D装车辅助系统 -->
        <AppCard 
          :icon="'ri-box-3-fill'"
          :title="t('index.loadingSystem')"
          @click="navigateTo('/dashboard')"
        />
      </div>

      <!-- 来源信息 -->
      <!-- <div class="w-full max-w-5xl text-center text-sm text-slate-500 dark:text-slate-400">
        <p>来自果农的实时资源</p>
        <div class="flex justify-center gap-6 mt-4">
          <div class="flex items-center gap-2">
            <div class="w-6 h-6 rounded-full bg-green-500 flex items-center justify-center text-white text-xs">
              SM
            </div>
            <span>Somthai 500g-1200g</span>
          </div>
          <div class="flex items-center gap-2">
            <div class="w-6 h-6 rounded-full bg-blue-500 flex items-center justify-center text-white text-xs">
              CY
            </div>
            <span>长柄榴莲 1500g+</span>
          </div>
        </div>
      </div> -->

      <!-- 页脚 -->
      <div class="w-full max-w-5xl pt-8 text-center text-xs text-slate-500 dark:text-slate-400">
        <div class="flex justify-center gap-6 mt-2">
          <a href="#" class="hover:text-primary transition-colors">{{ t('index.aboutUs') }}</a>
          <a href="#" class="hover:text-primary transition-colors">{{ t('index.contactUs') }}</a>
          <!-- <a href="#" class="hover:text-primary transition-colors">分享系统</a> -->
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { computed } from 'vue'
import AppCard from './components/AppCard.vue'
import LanguageSelector from '@/components/LanguageSelector.vue'

const { t } = useI18n()
const router = useRouter()

const isLoggedIn = computed(() => {
  return !!localStorage.getItem('auth-token')
})

const navigateTo = (path: string) => {
  const token = localStorage.getItem('auth-token')
  if (!token) {
    router.push('/login')
  } else {
    router.push(path)
  }
}
</script>

<style scoped>
/* 自定义样式 */
</style>