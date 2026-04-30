<template>
  <div class="weight-collection-management">
    <!-- 页面标题 -->
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-800">重量采集管理</h2>
      <p class="text-sm text-gray-500 mt-1">查看所有用户的重量采集数据</p>
    </div>

    <!-- 数据表格 -->
    <div class="bg-white rounded-lg shadow">
      <div class="p-4 border-b border-gray-200">
        <div class="flex flex-wrap items-center justify-between gap-4">
          <div class="flex items-center gap-2">
            <span class="text-sm text-gray-600">日期筛选：</span>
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
        :expand-row-keys="expandedRows"
        row-key="id"
        @expand-change="handleExpandChange"
        stripe
        border
      >
        <el-table-column type="expand">
          <template #default="props">
            <div class="p-4 bg-gray-50">
              <!-- 用户信息 -->
              <div class="mb-4">
                <h4 class="font-semibold text-gray-700 mb-2">用户信息</h4>
                <div class="grid grid-cols-2 md:grid-cols-3 gap-4 text-sm">
                  <div>
                    <span class="text-gray-500">用户名：</span>
                    <span>{{ props.row.user?.username || '-' }}</span>
                  </div>
                  <div>
                    <span class="text-gray-500">公司名称：</span>
                    <span>{{ props.row.user?.company_name || '-' }}</span>
                  </div>
                </div>
              </div>

              <!-- 汇总信息 -->
              <div>
                <h4 class="font-semibold text-gray-700 mb-2">采集详情</h4>
                <div class="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                  <div>
                    <span class="text-gray-500">收货日期：</span>
                    <span>{{ props.row.receive_date }}</span>
                  </div>
                  <div>
                    <span class="text-gray-500">车牌号：</span>
                    <span>{{ props.row.license_plate }}</span>
                  </div>
                  <div>
                    <span class="text-gray-500">品种：</span>
                    <span>{{ props.row.variety_name }}</span>
                  </div>
                  <div>
                    <span class="text-gray-500">等级：</span>
                    <span>{{ props.row.grade_name }}</span>
                  </div>
                  <div>
                    <span class="text-gray-500">总重量：</span>
                    <span class="font-semibold text-primary">{{ props.row.total_weight?.toFixed(2) }} KG</span>
                  </div>
                  <div>
                    <span class="text-gray-500">创建时间：</span>
                    <span>{{ props.row.create_time }}</span>
                  </div>
                </div>
              </div>
            </div>
          </template>
        </el-table-column>

        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="receive_date" label="收货日期" width="120" />
        <el-table-column prop="license_plate" label="车牌号" width="120" />
        <el-table-column label="用户" min-width="150">
          <template #default="{ row }">
            <div>{{ row.user?.company_name || row.user?.username || '-' }}</div>
          </template>
        </el-table-column>
        <el-table-column prop="variety_name" label="品种" width="120" />
        <el-table-column prop="grade_name" label="等级" width="100" />
        <el-table-column prop="total_weight" label="总重量(KG)" width="130">
          <template #default="{ row }">
            <span class="font-semibold text-primary">{{ row.total_weight?.toFixed(2) }}</span>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="100" fixed="right">
          <template #default="{ row }">
            <el-button type="danger" size="small" text @click="handleDelete(row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>

      <!-- 分页 -->
      <div class="p-4 flex justify-end">
        <el-pagination
          v-model:current-page="currentPage"
          v-model:page-size="pageSize"
          :total="total"
          :page-sizes="[10, 20, 50, 100]"
          layout="total, sizes, prev, pager, next"
          @size-change="handleSizeChange"
          @current-change="handleCurrentChange"
        />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { adminApi } from '@/services'

interface WeightRecord {
  id: number
  user_id: number
  receive_date: string
  license_plate: string
  variety_id: number
  variety_name?: string
  grade_id: number
  grade_name?: string
  total_weight: number
  photo_url?: string
  create_time?: string
  user?: {
    id: number
    username: string
    company_name: string
  }
}

const loading = ref(false)
const tableData = ref<WeightRecord[]>([])
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(20)
const filterDate = ref<[string, string] | null>(null)
const expandedRows = ref<number[]>([])

// 加载数据
const loadData = async () => {
  loading.value = true
  try {
    const res: any = await adminApi.getWeightCollectionList({
      page: currentPage.value,
      size: pageSize.value,
      start_date: filterDate.value?.[0],
      end_date: filterDate.value?.[1],
    })

    if (res.code === 200) {
      tableData.value = res.data || []
      total.value = res.total || 0
    }
  } catch (error) {
    console.error('加载数据失败:', error)
    ElMessage.error('加载数据失败')
  } finally {
    loading.value = false
  }
}

// 处理展开行变化
const handleExpandChange = (row: WeightRecord) => {
  const index = expandedRows.value.indexOf(row.id)
  if (index > -1) {
    expandedRows.value.splice(index, 1)
  } else {
    expandedRows.value = [row.id]
  }
}

// 处理筛选变化
const handleFilterChange = () => {
  currentPage.value = 1
  loadData()
}

// 处理分页变化
const handleSizeChange = () => {
  currentPage.value = 1
  loadData()
}

const handleCurrentChange = () => {
  loadData()
}

// 删除记录
const handleDelete = (id: number) => {
  ElMessageBox.confirm('确定要删除这条记录吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    try {
      await adminApi.deleteWeightCollection(id)
      ElMessage.success('删除成功')
      loadData()
    } catch (error) {
      console.error('删除失败:', error)
      ElMessage.error('删除失败')
    }
  }).catch(() => {})
}

onMounted(() => {
  loadData()
})
</script>

<style scoped>
.weight-collection-management {
  @apply p-6;
}
</style>
