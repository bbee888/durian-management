<template>
  <div class="p-8 space-y-8 mx-auto w-full">
    <!-- 页面头部 -->
    <div class="flex flex-wrap justify-between items-end gap-4 mb-8">
      <div class="flex flex-col gap-2">
        <div class="flex items-center gap-3">
          <div class="text-3xl font-black leading-tight tracking-tight">{{ t('batchManagement.title') }}</div>
          <span
            class="bg-primary/20 text-primary text-[10px] font-bold px-2 py-0.5 rounded-full uppercase tracking-wider"
            >{{ total }} {{ t('batchManagement.operation') }}</span
          >
        </div>
      </div>
      <div class="flex gap-3">
        <button
          @click="openUploadExcelDialog"
          class="flex items-center justify-center gap-1 rounded-lg h-11 px-4 bg-primary text-background-dark font-bold text-sm transition-all hover:scale-[1.02] active:scale-95"
        >
          <el-icon :size="18"><Upload /></el-icon>
          <span>{{ t('common.import') }}Excel数据</span>
        </button>
        <!-- <button
          @click="openCreateDialog"
          class="flex items-center justify-center gap-1 rounded-lg h-11 px-4 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 font-bold text-sm transition-all hover:bg-slate-50 dark:hover:bg-slate-700"
        >
          <el-icon :size="18"><Plus /></el-icon>
          <span>新建批次</span>
        </button> -->
      </div>
    </div>

    <!-- 统计卡片 -->
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      <div
        class="flex flex-col gap-1 rounded-xl p-5 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-sm"
      >
        <p
          class="text-slate-500 dark:text-slate-400 text-xs font-semibold uppercase tracking-wider"
        >
          {{ t('batchManagement.statusProcessing') }}
        </p>
        <div class="flex items-baseline gap-2">
          <p class="text-3xl font-black text-blue-500">{{ statusCounts.status1 }}</p>
          <span class="text-slate-500 text-xs font-bold">{{ t('batchManagement.operation') }}</span>
        </div>
      </div>
      <div
        class="flex flex-col gap-1 rounded-xl p-5 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-sm"
      >
        <p
          class="text-slate-500 dark:text-slate-400 text-xs font-semibold uppercase tracking-wider"
        >
          已完成
        </p>
        <div class="flex items-baseline gap-2">
          <p class="text-3xl font-black text-green-500">{{ statusCounts.status2 }}</p>
          <span class="text-slate-500 text-xs font-bold">{{ t('batchManagement.operation') }}</span>
        </div>
      </div>
      <div
        class="flex flex-col gap-1 rounded-xl p-5 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-sm"
      >
        <p
          class="text-slate-500 dark:text-slate-400 text-xs font-semibold uppercase tracking-wider"
        >
          已归档
        </p>
        <div class="flex items-baseline gap-2">
          <p class="text-3xl font-black text-slate-400">{{ statusCounts.status3 }}</p>
          <span class="text-slate-500 text-xs font-bold">{{ t('batchManagement.operation') }}</span>
        </div>
      </div>
      <div
        class="flex flex-col gap-1 rounded-xl p-5 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-sm"
      >
        <p
          class="text-slate-500 dark:text-slate-400 text-xs font-semibold uppercase tracking-wider"
        >
          总榴莲数
        </p>
        <div class="flex items-baseline gap-2">
          <p class="text-3xl font-black text-primary">{{ totalDurians }}</p>
          <span class="text-primary text-xs font-bold">个</span>
        </div>
      </div>
    </div>

    <!-- 筛选和搜索 -->
    <div
      class="bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl p-4 shadow-sm"
    >
      <div class="flex flex-wrap gap-4 items-center">
        <div class="flex items-center gap-2">
          <div class="shrink-0 text-sm font-medium text-slate-600">状态:</div>
          <el-select v-model="searchParams.status" placeholder="全部" style="width: 100px;" clearable @change="handleSearch">
            <el-option label="进行中" :value="1" />
            <el-option label="已完成" :value="2" />
            <el-option label="已归档" :value="3" />
          </el-select>
        </div>
        <div class="flex items-center gap-2">
          <div class="text-sm font-medium text-slate-600">日期:</div>
          <el-date-picker
            v-model="dateRange"
            type="daterange"
            range-separator="至"
            start-placeholder="开始日期"
            end-placeholder="结束日期"
            value-format="YYYY-MM-DD"
            @change="handleDateChange"
          />
        </div>
        <el-button @click="handleReset" :icon="RefreshRight">重置</el-button>
      </div>
    </div>

    <!-- 批次列表 -->
    <section
      class="bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl shadow-sm overflow-hidden"
    >
      <div class="overflow-x-auto">
        <el-table :data="tableData" size="large" v-loading="loading" stripe style="width: 100%">
          <el-table-column prop="batch_no" :label="t('batchManagement.batchNo')" min-width="180">
            <template #default="{ row }">
              <div class="flex items-center gap-2">
                <span class="font-bold text-primary">{{ row.batch_no }}</span>
              </div>
            </template>
          </el-table-column>
          <el-table-column prop="fruit_type" :label="t('batchManagement.fruitType')" width="100" />
          <el-table-column prop="origin" :label="t('batchManagement.origin')" min-width="120" />
          <el-table-column prop="total_count" label="总数" width="80" align="center">
            <template #default="{ row }">
              <span class="font-bold">{{ row.total_count }}</span>
            </template>
          </el-table-column>
          <el-table-column prop="packed_count" label="已装箱" width="80" align="center">
            <template #default="{ row }">
              <span class="text-green-500 font-bold">{{ row.packed_count }}</span>
            </template>
          </el-table-column>
          <el-table-column prop="group_count" label="箱数" width="80" align="center">
            <template #default="{ row }">
              <span class="text-blue-500 font-bold">{{ row.group_count }}</span>
            </template>
          </el-table-column>
          <el-table-column prop="avg_weight" label="均重(kg)" width="100" align="center">
            <template #default="{ row }">
              {{ row.avg_weight || '-' }}
            </template>
          </el-table-column>
          <el-table-column prop="status" label="状态" width="100" align="center">
            <template #default="{ row }">
              <span
                :class="{
                  'bg-blue-100 text-blue-700 dark:bg-blue-900/40 dark:text-blue-400': row.status === 1,
                  'bg-green-100 text-green-700 dark:bg-green-900/40 dark:text-green-400': row.status === 2,
                  'bg-slate-100 text-slate-700 dark:bg-slate-900/40 dark:text-slate-400': row.status === 3,
                }"
                class="text-xs font-bold px-2 py-1 rounded-full"
              >
                {{ getStatusText(row.status) }}
              </span>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="创建时间" min-width="160" />
          <el-table-column fixed="right" label="操作" min-width="160" align="center">
            <template #default="{ row }">
              <el-button link type="primary" size="small" @click="viewDetail(row)">
                {{ t('common.viewDetail') }}
              </el-button>
              <el-button link type="primary" size="small" @click="openEditDialog(row)">
                {{ t('common.edit') }}
              </el-button>
              <el-button
                v-if="row.status === 1 && row.total_count > 0"
                link
                type="success"
                size="small"
                @click="completeBatch(row)"
              >
                完成
              </el-button>
              <el-button
                v-if="row.status === 2"
                link
                type="info"
                size="small"
                @click="archiveBatch(row)"
              >
                归档
              </el-button>
              <el-button
                v-if="row.status !== 3 && row.total_count === 0"
                link
                type="danger"
                size="small"
                @click="deleteBatch(row)"
              >
                {{ t('common.delete') }}
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
      <div
        class="p-4 bg-background-light/50 dark:bg-background-dark/20 border-t border-primary/10 flex items-center justify-between"
      >
        <p class="text-xs text-slate-500">共 {{ total }} 条记录</p>
        <el-pagination
          background
          layout="prev, pager, next"
          :total="total"
          :page-size="searchParams.size"
          @current-change="handlePageChange"
        />
      </div>
    </section>

    <!-- 创建/编辑对话框 -->
    <BatchFormDialog
      v-model:visible="dialogVisible"
      :is-edit="isEdit"
      :form-data="formData"
      :fruit-types="fruitTypes"
      :origins="origins"
      @success="handleDialogSuccess"
    />

    <!-- 详情对话框 -->
    <BatchDetailDialog
      v-model:visible="detailVisible"
      :current-batch="currentBatch"
    />

    <!-- 上传Excel对话框 - 使用组件 -->
    <BatchAdd
      v-model="uploadExcelDialogVisible"
      @success="handleUploadSuccess"
    />
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { ElMessage, ElMessageBox, type FormInstance } from 'element-plus'
import { RefreshRight, Plus, Upload } from '@element-plus/icons-vue'
import { batchApi, userApi } from '@/api'
import BatchAdd from '../components/batchAdd.vue'
import BatchFormDialog from './components/BatchFormDialog.vue'
import BatchDetailDialog from './components/BatchDetailDialog.vue'

