<template>
  <div class="cost-accounting-management">
    <!-- 页面标题 -->
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-800">成本核算管理</h2>
      <p class="text-sm text-gray-500 mt-1">查看所有用户的成本核算数据</p>
    </div>

  <!-- 数据表格 -->
    <div class="bg-white rounded-lg shadow">
      <div class="p-4 border-b border-gray-200">
        <div class="flex flex-wrap items-center justify-between gap-4">
          <div class="flex flex-wrap items-center gap-3">
            <el-input
              v-model="filterKeyword"
              placeholder="用户名/公司名"
              clearable
              style="width: 160px"
              @clear="handleFilterChange"
              @keyup.enter="handleFilterChange"
            >
              <template #prefix>
                <i class="ri-search-line"></i>
              </template>
            </el-input>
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
        :row-class-name="tableRowClassName"
        class="w-full"
      >
        <!-- 展开行内容 -->
        <el-table-column type="expand" width="50">
          <template #default="{ row }">
            <div class="p-4 bg-gray-50">
              <!-- 用户信息 -->
              <div class="mb-4 p-3 bg-white rounded border">
                <h4 class="font-semibold text-gray-700 mb-2">
                  <i class="ri-user-line mr-1"></i>用户信息
                </h4>
                <div class="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                  <div>
                    <span class="text-gray-500">用户名：</span>
                    <span class="font-medium">{{ row.user?.username || '-' }}</span>
                  </div>
                  <div>
                    <span class="text-gray-500">公司名称：</span>
                    <span class="font-medium">{{ row.user?.company_name || '-' }}</span>
                  </div>
                  <div>
                    <span class="text-gray-500">创建时间：</span>
                    <span class="font-medium">{{ row.create_at || '-' }}</span>
                  </div>
                  <div>
                    <span class="text-gray-500">汇率：</span>
                    <span class="font-medium">{{ row.exchange_rate }}</span>
                  </div>
                </div>
              </div>

              <!-- 级别数据 -->
              <div class="mb-4">
                <h4 class="font-semibold text-gray-700 mb-2">
                  <i class="ri-line-chart-line mr-1"></i>级别数据
                </h4>
                <el-table :data="row.grades || []" size="small" border>
                  <el-table-column prop="grade_name" label="级别名称" min-width="120" />
                  <el-table-column prop="pieces" label="件数" width="80" align="center" />
                  <el-table-column prop="single_weight_kg" label="单件净重(KG)" width="120" align="right">
                    <template #default="{ row }">
                      {{ row.single_weight_kg?.toFixed(2) }}
                    </template>
                  </el-table-column>
                  <el-table-column prop="buy_price_thb" label="收果价(THB/KG)" width="130" align="right">
                    <template #default="{ row }">
                      {{ row.buy_price_thb?.toFixed(2) }}
                    </template>
                  </el-table-column>
                  <el-table-column prop="total_weight_kg" label="总净重(KG)" width="110" align="right">
                    <template #default="{ row }">
                      {{ (row.total_weight_kg || 0).toFixed(2) }}
                    </template>
                  </el-table-column>
                  <el-table-column prop="total_buy_price_thb" label="收果总价(THB)" width="130" align="right">
                    <template #default="{ row }">
                      {{ (row.total_buy_price_thb || 0).toFixed(2) }}
                    </template>
                  </el-table-column>
                  <el-table-column prop="domestic_actual_weight_kg" label="国内净重(KG)" width="120" align="right">
                    <template #default="{ row }">
                      {{ (row.domestic_actual_weight_kg || 0).toFixed(2) }}
                    </template>
                  </el-table-column>
                  <el-table-column prop="actual_unit_price_cny" label="实际单价(CNY)" width="120" align="right">
                    <template #default="{ row }">
                      {{ (row.actual_unit_price_cny || 0).toFixed(2) }}
                    </template>
                  </el-table-column>
                </el-table>
              </div>

              <!-- 费用明细 -->
              <div class="mb-4">
                <h4 class="font-semibold text-gray-700 mb-2">
                  <i class="ri-money-cny-box-line mr-1"></i>费用明细
                </h4>
                <el-table :data="row.expenses || []" size="small" border>
                  <el-table-column prop="expense_name" label="费用名称" min-width="120" />
                  <el-table-column prop="expense_type" label="费用类型" width="100" align="center">
                    <template #default="{ row }">
                      <el-tag :type="row.expense_type === 1 ? 'warning' : 'success'" size="small">
                        {{ row.expense_type === 1 ? '泰国费用' : '中国费用' }}
                      </el-tag>
                    </template>
                  </el-table-column>
                  <el-table-column prop="unit_price_thb" label="单价(THB)" width="110" align="right">
                    <template #default="{ row }">
                      {{ (row.unit_price_thb || 0).toFixed(2) }}
                    </template>
                  </el-table-column>
                  <el-table-column prop="amount_thb" label="金额(THB)" width="120" align="right">
                    <template #default="{ row }">
                      {{ (row.amount_thb || 0).toFixed(2) }}
                    </template>
                  </el-table-column>
                  <el-table-column prop="amount_cny" label="金额(CNY)" width="120" align="right">
                    <template #default="{ row }">
                      {{ (row.amount_cny || 0).toFixed(2) }}
                    </template>
                  </el-table-column>
                  <el-table-column prop="remark" label="备注" min-width="120" show-overflow-tooltip />
                </el-table>
              </div>

              <!-- 汇总信息 -->
              <div class="p-3 bg-white rounded border">
                <h4 class="font-semibold text-gray-700 mb-2">
                  <i class="ri-bar-chart-box-line mr-1"></i>汇总信息
                </h4>
                <div class="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-6 gap-4 text-sm">
                  <div>
                    <span class="text-gray-500">总件数：</span>
                    <span class="font-medium">{{ row.total_pieces || 0 }}</span>
                  </div>
                  <div>
                    <span class="text-gray-500">总重量(KG)：</span>
                    <span class="font-medium">{{ (row.total_weight_kg || 0).toFixed(2) }}</span>
                  </div>
                  <div>
                    <span class="text-gray-500">泰国费用(THB)：</span>
                    <span class="font-medium">{{ (row.thai_expense_total_thb || 0).toFixed(2) }}</span>
                  </div>
                  <div>
                    <span class="text-gray-500">泰国费用(CNY)：</span>
                    <span class="font-medium">¥{{ (row.thai_expense_total_cny || 0).toFixed(2) }}</span>
                  </div>
                  <div>
                    <span class="text-gray-500">中国费用(CNY)：</span>
                    <span class="font-medium">¥{{ (row.china_expense_total_cny || 0).toFixed(2) }}</span>
                  </div>
                  <div>
                    <span class="text-gray-500">总成本(CNY)：</span>
                    <span class="font-bold text-red-600">¥{{ (row.total_cost_cny || 0).toFixed(2) }}</span>
                  </div>
                  <div>
                    <span class="text-gray-500">每公斤成本(CNY)：</span>
                    <span class="font-bold text-blue-600">¥{{ (row.cost_per_kg_cny || 0).toFixed(2) }}</span>
                  </div>
                </div>
              </div>
            </div>
          </template>
        </el-table-column>

        <!-- 主表字段 -->
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="cost_name" label="核算名称" width="200">
          <template #default="{ row }">
            <span class="font-medium">{{ row.cost_name || `核算单 #${row.id}` }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="user.username" label="用户名">
          <template #default="{ row }">
            <span>{{ row.user?.username || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="user.company_name" label="公司">
          <template #default="{ row }">
            <span>{{ row.user?.company_name || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="exchange_rate" label="汇率" align="right">
          <template #default="{ row }">
            {{ row.exchange_rate?.toFixed(4) || '4.48' }}
          </template>
        </el-table-column>
        <el-table-column prop="total_pieces" label="件数" align="center" />
        <el-table-column prop="total_weight_kg" label="总重量(KG)" align="right">
          <template #default="{ row }">
            {{ (row.total_weight_kg || 0).toFixed(2) }}
          </template>
        </el-table-column>
        <el-table-column prop="total_cost_cny" label="总成本(CNY)" align="right">
          <template #default="{ row }">
            <span class="font-semibold text-red-600">¥{{ (row.total_cost_cny || 0).toFixed(2) }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="cost_per_kg_cny" label="每公斤成本" align="right">
          <template #default="{ row }">
            <span class="font-semibold text-blue-600">¥{{ (row.cost_per_kg_cny || 0).toFixed(2) }}</span>
          </template>
        </el-table-column>
        <!-- <el-table-column prop="status" label="状态" width="90" align="center">
          <template #default="{ row }">
            <el-tag :type="row.status === 1 ? 'success' : 'warning'" size="small">
              {{ row.status === 1 ? '已提交' : '草稿' }}
            </el-tag>
          </template>
        </el-table-column> -->
        <el-table-column prop="create_at" label="创建时间" width="200">
          <template #default="{ row }">
            {{ row.create_at || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="100" fixed="right">
          <template #default="{ row }">
            <el-popconfirm
              title="确定要删除这条成本核算记录吗？"
              @confirm="handleDelete(row.id)"
            >
              <template #reference>
                <el-button type="danger" size="small" text>删除</el-button>
              </template>
            </el-popconfirm>
          </template>
        </el-table-column>
      </el-table>

      <!-- 分页 -->
      <div class="p-4 border-t border-gray-200 flex justify-end">
        <el-pagination
          v-model:current-page="currentPage"
          v-model:page-size="pageSize"
          :page-sizes="[10, 20, 50, 100]"
          :total="total"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="handleSizeChange"
          @current-change="handleCurrentChange"
        />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { adminApi } from '@/services'

// 类型定义
interface CostGrade {
  id?: number
  grade_name: string
  pieces: number
  single_weight_kg: number
  buy_price_thb: number
  total_weight_kg?: number
  total_buy_price_thb?: number
  factory_unit_cost_cny?: number
  factory_unit_price_cny?: number
  domestic_actual_weight_kg?: number
  actual_unit_price_cny?: number
}

interface CostExpense {
  id?: number
  expense_type: number
  expense_name: string
  unit_price_thb?: number
  quantity?: number
  amount_thb?: number
  amount_cny?: number
  remark?: string
}

interface CostMain {
  id: number
  user_id?: number
  cost_name?: string
  exchange_rate?: number
  total_pieces?: number
  total_weight_kg?: number
  thai_expense_total_thb?: number
  thai_expense_total_cny?: number
  china_expense_total_cny?: number
  total_cost_cny?: number
  cost_per_kg_cny?: number
  status?: number
  create_at?: string
  user?: {
    id?: number
    username?: string
    company_name?: string
  }
  grades?: CostGrade[]
  expenses?: CostExpense[]
}

// 状态
const loading = ref(false)
const tableData = ref<CostMain[]>([])
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(20)
const filterDate = ref<[string, string] | null>(null)
const filterKeyword = ref('')
const expandedRows = ref<number[]>([])

// 加载数据
const loadData = async () => {
  loading.value = true
  try {
    const res: any = await adminApi.getCostAccountingList({
      page: currentPage.value,
      size: pageSize.value,
      start_date: filterDate.value?.[0],
      end_date: filterDate.value?.[1],
      keyword: filterKeyword.value,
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

// 处理展开行变化
const handleExpandChange = (row: CostMain) => {
  const index = expandedRows.value.indexOf(row.id)
  if (index > -1) {
    expandedRows.value.splice(index, 1)
  } else {
    expandedRows.value.push(row.id)
  }
}

// 表格行样式
const tableRowClassName = ({ row }: { row: CostMain }) => {
  return row.status === 1 ? 'submitted-row' : 'draft-row'
}

// 删除记录
const handleDelete = async (id: number) => {
  try {
    const res: any = await adminApi.deleteCostAccounting(id)
    if (res.code === 200) {
      ElMessage.success('删除成功')
      loadData()
    }
  } catch (error) {
    console.error('删除失败:', error)
    ElMessage.error('删除失败')
  }
}

// 初始化
onMounted(() => {
  loadData()
})
</script>

<style scoped>
.cost-accounting-management {
  padding: 20px;
}

/* 展开行样式 */
:deep(.el-table__expanded-cell) {
  padding: 0 !important;
}

:deep(.draft-row) {
  background-color: #fafafa;
}

:deep(.submitted-row) {
  background-color: #f0f9ff;
}

/* 表格样式 */
:deep(.el-table) {
  font-size: 13px;
}

:deep(.el-table th) {
  background-color: #f5f7fa;
  color: #606266;
  font-weight: 600;
}

:deep(.el-table td) {
  padding: 8px 0;
}
</style>
