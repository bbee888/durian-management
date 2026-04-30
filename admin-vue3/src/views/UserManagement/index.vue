<template>
  <div>
    <div class="flex justify-between items-center mb-6">
      <h2 class="text-xl font-semibold text-gray-800">用户管理</h2>
      <el-button type="primary" @click="openAddDialog">
        <el-icon><Plus /></el-icon>
        添加用户
      </el-button>
    </div>

    <!-- 搜索 -->
    <div class="bg-white rounded shadow p-4 mb-4">
      <el-form inline>
        <el-form-item label="用户名">
          <el-input v-model="searchParams.username" placeholder="请输入用户名" clearable />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">搜索</el-button>
          <el-button @click="handleReset">重置</el-button>
        </el-form-item>
      </el-form>
    </div>

    <!-- 列表 -->
    <div class="bg-white rounded shadow">
      <el-table :data="tableData" v-loading="loading">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="username" label="用户名" />
        <el-table-column prop="company_name" label="公司名称" />
        <el-table-column prop="contact_name" label="联系人" />
        <el-table-column prop="contact_phone" label="联系电话" />
        <el-table-column prop="account_status" label="状态">
          <template #default="{ row }">
            <el-tag :type="row.account_status === 1 ? 'success' : 'danger'">
              {{ row.account_status === 1 ? '正常' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="当前套餐" width="150">
          <template #default="{ row }">
            <el-tag v-if="row.subscription" :type="getPlanTagType(row.subscription.plan_code)">
              {{ getPlanName(row.subscription.plan_code) }}
            </el-tag>
            <el-tag v-else type="info">无套餐</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="套餐到期" width="150">
          <template #default="{ row }">
            <span v-if="row.subscription" :class="isExpired(row.subscription.end_time) ? 'text-red-500' : ''">
              {{ formatDate(row.subscription.end_time) }}
            </span>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="注册时间">
          <template #default="{ row }">
            {{ formatDate(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="280" fixed="right">
          <template #default="{ row }">
            <el-button
              type="primary"
              size="small"
              @click="handleEdit(row)"
            >
              编辑
            </el-button>
            <el-button
              type="warning"
              size="small"
              @click="handleEditSubscription(row)"
            >
              套餐
            </el-button>
            <el-button
              :type="row.account_status === 1 ? 'danger' : 'success'"
              size="small"
              @click="handleToggleStatus(row)"
            >
              {{ row.account_status === 1 ? '禁用' : '启用' }}
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <!-- 分页 -->
      <div class="flex justify-end p-4">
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

    <!-- 添加/编辑用户弹窗 -->
    <AddUserDialog
      v-model:visible="addDialogVisible"
      :user="currentUser"
      @success="fetchData"
    />

    <!-- 编辑套餐弹窗 -->
    <SubscriptionDialog
      v-model:visible="subscriptionDialogVisible"
      :user="currentUser"
      @success="fetchData"
    />
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Plus } from '@element-plus/icons-vue'
import { adminApi } from '@/services'
import AddUserDialog from './dialog/AddUserDialog.vue'
import SubscriptionDialog from './dialog/SubscriptionDialog.vue'

const loading = ref(false)
const tableData = ref<any[]>([])

// 添加用户相关
const addDialogVisible = ref(false)
const subscriptionDialogVisible = ref(false)
const currentUser = ref<Record<string, any> | undefined>(undefined)

const openAddDialog = () => {
  currentUser.value = undefined
  addDialogVisible.value = true
}

const handleEdit = (row: any) => {
  currentUser.value = row
  addDialogVisible.value = true
}

const handleEditSubscription = (row: any) => {
  currentUser.value = row
  subscriptionDialogVisible.value = true
}

// 套餐相关方法
const getPlanTagType = (planCode: string) => {
  const types: Record<string, any> = {
    'free': 'info',
    'pro': 'success',
    'month': 'warning',
    'enterprise': 'danger'
  }
  return types[planCode] || 'info'
}

const getPlanName = (planCode: string) => {
  const names: Record<string, string> = {
    'free': '体验版',
    'pro': '专业版',
    'month': '包月版',
    'enterprise': '企业版'
  }
  return names[planCode] || planCode
}

const isExpired = (endTime: string) => {
  if (!endTime) return false
  return new Date(endTime) < new Date()
}

const searchParams = reactive({
  username: ''
})

const pagination = reactive({
  page: 1,
  size: 10,
  total: 0
})

const formatDate = (date: string) => {
  return new Date(date).toLocaleString('zh-CN')
}

const fetchData = async () => {
  loading.value = true
  try {
    const res: any = await adminApi.getUsers({
      page: pagination.page,
      size: pagination.size,
      username: searchParams.username || undefined
    })
    tableData.value = res.list || []
    pagination.total = res.total || 0
  } catch (error) {
    console.error(error)
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  pagination.page = 1
  fetchData()
}

const handleReset = () => {
  searchParams.username = ''
  pagination.page = 1
  fetchData()
}

const handleToggleStatus = async (row: any) => {
  const newStatus = row.account_status === 1 ? 0 : 1
  const action = newStatus === 1 ? '启用' : '禁用'

  try {
    await ElMessageBox.confirm(`确定要${action}该用户吗？`, '提示', {
      type: 'warning'
    })

    await adminApi.updateUserStatus(row.id, newStatus)
    ElMessage.success(`${action}成功`)
    fetchData()
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error(error?.message || '操作失败')
    }
  }
}

onMounted(() => {
  fetchData()
})
</script>