const { t } = useI18n();

// 状态映射
const getStatusText = (status: number) => {
  const map: Record<number, string> = {
    1: '进行中',
    2: '已完成',
    3: '已归档'
  }
  return map[status] || '未知'
}

// 数据字典
const fruitTypes = ref<any[]>([])
const origins = ref<any[]>([])

// 加载数据字典
const loadDicts = async () => {
  try {
    // 获取果型字典
    const fruitTypeRes = await userApi.getDicts('fruit_type')
    if (fruitTypeRes.code === 200) {
      fruitTypes.value = fruitTypeRes.data || []
      if (fruitTypes.value.length > 0 && !formData.fruit_type) {
        formData.fruit_type = fruitTypes.value[0].code
      }
    }

    // 获取产地质典
    const originRes = await userApi.getDicts('origin')
    if (originRes.code === 200) {
      origins.value = originRes.data || []
      if (origins.value.length > 0 && !formData.origin) {
        formData.origin = origins.value[0].code
      }
    }
  } catch (error) {
    console.error('加载字典数据失败:', error)
  }
}

// 搜索参数
const searchParams = reactive({
  page: 1,
  size: 10,
  status: null as number | null,
  start_time: '',
  end_time: ''
})

const dateRange = ref<[string, string] | null>(null)
const loading = ref(false)
const tableData = ref<any[]>([])
const total = ref(0)

