<template>
  <div class="p-8">
    <!-- 页面标题 -->
    <div class="flex items-center justify-between mb-6">
      <div class="flex items-center gap-3">
        <el-icon class="text-3xl text-[#49ec13]"><Bell /></el-icon>
        <h1 class="text-2xl font-bold">{{ t('messageCenter.title') }}</h1>
        <el-badge :value="unreadCount" :hidden="unreadCount === 0" class="ml-2">
          <template #content>
            <span>{{ unreadCount }}</span>
          </template>
        </el-badge>
      </div>
      <div class="flex gap-3">
        <el-button @click="fetchData" :icon="Refresh">{{ t('common.refresh') }}</el-button>
        <el-button
          v-if="unreadCount > 0"
          type="primary"
          @click="markAllAsRead"
          :loading="markingAll"
        >
          {{ t('messageCenter.markAllAsRead') }}
        </el-button>
      </div>
    </div>

    <!-- 消息列表 -->
    <div class="bg-white rounded shadow">
      <div class="border-b border-gray-200">
        <el-radio-group v-model="filterType" @change="handleFilterChange" class="p-4">
          <el-radio-button value="all">{{ t('messageCenter.allMessages') }}</el-radio-button>
          <el-radio-button value="unread">{{ t('messageCenter.unreadMessages', { count: unreadCount }) }}</el-radio-button>
        </el-radio-group>
      </div>

      <el-table
        :data="messageList"
        v-loading="loading"
        @row-click="handleRowClick"
        class="cursor-pointer"
      >
        <el-table-column prop="title" :label="t('messageCenter.titleColumn')" width="300">
          <template #default="{ row }">
            <div class="flex items-center gap-2">
              <span :class="row.is_read ? 'text-gray-500' : 'font-semibold text-gray-900'">
                {{ row.title }}
              </span>
              <el-badge v-if="!row.is_read" is-dot type="danger" />
            </div>
          </template>
        </el-table-column>
        <el-table-column prop="content" :label="t('messageCenter.contentColumn')" show-overflow-tooltip>
          <template #default="{ row }">
            <span :class="row.is_read ? 'text-gray-500' : 'text-gray-900'">
              {{ row.content }}
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="target_type" :label="t('messageCenter.targetType')" width="120">
          <template #default="{ row }">
            <el-tag :type="row.target_type === 0 ? 'primary' : 'success'" size="small">
              {{ row.target_type === 0 ? t('messageCenter.allUsers') : t('messageCenter.specifiedUsers') }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" :label="t('messageCenter.sendTime')" width="180" />
        <el-table-column :label="t('messageCenter.status')" width="100">
          <template #default="{ row }">
            <el-tag v-if="!row.is_read" type="warning" size="small">{{ t('messageCenter.unread') }}</el-tag>
            <el-tag v-else type="info" size="small">{{ t('messageCenter.read') }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column :label="t('common.operation')" width="200" fixed="right">
          <template #default="{ row }">
            <el-button
              v-if="!row.is_read"
              type="primary"
              link
              size="small"
              @click.stop="markAsRead(row.id)"
            >
              {{ t('messageCenter.markAsRead') }}
            </el-button>
            <el-button type="primary" link size="small" @click.stop="viewDetail(row.id)">
              {{ t('common.viewDetail') }}
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <!-- 分页 -->
      <div class="flex justify-end p-4 border-t border-gray-200">
        <el-pagination
          v-model:current-page="pagination.page"
          v-model:page-size="pagination.size"
          :total="pagination.total"
          :page-sizes="[10, 20, 50]"
          layout="total, sizes, prev, pager, next"
          @size-change="fetchData"
          @current-change="fetchData"
        />
      </div>
    </div>

    <!-- 消息详情弹窗 -->
    <MessageDetailDialog
      v-model:visible="detailVisible"
      :current-message="currentMessage"
      @marked-read="fetchData"
    />
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { ElMessage } from 'element-plus'
import { Bell, Refresh } from '@element-plus/icons-vue'
import { userApi } from '@/api'
import MessageDetailDialog from './components/MessageDetailDialog.vue'

const { t } = useI18n();

const loading = ref(false)
const detailVisible = ref(false)
const markingAll = ref(false)
const messageList = ref<any[]>([])
const currentMessage = ref<any>(null)
const filterType = ref<'all' | 'unread'>('all')
const unreadCount = ref(0)

const pagination = reactive({
  page: 1,
  size: 10,
  total: 0
})

// 获取消息列表
const fetchData = async () => {
  loading.value = true
  try {
    const res: any = await userApi.getMessages({
      page: pagination.page,
      size: pagination.size,
      only_unread: filterType.value === 'unread'
    })
    messageList.value = res.list || []
    pagination.total = res.total || 0
    unreadCount.value = res.unread_count || 0
  } catch (error: any) {
    console.error('获取消息列表失败:', error)
    ElMessage.error(error?.message || '获取消息列表失败')
  } finally {
    loading.value = false
  }
}

// 筛选类型变化
const handleFilterChange = () => {
  pagination.page = 1
  fetchData()
}

// 点击行查看详情
const handleRowClick = (row: any) => {
  viewDetail(row.id)
}

// 查看详情
const viewDetail = async (messageId: number) => {
  try {
    const res: any = await userApi.getMessageDetail(messageId)
    currentMessage.value = res
    detailVisible.value = true
    // 刷新列表以更新已读状态
    fetchData()
  } catch (error: any) {
    console.error('获取消息详情失败:', error)
    ElMessage.error(error?.message || '获取消息详情失败')
  }
}

// 标记单条消息为已读
const markAsRead = async (messageId: number) => {
  try {
    await userApi.markMessageAsRead(messageId)
    ElMessage.success('已标记为已读')
    fetchData()
  } catch (error: any) {
    console.error('标记已读失败:', error)
    ElMessage.error(error?.message || '标记已读失败')
  }
}

// 标记所有消息为已读
const markAllAsRead = async () => {
  try {
    await userApi.markAllAsRead()
    ElMessage.success('已标记所有消息为已读')
    fetchData()
  } catch (error: any) {
    console.error('标记所有消息为已读失败:', error)
    ElMessage.error(error?.message || '标记所有消息为已读失败')
  } finally {
    markingAll.value = false
  }
}

onMounted(() => {
  fetchData()
})
</script>

<style scoped>
.cursor-pointer :deep(.el-table__row) {
  cursor: pointer;
}

.cursor-pointer :deep(.el-table__row:hover) {
  background-color: #f5f5f5;
}

.whitespace-pre-wrap {
  white-space: pre-wrap;
  word-wrap: break-word;
}
</style>
