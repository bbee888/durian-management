<template>
  <div class="p-8">
    <div class="layout-content-container flex flex-col w-full flex-1">
      <!-- 欢迎区域 -->
      <div class="mb-8">
        <h1 class="text-3xl font-extrabold text-slate-900 dark:text-slate-100">
          {{ t('dashboard.welcomeBack', { name: userInfo?.contact_name || userInfo?.username }) }}
        </h1>
        <p class="mt-2 text-slate-600 dark:text-slate-400">{{ t('dashboard.dataOverview') }}</p>
      </div>

      <!-- 套餐信息卡片 -->
      <div v-if="subscriptionInfo" class="mb-8">
        <div class="bg-gradient-to-r from-primary/20 to-primary/10 rounded-lg p-6 border border-primary/20">
          <div class="flex items-center justify-between">
            <div class="flex items-center gap-4">
              <div class="bg-primary rounded-xl p-3">
                <el-icon class="text-4xl text-slate-900">
                  <Trophy />
                </el-icon>
              </div>
              <div>
                <div class="flex items-center gap-3">
                  <span class="text-2xl font-black text-slate-900 dark:text-slate-100">
                    {{ subscriptionInfo.package_name }}
                  </span>
                  <span v-if="subscriptionInfo.remaining_days > 30"
                        class="px-2 py-1 bg-green-500/20 text-green-600 dark:text-green-400 text-xs font-bold rounded-full">
                    {{ t('dashboard.active') }}
                  </span>
                  <span v-else-if="subscriptionInfo.remaining_days > 0"
                        class="px-2 py-1 bg-amber-500/20 text-amber-600 dark:text-amber-400 text-xs font-bold rounded-full">
                    {{ t('dashboard.expiringSoon') }}
                  </span>
                  <span v-else
                        class="px-2 py-1 bg-red-500/20 text-red-600 dark:text-red-400 text-xs font-bold rounded-full">
                    {{ t('dashboard.expired') }}
                  </span>
                </div>
                <p class="text-slate-600 dark:text-slate-400 text-sm mt-1">
                  {{ t('dashboard.validUntil') }}: {{ subscriptionInfo.package_end }}
                </p>
              </div>
            </div>
            <div class="text-right">
              <div class="text-5xl font-black text-primary">
                {{ subscriptionInfo.remaining_days }}
              </div>
              <div class="text-slate-600 dark:text-slate-400 text-sm font-semibold mt-1">
                {{ t('dashboard.remainingDays') }}
              </div>
            </div>
          </div>

          <!-- 套餐余量统计 -->
          <div class="mt-6 grid grid-cols-1 md:grid-cols-2 gap-4">
            <div class="bg-white dark:bg-slate-900/50 rounded-lg p-4">
              <div class="flex items-center justify-between mb-2">
                <span class="text-sm font-semibold text-slate-600 dark:text-slate-400">{{ t('dashboard.monthlyBatchUsage') }}</span>
                <span class="text-lg font-bold text-primary">
                  {{ subscriptionInfo.used_batches }} / {{ subscriptionInfo.max_batches_per_month === 0 ? t('dashboard.unlimited') : subscriptionInfo.max_batches_per_month }}
                </span>
              </div>
              <div class="w-full bg-slate-200 dark:bg-slate-700 rounded-full h-2">
                <div class="bg-primary h-2 rounded-full transition-all"
                     :style="{ width: subscriptionInfo.max_batches_per_month === 0 ? '0%' : `${Math.min((subscriptionInfo.used_batches / subscriptionInfo.max_batches_per_month) * 100, 100)}%` }">
                </div>
              </div>
            </div>
            <div class="bg-white dark:bg-slate-900/50 rounded-lg p-4">
              <div class="flex items-center justify-between mb-2">
                <span class="text-sm font-semibold text-slate-600 dark:text-slate-400">{{ t('dashboard.maxDuriansPerBatch') }}</span>
                <span class="text-lg font-bold text-primary">
                  {{ subscriptionInfo.max_durians_per_batch === 0 ? t('dashboard.unlimited') : subscriptionInfo.max_durians_per_batch }}
                </span>
              </div>
              <div class="text-xs text-slate-500 dark:text-slate-400">
                {{ t('dashboard.maxDuriansPerBatchHint') }}
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 今日统计 -->
      <div class="mb-8">
        <h2 class="text-xl font-bold text-slate-900 dark:text-slate-100 mb-4">{{ t('dashboard.todayData') }}</h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <div class="bg-white dark:bg-slate-900 rounded-lg p-6 border border-slate-200 dark:border-slate-800 shadow-sm hover:border-primary/30 transition-colors">
            <div class="flex items-center justify-between mb-4">
              <div class="bg-blue-100 dark:bg-blue-900/30 rounded-lg p-3">
                <el-icon class="text-2xl text-blue-600 dark:text-blue-400">
                  <FolderOpened />
                </el-icon>
              </div>
              <span class="text-xs font-semibold text-slate-500 uppercase">{{ t('dashboard.totalBatches') }}</span>
            </div>
            <div class="text-3xl font-black text-slate-900 dark:text-slate-100">
              {{ todayStats.total_batches }}
            </div>
            <div class="text-sm text-slate-500 dark:text-slate-400 mt-1">
              {{ t('dashboard.batches') }}
            </div>
          </div>

          <div class="bg-white dark:bg-slate-900 rounded-lg p-6 border border-slate-200 dark:border-slate-800 shadow-sm hover:border-primary/30 transition-colors">
            <div class="flex items-center justify-between mb-4">
              <div class="bg-primary/20 rounded-lg p-3">
                <el-icon class="text-2xl text-primary">
                  <Pear />
                </el-icon>
              </div>
              <span class="text-xs font-semibold text-slate-500 uppercase">{{ t('dashboard.totalDurians') }}</span>
            </div>
            <div class="text-3xl font-black text-slate-900 dark:text-slate-100">
              {{ todayStats.total_durians }}
            </div>
            <div class="text-sm text-slate-500 dark:text-slate-400 mt-1">
              {{ t('dashboard.durians') }}
            </div>
          </div>

          <div class="bg-white dark:bg-slate-900 rounded-lg p-6 border border-slate-200 dark:border-slate-800 shadow-sm hover:border-primary/30 transition-colors">
            <div class="flex items-center justify-between mb-4">
              <div class="bg-orange-100 dark:bg-orange-900/30 rounded-lg p-3">
                <el-icon class="text-2xl text-orange-600 dark:text-orange-400">
                  <Clock />
                </el-icon>
              </div>
              <span class="text-xs font-semibold text-slate-500 uppercase">{{ t('dashboard.inProgress') }}</span>
            </div>
            <div class="text-3xl font-black text-orange-500">
              {{ todayStats.in_progress_batches }}
            </div>
            <div class="text-sm text-slate-500 dark:text-slate-400 mt-1">
              {{ t('dashboard.batches') }}
            </div>
          </div>

          <div class="bg-white dark:bg-slate-900 rounded-lg p-6 border border-slate-200 dark:border-slate-800 shadow-sm hover:border-primary/30 transition-colors">
            <div class="flex items-center justify-between mb-4">
              <div class="bg-green-100 dark:bg-green-900/30 rounded-lg p-3">
                <el-icon class="text-2xl text-green-600 dark:text-green-400">
                  <CircleCheck />
                </el-icon>
              </div>
              <span class="text-xs font-semibold text-slate-500 uppercase">{{ t('dashboard.completed') }}</span>
            </div>
            <div class="text-3xl font-black text-green-500">
              {{ todayStats.completed_batches }}
            </div>
            <div class="text-sm text-slate-500 dark:text-slate-400 mt-1">
              {{ t('dashboard.batches') }}
            </div>
          </div>
        </div>
      </div>

      <!-- 总体统计 -->
      <div class="mb-8">
        <h2 class="text-xl font-bold text-slate-900 dark:text-slate-100 mb-4">{{ t('dashboard.overallStats') }}</h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          <div class="bg-white dark:bg-slate-900 rounded-lg p-6 border border-slate-200 dark:border-slate-800 shadow-sm">
            <div class="flex items-center gap-4">
              <div class="bg-purple-100 dark:bg-purple-900/30 rounded-lg p-3">
                <el-icon class="text-2xl text-purple-600 dark:text-purple-400">
                  <DataLine />
                </el-icon>
              </div>
              <div>
                <div class="text-sm text-slate-600 dark:text-slate-400">{{ t('dashboard.totalBatches') }}</div>
                <div class="text-2xl font-black text-slate-900 dark:text-slate-100 mt-1">
                  {{ overallStats.total_batches }}
                </div>
              </div>
            </div>
          </div>

          <div class="bg-white dark:bg-slate-900 rounded-lg p-6 border border-slate-200 dark:border-slate-800 shadow-sm">
            <div class="flex items-center gap-4">
              <div class="bg-cyan-100 dark:bg-cyan-900/30 rounded-lg p-3">
                <el-icon class="text-2xl text-cyan-600 dark:text-cyan-400">
                  <Histogram />
                </el-icon>
              </div>
              <div>
                <div class="text-sm text-slate-600 dark:text-slate-400">{{ t('dashboard.totalDurians') }}</div>
                <div class="text-2xl font-black text-slate-900 dark:text-slate-100 mt-1">
                  {{ overallStats.total_durians }}
                </div>
              </div>
            </div>
          </div>

          <div class="bg-white dark:bg-slate-900 rounded-lg p-6 border border-slate-200 dark:border-slate-800 shadow-sm">
            <div class="flex items-center gap-4">
              <div class="bg-pink-100 dark:bg-pink-900/30 rounded-lg p-3">
                <el-icon class="text-2xl text-pink-600 dark:text-pink-400">
                  <Box />
                </el-icon>
              </div>
              <div>
                <div class="text-sm text-slate-600 dark:text-slate-400">{{ t('dashboard.totalBoxes') }}</div>
                <div class="text-2xl font-black text-slate-900 dark:text-slate-100 mt-1">
                  {{ overallStats.total_boxes }}
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 最近批次 -->
      <div v-if="recentBatches.length > 0">
        <div class="flex items-center justify-between mb-4">
          <h2 class="text-xl font-bold text-slate-900 dark:text-slate-100">{{ t('dashboard.recentBatches') }}</h2>
          <router-link to="/batch-management" class="text-sm font-semibold text-primary hover:text-primary/80">
            {{ t('dashboard.viewAll') }} →
          </router-link>
        </div>
        <div class="bg-white dark:bg-slate-900 rounded-lg border border-slate-200 dark:border-slate-800 shadow-sm overflow-hidden">
          <table class="w-full">
            <thead class="bg-slate-50 dark:bg-slate-800">
              <tr>
                <th class="px-6 py-3 text-left text-xs font-semibold text-slate-600 dark:text-slate-400 uppercase">{{ t('dashboard.batchNo') }}</th>
                <th class="px-6 py-3 text-left text-xs font-semibold text-slate-600 dark:text-slate-400 uppercase">{{ t('dashboard.fruitType') }}</th>
                <th class="px-6 py-3 text-left text-xs font-semibold text-slate-600 dark:text-slate-400 uppercase">{{ t('dashboard.origin') }}</th>
                <th class="px-6 py-3 text-left text-xs font-semibold text-slate-600 dark:text-slate-400 uppercase">{{ t('dashboard.quantity') }}</th>
                <th class="px-6 py-3 text-left text-xs font-semibold text-slate-600 dark:text-slate-400 uppercase">{{ t('dashboard.status') }}</th>
                <th class="px-6 py-3 text-left text-xs font-semibold text-slate-600 dark:text-slate-400 uppercase">{{ t('dashboard.createdAt') }}</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-200 dark:divide-slate-800">
              <tr v-for="batch in recentBatches" :key="batch.id"
                  class="hover:bg-slate-50 dark:hover:bg-slate-800/50 transition-colors">
                <td class="px-6 py-4">
                  <span class="font-bold text-slate-900 dark:text-slate-100">{{ batch.batch_no }}</span>
                </td>
                <td class="px-6 py-4 text-slate-600 dark:text-slate-400">{{ batch.fruit_type }}{{ t('dashboard.fruit') }}</td>
                <td class="px-6 py-4 text-slate-600 dark:text-slate-400">{{ batch.origin || '-' }}</td>
                <td class="px-6 py-4">
                  <span class="font-bold text-slate-900 dark:text-slate-100">{{ batch.total_count }}</span>
                  <span class="text-slate-500 dark:text-slate-400 ml-1">{{ t('dashboard.pieces') }}</span>
                </td>
                <td class="px-6 py-4">
                  <el-tag :type="batch.status === 2 ? 'success' : batch.status === 1 ? 'warning' : 'info'" size="small">
                    {{ batch.status === 2 ? t('dashboard.completed') : batch.status === 1 ? t('dashboard.inProgress') : t('dashboard.archived') }}
                  </el-tag>
                </td>
                <td class="px-6 py-4 text-slate-500 dark:text-slate-400 text-sm">
                  {{ formatDate(batch.created_at) }}
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- 加载状态 -->
      <div v-if="loading" class="flex items-center justify-center py-12">
        <el-icon class="animate-spin text-4xl text-primary">
          <Loading />
        </el-icon>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { ElMessage } from 'element-plus'