// 统计
const statusCounts = ref({
  status1: 0,
  status2: 0,
  status3: 0
})
const totalDurians = computed(() => {
  return tableData.value.reduce((sum, item) => sum + (item.total_count || 0), 0)
})

// 对话框
const dialogVisible = ref(false)
const detailVisible = ref(false)
const uploadExcelDialogVisible = ref(false)
const isEdit = ref(false)
const submitLoading = ref(false)
const formRef = ref<FormInstance>()
const currentBatch = ref<any>(null)

const formData = reactive({
  id: null as number | null,
  batch_no: '',
  fruit_type: '',
  origin: '',
  status: 1
})

const formRules = {
  fruit_type: [{ required: true, message: '请选择果型', trigger: 'change' }]
}

// 获取列表数据
const fetchData = async () => {
  loading.value = true
  try {
    const res = await batchApi.getBatchList(searchParams)
    if (res.code === 200) {
      tableData.value = res.data.list || []
      total.value = res.data.total || 0
    }
  } catch (error) {
    console.error('获取批次列表失败:', error)
  } finally {
    loading.value = false
  }
}

// 获取统计
const fetchStats = async () => {
  try {
    // 获取所有批次统计
    const res = await batchApi.getBatchList({ page: 1, size: 100 })
    if (res.code === 200) {
      const list = res.data.list || []
      statusCounts.value = {
        status1: list.filter((b: any) => b.status === 1).length,
        status2: list.filter((b: any) => b.status === 2).length,
        status3: list.filter((b: any) => b.status === 3).length
      }
    }
  } catch (error) {
    console.error('获取统计失败:', error)
  }
}

// 搜索
const handleSearch = () => {
  searchParams.page = 1
  fetchData()
}

// 重置
const handleReset = () => {
  searchParams.page = 1
  searchParams.status = null
  searchParams.start_time = ''
  searchParams.end_time = ''
  dateRange.value = null
  fetchData()
}

