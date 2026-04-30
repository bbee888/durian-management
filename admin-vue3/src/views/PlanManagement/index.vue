<template>
  <div>
    <div class="flex justify-between items-center mb-6">
      <h2 class="text-xl font-semibold text-gray-800">套餐管理</h2>
      <el-button type="primary" @click="handleAdd">新增套餐</el-button>
    </div>

    <!-- 搜索 -->
    <div class="bg-white rounded shadow p-4 mb-4">
      <el-form inline>
        <el-form-item label="状态">
          <el-select v-model="searchActive" placeholder="请选择状态" clearable @change="fetchData" style="width: 150px">
            <el-option label="全部" :value="undefined" />
            <el-option label="启用" :value="true" />
            <el-option label="禁用" :value="false" />
          </el-select>
        </el-form-item>
      </el-form>
    </div>

    <!-- 列表 -->
    <div class="bg-white rounded shadow">
      <el-table :data="tableData" v-loading="loading">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="plan_code" label="套餐代码" width="120" />
        <el-table-column prop="name" label="显示名称" width="150" />
        <el-table-column prop="description" label="说明" />
        <el-table-column label="月批次限制" width="100">
          <template #default="{ row }">
            {{ row.max_batches_per_month === 0 ? '无限制' : row.max_batches_per_month }}
          </template>
        </el-table-column>
        <el-table-column label="每批数量限制" width="120">
          <template #default="{ row }">
            {{ row.max_durians_per_batch === 0 ? '无限制' : row.max_durians_per_batch }}
          </template>
        </el-table-column>
        <el-table-column prop="price" label="月费(元)" width="100">
          <template #default="{ row }">
            ¥{{ row.price }}
          </template>
        </el-table-column>
        <el-table-column prop="sort_order" label="排序" width="80" />
        <el-table-column prop="is_active" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_active ? 'success' : 'danger'">
              {{ row.is_active ? '启用' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="handleEdit(row)">编辑</el-button>
            <el-button type="danger" size="small" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <!-- 新增/编辑弹窗 -->
    <PlanDialog
      v-model:visible="dialogVisible"
      :plan="currentPlan"
      @success="fetchData"
    />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { adminApi } from '@/services'
import PlanDialog from './dialog/PlanDialog.vue'

const loading = ref(false)
const tableData = ref<any[]>([])
const searchActive = ref<boolean | undefined>(undefined)
const dialogVisible = ref(false)
const currentPlan = ref<Record<string, any> | undefined>(undefined)

const fetchData = async () => {
  loading.value = true
  try {
    const res = await adminApi.getPlans(searchActive.value)
    tableData.value = res || []
  } catch (error) {
    console.error(error)
  } finally {
    loading.value = false
  }
}

const handleAdd = () => {
  currentPlan.value = undefined
  dialogVisible.value = true
}

const handleEdit = (row: any) => {
  currentPlan.value = row
  dialogVisible.value = true
}

const handleDelete = async (row: any) => {
  try {
    await ElMessageBox.confirm('确定要删除该套餐吗？', '提示', { type: 'warning' })
    await adminApi.deletePlan(row.id)
    ElMessage.success('删除成功')
    fetchData()
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error(error?.message || '删除失败')
    }
  }
}

onMounted(() => {
  fetchData()
})
</script>
