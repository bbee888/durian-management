<template>
  <div class="durian-batch-management">
    <!-- 页面标题 -->
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-800">榴莲批次管理</h2>
      <p class="text-sm text-gray-500 mt-1">查看所有榴莲批次数据</p>
    </div>

    <!-- 数据表格 -->
    <div class="bg-white rounded-lg shadow">
      <div class="p-4 border-b border-gray-200">
        <div class="flex flex-wrap items-center justify-between gap-4">
          <div class="flex flex-wrap items-center gap-3">
            <el-select
              v-model="filterOrigin"
              placeholder="产地"
              clearable
              style="width: 120px"
              @change="handleFilterChange"
            >
              <el-option
                v-for="item in originOptions"
                :key="item"
                :label="item"
                :value="item"
              />
            </el-select>
            <el-select
              v-model="filterFruitType"
              placeholder="水果类型"
              clearable
              style="width: 120px"
              @change="handleFilterChange"
            >
              <el-option label="A果" value="A" />
              <el-option label="B果" value="B" />
              <el-option label="C果" value="C" />
              <el-option label="D果" value="D" />
            </el-select>
            <el-select
              v-model="filterStatus"
              placeholder="状态"
              clearable
              style="width: 120px"
              @change="handleFilterChange"
            >
              <el-option label="进行中" :value="1" />
              <el-option label="已完成" :value="2" />
              <el-option label="已归档" :value="3" />
            </el-select>
            <el-date-picker
              v-model="filterDate"
              type="daterange"
              range-separator="至"
              start-placeholder="开始日期"
              end-placeholder="结束日期"
              value-format="YYYY-MM-DD"
              size="default"
              style="width: 260px"
              @change="handleFilterChange"
            />
          </div>
          <div class="text-sm text-gray-500">
            共 {{ total }} 条记录
          </div>
        </div>
      </div>

      <el-table
        v-loading="loading"
        :data="tableData"
        class="w-full"
        stripe
      >
        <el-table-column prop="batch_no" label="批次号" min-width="180" />
        <el-table-column prop="origin" label="产地" width="100">
          <template #default="{ row }">
            {{ row.origin || '-' }}
          </template>
        </el-table-column>
        <el-table-column prop="fruit_type" label="水果类型" width="100">
          <template #default="{ row }">
            <el-tag size="small" :type="row.fruit_type === 'A' ? 'success' : row.fruit_type === 'C' ? 'warning' : 'info'">
              {{ row.fruit_type || '-' }}果
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="total_count" label="个数" width="80" align="center" />
        <el-table-column prop="total_boxes" label="总箱数" width="80" align="center" />
        <el-table-column label="5头装箱" width="85" align="center">
          <template #default="{ row }">
            <span :class="row.box_5 > 0 ? 'text-blue-600 font-medium' : 'text-gray-400'">{{ row.box_5 }}</span>
          </template>
        </el-table-column>
        <el-table-column label="6头装箱" width="85" align="center">
          <template #default="{ row }">
            <span :class="row.box_6 > 0 ? 'text-blue-600 font-medium' : 'text-gray-400'">{{ row.box_6 }}</span>
          </template>
        </el-table-column>
        <el-table-column label="7头装箱" width="85" align="center">
          <template #default="{ row }">
            <span :class="row.box_7 > 0 ? 'text-blue-600 font-medium' : 'text-gray-400'">{{ row.box_7 }}</span>
          </template>
        </el-table-column>
        <el-table-column label="8头装箱" width="85" align="center">
          <template #default="{ row }">
            <span :class="row.box_8 > 0 ? 'text-blue-600 font-medium' : 'text-gray-400'">{{ row.box_8 }}</span>
          </template>
        </el-table-column>
        <el-table-column label="装箱类型" width="100" align="center">
          <template #default="{ row }">
            <el-tag v-if="row.packing_type === 'large'" size="small" type="danger">大箱</el-tag>
            <el-tag v-else-if="row.packing_type === 'small'" size="small" type="success">小箱</el-tag>
            <el-tag v-else-if="row.packing_type === 'mixed'" size="small" type="warning">混合</el-tag>
            <span v-else class="text-gray-400">-</span>
          </template>
        </el-table-column>
        <el-table-column label="重量误差" width="100" align="center">
          <template #default="{ row }">
            <span v-if="row.weight_error > 0" class="text-orange-600 font-medium">{{ row.weight_error }}kg</span>
            <span v-else class="text-gray-400">-</span>
          </template>
        </el-table-column>
        <el-table-column label="当前状态" width="100" align="center">
          <template #default="{ row }">
            <el-tag size="small" :type="row.status === 1 ? 'warning' : row.status === 2 ? 'success' : 'info'">
              {{ statusMap[row.status] || '未知' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="user" label="所属用户" width="120">
          <template #default="{ row }">
            {{ row.user?.company_name || row.user?.username || '-' }}
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="创建时间" width="170" />
        <el-table-column label="操作" width="150" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="handleDetail(row)">详情</el-button>
            <el-button type="danger" link size="small" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>

      <!-- 分页 -->
      <div class="p-4 flex justify-end">
        <el-pagination
          v-model:current-page="currentPage"
          v-model:page-size="pageSize"
          :page-sizes="[10, 20, 50, 100]"
          :total="total"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="handleSizeChange"
          @current-change="handlePageChange"
        />
      </div>
    </div>

    <!-- 详情弹窗 -->
    <el-dialog
      v-model="detailVisible"
      title="批次详情"
      width="80%"
      destroy-on-close
    >
      <div v-if="detailData" v-loading="detailLoading">
        <!-- 基本信息 -->
        <div class="mb-6 p-4 bg-gray-50 rounded-lg">
          <h4 class="font-semibold text-gray-700 mb-3">基本信息</h4>
          <div class="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
            <div>
              <span class="text-gray-500">批次号：</span>
              <span class="font-medium">{{ detailData.batch_no }}</span>
            </div>
            <div>
              <span class="text-gray-500">产地：</span>
              <span class="font-medium">{{ detailData.origin || '-' }}</span>
            </div>
            <div>
              <span class="text-gray-500">水果类型：</span>
              <span class="font-medium">{{ detailData.fruit_type }}果</span>
            </div>
            <div>
              <span class="text-gray-500">状态：</span>
              <el-tag size="small" :type="detailData.status === 1 ? 'warning' : detailData.status === 2 ? 'success' : 'info'">
                {{ statusMap[detailData.status] || '未知' }}
              </el-tag>
            </div>
            <div>
              <span class="text-gray-500">榴莲数：</span>
              <span class="font-medium">{{ detailData.durian_count }}</span>
            </div>
            <div>
              <span class="text-gray-500">总箱数：</span>
              <span class="font-medium">{{ detailData.total_boxes }}</span>
            </div>
            <div>
              <span class="text-gray-500">5头：</span>
              <span class="font-medium">{{ detailData.box_5 }}</span>
              <span class="text-gray-400 ml-1">6头：</span>
              <span class="font-medium">{{ detailData.box_6 }}</span>
              <span class="text-gray-400 ml-1">7头：</span>
              <span class="font-medium">{{ detailData.box_7 }}</span>
              <span class="text-gray-400 ml-1">8头：</span>
              <span class="font-medium">{{ detailData.box_8 }}</span>
            </div>
            <div>
              <span class="text-gray-500">创建时间：</span>
              <span class="font-medium">{{ detailData.created_at }}</span>
            </div>
          </div>
          <div v-if="detailData.user" class="mt-3 text-sm">
            <span class="text-gray-500">所属用户：</span>
            <span class="font-medium">{{ detailData.user.company_name || detailData.user.username }}</span>
          </div>
        </div>

        <!-- 榴莲列表 -->
        <div class="mb-6">
          <h4 class="font-semibold text-gray-700 mb-3">榴莲列表 ({{ detailData.durians?.length || 0 }})</h4>
          <el-table :data="detailData.durians" max-height="300" stripe size="small">
            <el-table-column prop="serial_no" label="编号" min-width="140" />
            <el-table-column prop="weight" label="重量(kg)" width="100" align="center">
              <template #default="{ row }">
                {{ (row.weight / 1000).toFixed(2) }}
              </template>
            </el-table-column>
            <el-table-column prop="status" label="状态" width="90" align="center">
              <template #default="{ row }">
                <el-tag size="small" :type="durianStatusType(row.status)">{{ durianStatusMap[row.status] || '未知' }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="created_at" label="创建时间" width="160" />
          </el-table>
        </div>

        <!-- 装箱组列表 -->
        <div>
          <h4 class="font-semibold text-gray-700 mb-3">装箱组 ({{ detailData.packing_groups?.length || 0 }})</h4>
          <el-table :data="detailData.packing_groups" max-height="300" stripe size="small">
            <el-table-column prop="group_no" label="箱号" width="80" align="center" />
            <el-table-column prop="count" label="装箱数" width="80" align="center">
              <template #default="{ row }">
                {{ row.count }}头装
              </template>
            </el-table-column>
            <el-table-column prop="actual_weight" label="总重量(kg)" width="110" align="center">
              <template #default="{ row }">
                {{ row.actual_weight?.toFixed(2) }}
              </template>
            </el-table-column>
            <el-table-column prop="is_packed" label="状态" width="90" align="center">
              <template #default="{ row }">
                <el-tag size="small" :type="row.is_packed ? 'success' : 'warning'">{{ row.is_packed ? '已封箱' : '待封箱' }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="created_at" label="创建时间" width="160" />
          </el-table>
        </div>
      </div>
      <template #footer>
        <el-button @click="detailVisible = false">关闭</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { adminApi } from '@/services'

// 筛选条件
const filterOrigin = ref('')
const filterFruitType = ref('')
const filterStatus = ref<number | string>('')
const filterDate = ref<string[]>([])

// 产地选项
const originOptions = ref<string[]>([])

// 表格数据
const tableData = ref<any[]>([])
const loading = ref(false)
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(20)

// 详情
const detailVisible = ref(false)
const detailData = ref<any>(null)
const detailLoading = ref(false)

// 状态映射
const statusMap: Record<number, string> = {
  1: '进行中',
  2: '已完成',
  3: '已归档'
}

const durianStatusMap: Record<number, string> = {
  1: '待分拣',
  2: '分拣中',
  3: '已装箱',
  4: '已封箱'
}

const durianStatusType = (status: number) => {
  const map: Record<number, string> = {
    1: 'info',
    2: 'warning',
    3: 'success',
    4: 'success'
  }
  return map[status] || 'info'
}

// 获取产地选项
const fetchOrigins = async () => {
  try {
    const res: any = await adminApi.getDurianBatchOrigins()
    if (res.code === 200) {
      originOptions.value = res.data || []
    }
  } catch (error) {
    console.error('获取产地选项失败:', error)
  }
}

// 获取列表
const fetchList = async () => {
  loading.value = true
  try {
    const params: any = {
      page: currentPage.value,
      size: pageSize.value
    }
    if (filterOrigin.value) params.origin = filterOrigin.value
    if (filterFruitType.value) params.fruit_type = filterFruitType.value
    if (filterStatus.value !== '' && filterStatus.value !== null) params.status = filterStatus.value
    if (filterDate.value && filterDate.value.length === 2) {
      params.start_date = filterDate.value[0]
      params.end_date = filterDate.value[1]
    }

    const res: any = await adminApi.getDurianBatchList(params)
    if (res.code === 200) {
      tableData.value = res.data || []
      total.value = res.total || 0
    }
  } catch (error) {
    console.error('获取批次列表失败:', error)
  } finally {
    loading.value = false
  }
}

// 筛选变化
const handleFilterChange = () => {
  currentPage.value = 1
  fetchList()
}

// 分页
const handleSizeChange = () => {
  currentPage.value = 1
  fetchList()
}

const handlePageChange = () => {
  fetchList()
}

// 查看详情
const handleDetail = async (row: any) => {
  detailVisible.value = true
  detailLoading.value = true
  detailData.value = null
  try {
    const res: any = await adminApi.getDurianBatchById(row.id)
    if (res.code === 200) {
      detailData.value = res.data
    }
  } catch (error) {
    console.error('获取批次详情失败:', error)
    ElMessage.error('获取详情失败')
  } finally {
    detailLoading.value = false
  }
}

// 删除
const handleDelete = async (row: any) => {
  try {
    await ElMessageBox.confirm(
      `确定要删除批次 "${row.batch_no}" 吗？此操作将同时删除该批次下的所有榴莲数据（共 ${row.total_count} 个），且不可恢复！`,
      '确认删除',
      {
        confirmButtonText: '确定删除',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )

    const res: any = await adminApi.deleteDurianBatch(row.id)
    if (res.code === 200) {
      ElMessage.success(res.message || '删除成功')
      fetchList()
    }
  } catch (error: any) {
    if (error !== 'cancel') {
      console.error('删除失败:', error)
      ElMessage.error('删除失败')
    }
  }
}

onMounted(() => {
  fetchOrigins()
  fetchList()
})
</script>