// 日期变化
const handleDateChange = (val: [string, string] | null) => {
  if (val) {
    searchParams.start_time = val[0]
    searchParams.end_time = val[1]
  } else {
    searchParams.start_time = ''
    searchParams.end_time = ''
  }
  handleSearch()
}

// 分页
const handlePageChange = (page: number) => {
  searchParams.page = page
  fetchData()
}

// 打开创建对话框
const openCreateDialog = () => {
  isEdit.value = false
  formData.id = null
  formData.batch_no = ''
  formData.fruit_type = fruitTypes.value.length > 0 ? fruitTypes.value[0].code : ''
  formData.origin = origins.value.length > 0 ? origins.value[0].code : ''
  formData.status = 1
  dialogVisible.value = true
}

// 打开编辑对话框
const openEditDialog = (row: any) => {
  isEdit.value = true
  formData.id = row.id
  formData.batch_no = row.batch_no
  formData.fruit_type = row.fruit_type
  formData.origin = row.origin
  formData.status = row.status
  dialogVisible.value = true
}

// 提交表单
const submitForm = async () => {
  if (!formRef.value) return
  await formRef.value.validate()

  submitLoading.value = true
  try {
    if (isEdit.value) {
      const res = await batchApi.updateBatch(formData.id!, {
        batch_no: formData.batch_no,
        fruit_type: formData.fruit_type,
        origin: formData.origin,
        status: formData.status
      })
      if (res.code === 200) {
        ElMessage.success('更新成功')
        dialogVisible.value = false
        fetchData()
        fetchStats()
      }
    } else {
      const res = await batchApi.createBatch({
        batch_no: formData.batch_no || undefined,
        fruit_type: formData.fruit_type,
        origin: formData.origin || undefined
      })
      if (res.code === 200) {
        ElMessage.success('创建成功')
        dialogVisible.value = false
        fetchData()
        fetchStats()
      }
    }
  } catch (error) {
    console.error('操作失败:', error)
  } finally {
    submitLoading.value = false
  }
}

// 查看详情
const viewDetail = async (row: any) => {
  try {
    const res = await batchApi.getBatchDetail(row.id)
    if (res.code === 200) {
      currentBatch.value = res.data
      detailVisible.value = true
    }
  } catch (error) {
    console.error('获取详情失败:', error)
  }
}

// 完成批次
const completeBatch = async (row: any) => {
  try {
    await ElMessageBox.confirm('确定要完成此批次吗？完成后可进行归档操作。', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    const res = await batchApi.completeBatch(row.id)
    if (res.code === 200) {
      ElMessage.success('批次已完成')
      fetchData()
      fetchStats()
    }
  } catch (error: any) {
    if (error !== 'cancel') {
      console.error('操作失败:', error)
    }
  }
}

// 归档批次
const archiveBatch = async (row: any) => {
  try {
    await ElMessageBox.confirm('确定要归档此批次吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'info'
    })
    const res = await batchApi.archiveBatch(row.id)
    if (res.code === 200) {
      ElMessage.success('归档成功')
      fetchData()
      fetchStats()
    }
  } catch (error: any) {
    if (error !== 'cancel') {
      console.error('操作失败:', error)
    }
  }
}

// 删除批次
const deleteBatch = async (row: any) => {
  try {
    await ElMessageBox.confirm('确定要删除此批次吗？此操作不可恢复。', '警告', {
      confirmButtonText: '确定删除',
      cancelButtonText: '取消',
      type: 'error'
    })
    const res = await batchApi.deleteBatch([row.id])
    if (res.code === 200) {
      ElMessage.success('删除成功')
      fetchData()
      fetchStats()
    }
  } catch (error: any) {
    if (error !== 'cancel') {
      console.error('删除失败:', error)
    }
  }
}

// 打开上传Excel对话框
const openUploadExcelDialog = () => {
  uploadExcelDialogVisible.value = true
}

// 上传成功后的回调
const handleUploadSuccess = () => {
  fetchData()
  fetchStats()
}

// 对话框成功后的回调
const handleDialogSuccess = () => {
  fetchData()
  fetchStats()
}

onMounted(() => {
  loadDicts()
  fetchData()
  fetchStats()
})
</script>
