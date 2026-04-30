<template>
  <div>
    <div class="flex justify-between items-center mb-6">
      <h2 class="text-xl font-semibold text-gray-800">字典管理</h2>
      <el-button type="primary" @click="handleAdd">新增字典</el-button>
    </div>

    <!-- 搜索 -->
    <div class="bg-white rounded shadow p-4 mb-4">
      <el-form inline>
        <el-form-item label="字典类型">
          <el-select v-model="searchType" placeholder="请选择类型" clearable @change="fetchData" style="width: 200px">
            <el-option v-for="t in dictTypes" :key="t" :label="t" :value="t" />
          </el-select>
        </el-form-item>
      </el-form>
    </div>

    <!-- 列表 -->
    <div class="bg-white rounded shadow">
      <el-table :data="tableData" v-loading="loading">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="type" label="类型" width="150" />
        <el-table-column prop="code" label="编码" width="120" />
        <el-table-column prop="name" label="名称" />
        <el-table-column prop="sort_order" label="排序" width="80" />
        <el-table-column prop="is_active" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_active ? 'success' : 'danger'">
              {{ row.is_active ? '启用' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="handleEdit(row)">编辑</el-button>
            <el-button type="danger" size="small" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <!-- 新增/编辑弹窗 -->
    <DictDialog
      v-model:visible="dialogVisible"
      :dict="currentDict"
      :dict-types="dictTypes"
      :default-type="searchType"
      @success="handleDialogSuccess"
    />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { adminApi } from '@/services'
import DictDialog from './dialog/DictDialog.vue'

const loading = ref(false)
const tableData = ref<any[]>([])
const dictTypes = ref<string[]>([])
const searchType = ref('')
const dialogVisible = ref(false)
const currentDict = ref<Record<string, any> | undefined>(undefined)

const fetchData = async () => {
  loading.value = true
  try {
    const res = await adminApi.getDicts(searchType.value || undefined)
    tableData.value = res || []
  } catch (error) {
    console.error(error)
  } finally {
    loading.value = false
  }
}

const fetchDictTypes = async () => {
  try {
    dictTypes.value = await adminApi.getDictTypes()
  } catch (error) {
    console.error(error)
  }
}

const handleAdd = () => {
  currentDict.value = undefined
  dialogVisible.value = true
}

const handleEdit = (row: any) => {
  currentDict.value = row
  dialogVisible.value = true
}

const handleDelete = async (row: any) => {
  try {
    await ElMessageBox.confirm('确定要删除该字典吗？', '提示', { type: 'warning' })
    await adminApi.deleteDict(row.id)
    ElMessage.success('删除成功')
    fetchData()
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error(error?.message || '删除失败')
    }
  }
}

const handleDialogSuccess = () => {
  fetchData()
  fetchDictTypes()
}

onMounted(() => {
  fetchData()
  fetchDictTypes()
})
</script>
