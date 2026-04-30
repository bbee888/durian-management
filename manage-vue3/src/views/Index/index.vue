<template>
  <div class="min-h-screen bg-gradient-to-br from-slate-50 via-white to-slate-100 dark:from-slate-900 dark:via-slate-800 dark:to-slate-900 flex flex-col">
    <!-- 背景装饰 -->
    <div class="fixed inset-0 overflow-hidden pointer-events-none">
      <div class="absolute -top-40 -right-40 w-80 h-80 bg-gradient-to-br from-blue-500/10 to-purple-500/5 rounded-full blur-3xl"></div>
      <div class="absolute -bottom-40 -left-40 w-80 h-80 bg-gradient-to-tr from-pink-500/10 to-orange-500/5 rounded-full blur-3xl"></div>
    </div>

    <!-- 导航栏 -->
    <nav class="fixed top-0 left-0 right-0 z-50 bg-white/80 dark:bg-slate-900/80 backdrop-blur-lg border-b border-slate-200/50 dark:border-slate-700/50">
      <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex items-center justify-between h-16 sm:h-20">
          <!-- Logo -->
          <div class="flex items-center gap-2">
            <div class="w-8 h-8 sm:w-10 sm:h-10 bg-gradient-to-br from-primary to-orange-500 rounded-xl flex items-center justify-center shadow-lg shadow-primary/20">
              <i class="ri-durian-line text-white text-sm sm:text-base"></i>
            </div>
            <span class="text-lg sm:text-xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 text-transparent bg-clip-text">
              Durian
            </span>
          </div>

          <!-- 右侧操作区 -->
          <div class="flex items-center gap-3 sm:gap-4">
            <LanguageSelector />
            <template v-if="!isLoggedIn">
              <router-link 
                to="/login" 
                class="hidden sm:inline-flex px-4 py-2 text-sm font-medium text-slate-700 dark:text-slate-300 hover:text-primary transition-all hover:bg-primary/5 rounded-lg"
              >
                {{ t('login.login') }}
              </router-link>
              <router-link 
                to="/register" 
                class="px-3 py-1.5 sm:px-4 sm:py-2 text-sm font-medium bg-gradient-to-r from-blue-600 to-purple-600 text-white rounded-lg hover:shadow-lg hover:shadow-blue-500/30 transition-all hover:-translate-y-0.5"
              >
                {{ t('login.register') }}
              </router-link>
            </template>
          </div>
        </div>
      </div>
    </nav>

    <!-- 主容器 -->
    <main class="flex-1 w-full max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 pt-24 sm:pt-28 pb-16">
      <!-- 标题区域 -->
      <div class="text-center mb-10 sm:mb-16">
        <h1 class="text-3xl sm:text-4xl md:text-5xl lg:text-6xl font-black bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 text-transparent bg-clip-text leading-tight">
          {{ t('index.systemTitle') }}
        </h1>
        <p class="mt-4 sm:mt-6 text-slate-500 dark:text-slate-400 text-base sm:text-lg max-w-2xl mx-auto">
          {{ t('index.systemDesc') }}
        </p>
      </div>

      <!-- 应用卡片网格 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-6 w-full max-w-5xl mx-auto">
        <!-- 成本核算计算器 -->
        <AppCard 
          :icon="'ri-calculator-line'"
          :title="t('index.costCalculator')"
          :description="t('index.costCalculatorDesc')"
          @click="navigateTo('/cost-accounting')"
        />

        <!-- 收货管理系统 -->
        <AppCard 
          :icon="'ri-truck-line'"
          :title="t('index.receiveSystem')"
          :description="t('index.receiveSystemDesc')"
          @click="navigateTo('/collection')"
        />

        <!-- 装箱分拣系统 -->
        <AppCard 
          :icon="'ri-box-3-line'"
          :title="t('index.packingSystem')"
          :description="t('index.packingSystemDesc')"
          @click="navigateTo('/start-sorting')"
        />

        <!-- 3D装车辅助系统 -->
        <AppCard 
          :icon="'ri-box-3-fill'"
          :title="t('index.loadingSystem')"
          :description="t('index.loadingSystemDesc')"
          @click="navigateTo('/dashboard')"
        />
      </div>

      <!-- 功能亮点 -->
      <div class="mt-16 sm:mt-20 max-w-4xl mx-auto">
        <div class="text-center mb-10">
          <h2 class="text-2xl sm:text-3xl font-bold text-slate-900 dark:text-white">
            {{ t('index.featuresTitle') }}
          </h2>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-6">
          <div class="text-center p-6 bg-white dark:bg-slate-800/50 rounded-2xl border border-slate-200/50 dark:border-slate-700/50">
            <div class="w-12 h-12 bg-blue-500/10 rounded-xl flex items-center justify-center mx-auto mb-4">
              <i class="ri-flashlight-line text-blue-500 text-xl"></i>
            </div>
            <h3 class="font-semibold text-slate-900 dark:text-white mb-2">{{ t('index.featureFast') }}</h3>
            <p class="text-sm text-slate-500 dark:text-slate-400">{{ t('index.featureFastDesc') }}</p>
          </div>
          <div class="text-center p-6 bg-white dark:bg-slate-800/50 rounded-2xl border border-slate-200/50 dark:border-slate-700/50">
            <div class="w-12 h-12 bg-green-500/10 rounded-xl flex items-center justify-center mx-auto mb-4">
              <i class="ri-shield-check-line text-green-500 text-xl"></i>
            </div>
            <h3 class="font-semibold text-slate-900 dark:text-white mb-2">{{ t('index.featureSecure') }}</h3>
            <p class="text-sm text-slate-500 dark:text-slate-400">{{ t('index.featureSecureDesc') }}</p>
          </div>
          <div class="text-center p-6 bg-white dark:bg-slate-800/50 rounded-2xl border border-slate-200/50 dark:border-slate-700/50">
            <div class="w-12 h-12 bg-purple-500/10 rounded-xl flex items-center justify-center mx-auto mb-4">
              <i class="ri-bar-chart-line text-purple-500 text-xl"></i>
            </div>
            <h3 class="font-semibold text-slate-900 dark:text-white mb-2">{{ t('index.featureEfficient') }}</h3>
            <p class="text-sm text-slate-500 dark:text-slate-400">{{ t('index.featureEfficientDesc') }}</p>
          </div>
        </div>
      </div>
    </main>

    <!-- 页脚 -->
    <footer class="border-t border-slate-200/50 dark:border-slate-700/50 bg-white/50 dark:bg-slate-900/50 backdrop-blur-sm">
      <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div class="flex flex-col sm:flex-row items-center justify-between gap-4">
          <div class="text-sm text-slate-500 dark:text-slate-400">
            {{ t('index.copyright') }}
          </div>
          <div class="flex items-center gap-6">
            <a href="#" class="text-sm text-slate-500 dark:text-slate-400 hover:text-primary transition-colors">{{ t('index.aboutUs') }}</a>
            <a href="#" class="text-sm text-slate-500 dark:text-slate-400 hover:text-primary transition-colors">{{ t('index.contactUs') }}</a>
          </div>
        </div>
      </div>
    </footer>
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