import { Trophy, FolderOpened, Pear, Clock, CircleCheck, DataLine, Histogram, Box, Loading } from '@element-plus/icons-vue'
import { userApi } from '@/api'

const { t } = useI18n();

// 用户信息
const userInfo = ref<any>(null)
const subscriptionInfo = ref<any>(null)
const loading = ref(false)

// 今日统计
const todayStats = ref({
  total_batches: 0,
  total_durians: 0,
  in_progress_batches: 0,
  completed_batches: 0
})

// 总体统计
const overallStats = ref({
  total_batches: 0,
  total_durians: 0,
  total_boxes: 0
})

// 最近批次
const recentBatches = ref<any[]>([])

// 获取用户信息
const fetchUserInfo = async () => {
  try {
    const res = await userApi.getProfile()
    if (res.code === 200) {
      userInfo.value = res.data

      // 计算套餐剩余天数
      if (res.data.package_end) {
        const endDate = new Date(res.data.package_end)
        const now = new Date()
        const diffTime = endDate.getTime() - now.getTime()
        const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24))
        
        subscriptionInfo.value = {
          ...res.data,
          remaining_days: Math.max(0, diffDays),
          used_batches: 0 // 需要从统计API获取
        }
      }
    }
  } catch (error: any) {
    console.error('获取用户信息失败:', error)
    ElMessage.error(error?.response?.data?.detail || t('dashboard.fetchUserInfoFailed'))
  }
}

// 获取统计数据
const fetchDashboardStats = async () => {
  try {
    loading.value = true
    const res = await fetch(`${import.meta.env.VITE_API_BASE_URL}/merchant/dashboard`, {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('auth-token')}`
      }
    })
    
    if (res.ok) {
      const data = await res.json()
      if (data.code === 200) {
        todayStats.value = data.data.today_stats || {}
        overallStats.value = data.data.overall_stats || {}
        recentBatches.value = data.data.recent_batches || []
        
        if (subscriptionInfo.value && data.data.subscription_usage) {
          subscriptionInfo.value.used_batches = data.data.subscription_usage.used_batches || 0
        }
      }
    }
  } catch (error: any) {
    console.error(t('dashboard.fetchStatsFailed'), error)
  } finally {
    loading.value = false
  }
}

// 格式化日期
const formatDate = (dateString: string) => {
  if (!dateString) return '-'
  const date = new Date(dateString)
  return date.toLocaleString('zh-CN', {
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  })
}

// 组件挂载时获取数据
onMounted(async () => {
  await Promise.all([
    fetchUserInfo(),
    fetchDashboardStats()
  ])
})
</script>
