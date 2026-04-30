<template>
  <div>
    <h2 class="text-xl font-semibold text-gray-800 mb-6">仪表盘</h2>

    <!-- 统计卡片 -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-6 mb-6">
      <div class="bg-white rounded shadow p-6">
        <div class="flex items-center gap-4">
          <div class="w-12 h-12 rounded-full bg-blue-100 flex items-center justify-center">
            <el-icon class="text-blue-600 text-xl"><User /></el-icon>
          </div>
          <div>
            <p class="text-gray-500 text-sm">用户总数</p>
            <p class="text-2xl font-bold text-gray-800">{{ stats.user_count || 0 }}</p>
          </div>
        </div>
      </div>

      <div class="bg-white rounded shadow p-6">
        <div class="flex items-center gap-4">
          <div class="w-12 h-12 rounded-full bg-green-100 flex items-center justify-center">
            <el-icon class="text-green-600 text-xl"><Box /></el-icon>
          </div>
          <div>
            <p class="text-gray-500 text-sm">批次总数</p>
            <p class="text-2xl font-bold text-gray-800">{{ stats.batch_count || 0 }}</p>
          </div>
        </div>
      </div>

      <div class="bg-white rounded shadow p-6">
        <div class="flex items-center gap-4">
          <div class="w-12 h-12 rounded-full bg-purple-100 flex items-center justify-center">
            <el-icon class="text-purple-600 text-xl"><Check /></el-icon>
          </div>
          <div>
            <p class="text-gray-500 text-sm">活跃用户</p>
            <p class="text-2xl font-bold text-gray-800">{{ stats.active_users || 0 }}</p>
          </div>
        </div>
      </div>

      <div class="bg-white rounded shadow p-6">
        <div class="flex items-center gap-4">
          <div class="w-12 h-12 rounded-full bg-orange-100 flex items-center justify-center">
            <el-icon class="text-orange-600 text-xl"><Plus /></el-icon>
          </div>
          <div>
            <p class="text-gray-500 text-sm">今日新增</p>
            <p class="text-2xl font-bold text-gray-800">{{ stats.today_users || 0 }}</p>
          </div>
        </div>
      </div>
    </div>

    <!-- 最近操作 -->
    <div class="bg-white rounded shadow p-6">
      <h3 class="text-lg font-semibold text-gray-800 mb-4">最近操作</h3>
      <el-table :data="recentLogs" v-loading="logsLoading">
        <el-table-column prop="admin_name" label="操作人" width="120" />
        <el-table-column prop="action" label="操作" />
        <el-table-column prop="target_type" label="对象类型" width="120" />
        <el-table-column prop="target_id" label="对象ID" width="100" />
        <el-table-column prop="created_at" label="时间" width="180">
          <template #default="{ row }">
            {{ formatDate(row.created_at) }}
          </template>
        </el-table-column>
      </el-table>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { User, Box, Check, Plus } from '@element-plus/icons-vue'
import { adminApi } from '@/services'

const stats = ref<any>({})
const recentLogs = ref<any[]>([])
const logsLoading = ref(false)

const formatDate = (date: string) => {
  return new Date(date).toLocaleString('zh-CN')
}

onMounted(async () => {
  try {
    const [statsRes, logsRes] = await Promise.all([
      adminApi.getStats(),
      adminApi.getLogs({ page: 1, size: 10 })
    ])
    stats.value = statsRes
    recentLogs.value = logsRes.list || []
  } catch (error) {
    console.error(error)
  }
})
</script>
