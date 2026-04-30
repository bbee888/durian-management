<template>
  <div class="min-h-screen bg-slate-50 dark:bg-slate-900 flex flex-col">
    <!-- 独立Header -->
    <header class="h-16 border-b border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-800 px-6 flex items-center justify-between sticky top-0 z-10 shadow-sm">
      <div class="flex items-center gap-4">
        <div class="bg-primary p-2 rounded-lg text-white">
          <i class="ri-calculator-line text-xl"></i>
        </div>
        <div>
          <router-link to="/" class="text-lg font-bold text-slate-900 dark:text-white hover:text-primary transition-colors">{{ t('costAccounting.title') }}</router-link>
        </div>
      </div>
      <div class="flex items-center gap-4">
        <!-- 语言切换 -->
        <LanguageSelector />

        
        <!-- User Dropdown -->
        <el-dropdown>
          <div class="flex items-center gap-3 px-3 py-2 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700 cursor-pointer transition-colors">
            <div class="w-8 h-8 rounded-full bg-primary/10 flex items-center justify-center overflow-hidden">
              <img :src="`https://picsum.photos/seed/${userInfo.username || 'default'}/100/100`" alt="User Profile" class="w-full h-full object-cover" referrerpolicy="no-referrer" />
            </div>
            <div class="hidden md:block">
              <p class="text-sm font-bold">{{ userInfo.username || '未登录' }}</p>
              <p class="text-xs text-slate-500 dark:text-slate-400">{{ userInfo.company_name || '未设置公司' }}</p>
            </div>
            <el-icon class="text-slate-400"><ArrowDown /></el-icon>
          </div>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item @click="handleProfileClick">
                <div class="flex items-center gap-2">
                  <el-icon><User /></el-icon>
                  <span>{{ t('common.profile') }}</span>
                </div>
              </el-dropdown-item>
              <el-dropdown-item divided @click="handleLogoutClick">
                <div class="flex items-center gap-2 text-red-500">
                  <el-icon><SwitchButton /></el-icon>
                  <span>{{ t('profile.logout') }}</span>
                </div>
              </el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </div>
    </header>

    <!-- 页面内容 -->
    <div class="flex-1 p-4 sm:p-6 lg:p-8">

    <div class="space-y-6">
      <!-- 汇率设置 -->
      <div class="bg-white dark:bg-slate-800 rounded shadow border border-slate-200 dark:border-slate-700 overflow-hidden">
        <div class="bg-green-700 px-4 py-3 border-b border-slate-200 dark:border-slate-700">
          <div class="flex items-center gap-2">
            <i class="ri-exchange-funds-line text-white"></i>
            <span class="font-semibold text-white">{{ t('costAccounting.exchangeRate') }}</span>
          </div>
        </div>
        <div class="p-4">
          <div class="flex flex-wrap items-center gap-4">
            <div class="flex items-center gap-2">
              <span class="text-sm text-slate-600 dark:text-slate-400">THB → CNY</span>
              <el-input-number v-model="currentMain.exchange_rate" :min="0.00" :step="0.01" :precision="2" size="default" />
            </div>
            <span class="text-sm text-slate-500 dark:text-slate-400">{{ t('costAccounting.exchangeRateHint') }}</span>
          </div>
        </div>
      </div>

      <!-- 级别数据和费用明细上下显示 -->
      <div class="space-y-6">
        <!-- 级别数据 -->
        <div>
          <GradePanel v-model="localGrades" :exchange-rate="currentMain.exchange_rate" :fee-total="totalFee" :total-weight="totalWeight" @update="handleUpdate" />
        </div>

        <!-- 费用明细 -->
        <div class="space-y-4">
          <!-- 调试：显示 totalBuyPriceTHB 的值 -->
          <!-- <div class="bg-yellow-100 p-2 text-sm">
            <strong>调试信息：</strong>totalBuyPriceTHB = {{ totalBuyPriceTHB }}, localGrades.length = {{ localGrades.length }}
          </div> -->
          <ExpensePanel 
            v-model="localExpenses" 
            :exchange-rate="currentMain.exchange_rate" 
            :total-pieces="totalPieces" 
            :total-buy-price-thb="totalBuyPriceTHB" 
            :total-weight="totalWeight"
            @calculate="handleCalculate"
            @recalculate="handleRecalculateExpenses"
          />
          
        </div>
      </div>

      <!-- 底部操作区域 -->
      <div class="mt-8 space-y-8">
        <!-- 计算按钮和费用总计 -->
        <div class="flex flex-col sm:flex-row items-stretch gap-4 overflow-hidden">
          <!-- 计算按钮 -->
          <div 
            :class="calculated ? 'sm:w-1/3' : 'w-full'"
            class="overflow-hidden shadow hover:shadow-lg transition-all duration-500 ease-in-out"
          >
            <button 
              @click="handleCalculate" 
              :disabled="!hasDataChanged"
              :class="hasDataChanged 
                ? 'bg-gradient-to-r from-[#1b5e20] to-[#2e7d32] hover:from-[#2e7d32] hover:to-[#388e3c] hover:shadow-xl cursor-pointer' 
                : 'bg-slate-300 dark:bg-slate-600 cursor-not-allowed'"
              class="w-full h-14 sm:h-24 text-white rounded-xl font-bold text-base sm:text-lg shadow transition-all duration-300 flex items-center justify-center gap-2 sm:gap-4 group relative overflow-hidden"
            >
              <span class="absolute inset-0 bg-white/10 opacity-0 group-hover:opacity-100 transition-opacity duration-300"></span>
              <i class="ri-calculator-line text-xl sm:text-2xl group-hover:scale-110 transition-transform duration-300 relative z-10"></i>
              <span class="relative z-10">{{ t('costAccounting.calculate') }}</span>
              <i class="ri-arrow-right-line text-lg sm:text-xl group-hover:translate-x-2 transition-transform duration-300 relative z-10"></i>
            </button>
          </div>

          <!-- 费用总计卡片 -->
          <div 
            v-if="calculated"
            class="w-full sm:w-2/3 bg-gradient-to-r from-[#1b5e20] to-[#2e7d32] text-white rounded-xl p-4 sm:px-6 shadow-lg transform transition-all duration-500 ease-in-out hover:shadow-2xl"
          >
            <div class="flex items-center justify-between gap-4">
              <!-- 费用总计 -->
              <div class="flex items-center gap-3">
                <div class="bg-white/20 rounded-full p-2 sm:p-3">
                  <i class="ri-money-cny-circle-line text-lg sm:text-xl"></i>
                </div>
                <div>
                  <h3 class="text-xs sm:text-sm font-semibold opacity-90">{{ t('costAccounting.totalFee') }}</h3>
                  <p class="text-xl sm:text-2xl font-black tracking-tight animate-fadeIn">¥{{ totalFee.toFixed(2) }}</p>
                </div>
              </div>
              
              <!-- 每公斤费用 -->
              <div class="flex items-center gap-3">
                <div class="bg-white/20 rounded-full p-2 sm:p-3">
                  <i class="ri-weight-line text-lg sm:text-xl"></i>
                </div>
                <div>
                  <p class="text-xs sm:text-sm opacity-80">{{ t('costAccounting.feePerKg') }}</p>
                  <p class="font-bold text-lg sm:text-xl">¥{{ feePerKg.toFixed(2) }}</p>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 操作按钮 -->
        <div class="grid grid-cols-2 gap-4">
          <button 
            @click="handleReset"
            class="group relative overflow-hidden rounded-xl font-semibold transition-all duration-300 shadow-md hover:shadow-lg bg-gradient-to-r from-red-400 to-red-500 hover:from-red-500 hover:to-red-600 text-white flex flex-row items-center justify-center gap-2 py-4 px-3"
          >
            <span class="absolute inset-0 bg-white/10 opacity-0 group-hover:opacity-100 transition-opacity duration-300"></span>
            <i class="ri-refresh-line text-xl relative z-10 group-hover:rotate-180 transition-transform duration-500"></i>
            <span class="relative z-10 text-sm font-bold tracking-wide">{{ t('costAccounting.resetToDefault') }}</span>
          </button>
          <button 
            @click="handleExport"
            class="group relative overflow-hidden rounded-xl font-semibold transition-all duration-300 shadow-md hover:shadow-lg bg-gradient-to-r from-blue-500 to-indigo-500 hover:from-blue-600 hover:to-indigo-600 text-white flex flex-row items-center justify-center gap-2 py-4 px-3"
          >
            <span class="absolute inset-0 bg-white/10 opacity-0 group-hover:opacity-100 transition-opacity duration-300"></span>
            <i class="ri-file-chart-line text-xl relative z-10 group-hover:scale-110 transition-transform duration-300"></i>
            <span class="relative z-10 text-sm font-bold tracking-wide">{{ t('costAccounting.exportCSV') }}</span>
          </button>
        </div>
      </div>
    </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Bell, User, SwitchButton, ArrowDown } from '@element-plus/icons-vue'
import { costAccountingApi, type CostMain, type CostGrade, type CostExpense } from '@/api/costAccounting'
import GradePanel from './components/GradePanel.vue'
import ExpensePanel from './components/ExpensePanel.vue'
import LanguageSelector from '@/components/LanguageSelector.vue'

const { t } = useI18n()
const router = useRouter()

const appTitle = import.meta.env.VITE_APP_TITLE || '榴莲分拣系统'

// 用户信息
const userInfo = ref<any>({
  username: '',
  company_name: '',
  contact_name: '',
  contact_phone: ''
})

// 未读消息数量
const unreadCount = ref(0)

// 加载用户信息
const loadUserInfo = () => {
  const userStr = localStorage.getItem('user-info')
  if (userStr) {
    try {
      userInfo.value = JSON.parse(userStr)
    } catch (e) {
      console.error('解析用户信息失败:', e)
    }
  }
}

// 加载未读消息数
const loadUnreadCount = async () => {
  try {
    const { userApi } = await import('@/api')
    const res: any = await userApi.getMessages({
      page: 1,
      size: 1,
      only_unread: true
    })
    unreadCount.value = res.unread_count || 0
  } catch (error) {
    console.error('加载未读消息数失败:', error)
  }
}

// 点击消息图标跳转到消息中心
const handleMessageClick = () => {
  router.push('/message-center')
}

// 处理下拉菜单项点击
const handleProfileClick = () => {
  router.push('/profile')
}

// 退出登录
const handleLogoutClick = async () => {
  try {
    // 清除本地存储
    localStorage.removeItem('auth-token')
    localStorage.removeItem('user-info')

    // 跳转到登录页
    router.push('/login')
  } catch (error) {
    console.error('退出登录失败:', error)
  }
}

onMounted(() => {
  // 加载用户信息
  loadUserInfo()
  // 加载未读消息数
  loadUnreadCount()
  // 初始化时创建一个新的成本核算单
  handleReset()
})

const currentMain = reactive<CostMain>({
  cost_name: '',
  exchange_rate: 4.48,
  status: 0
})
const localGrades = ref<CostGrade[]>([])
const localExpenses = ref<CostExpense[]>([])
const saving = ref(false)
const calculated = ref(false)

// 监控 localGrades 的变化
import { watch } from 'vue'
// watch(
//   localGrades,
//   (newVal) => {
//     console.log('[index.vue] localGrades changed:', newVal.map(g => ({
//       grade_name: g.grade_name,
//       pieces: g.pieces,
//       single_weight_kg: g.single_weight_kg,
//       buy_price_thb: g.buy_price_thb
//     })))
//   },
//   { deep: true }
// )

// 原始数据快照，用于检测数据是否有变化
const originalDataSnapshot = ref('')

const hasDataChanged = computed(() => {
  const currentData = JSON.stringify({
    exchange_rate: currentMain.exchange_rate,
    grades: localGrades.value,
    expenses: localExpenses.value
  })
  return currentData !== originalDataSnapshot.value
})

const updateDataSnapshot = () => {
  originalDataSnapshot.value = JSON.stringify({
    exchange_rate: currentMain.exchange_rate,
    grades: localGrades.value,
    expenses: localExpenses.value
  })
}

const totalWeight = computed(() => {
  return localGrades.value.reduce((sum, g) => sum + (g.pieces * g.single_weight_kg), 0)
})

const totalPieces = computed(() => {
  return localGrades.value.reduce((sum, g) => sum + g.pieces, 0)
})

const totalBuyPriceTHB = computed(() => {
  // console.log('[index.vue] totalBuyPriceTHB computing, localGrades:', localGrades.value.length)
  const result = localGrades.value.reduce((sum, g) => {
    const weight = g.pieces * g.single_weight_kg
    const gradeTotal = weight * g.buy_price_thb
    // console.log('[index.vue] Grade:', g.grade_name, {
    //   pieces: g.pieces,
    //   single_weight_kg: g.single_weight_kg,
    //   weight,
    //   buy_price_thb: g.buy_price_thb,
    //   gradeTotal
    // })
    return sum + gradeTotal
  }, 0)
  // console.log('[index.vue] totalBuyPriceTHB calculated:', result)
  return result
})

// 泰国费用小计（泰铢）
const thTotalTHB = computed(() => {
  return localExpenses.value
    .filter(e => e.expense_type === 1)
    .reduce((sum, e) => sum + (e.amount_thb || 0), 0)
})

// 重新计算增值税
const recalculateVAT = () => {
  const thailandSubtotal = thTotalTHB.value
  const rate = currentMain.exchange_rate
  
  localExpenses.value = localExpenses.value.map(expense => {
    // 增值税： (收果价总额 + 泰国费用小计) / 汇率 * 9%
    if (expense.expense_name && expense.expense_name.includes('增值税')) {
      if (rate > 0 && totalBuyPriceTHB.value > 0) {
        const totalCNY = (totalBuyPriceTHB.value + thailandSubtotal) / rate
        expense.amount_cny = parseFloat((totalCNY * 0.09).toFixed(2))
        console.log('[index.vue] 增值税重新计算:', expense.amount_cny)
      } else {
        expense.amount_cny = 0
      }
    }
    return expense
  })
}

// 监控 totalBuyPriceTHB 的变化
watch(totalBuyPriceTHB, (newVal) => {
  // console.log('[index.vue] totalBuyPriceTHB watch:', newVal)
  recalculateVAT()
})

// 监听汇率变化
watch(() => currentMain.exchange_rate, () => {
  // console.log('[index.vue] exchange_rate changed')
  recalculateVAT()
})

// 监听泰国费用小计变化
watch(thTotalTHB, () => {
  // console.log('[index.vue] thTotalTHB changed')
  recalculateVAT()
})

// 泰国费用小计（人民币）
const thTotalCNY = computed(() => {
  return thTotalTHB.value / currentMain.exchange_rate
})

// 中国费用小计
const cnTotal = computed(() => {
  return localExpenses.value
    .filter(e => e.expense_type === 2)
    .reduce((sum, e) => sum + (e.amount_cny || 0), 0)
})

// 费用总计
const totalFee = computed(() => {
  return thTotalCNY.value + cnTotal.value
})

const totalCostCNY = computed(() => {
  const gradeCost = localGrades.value.reduce((sum, g) => {
    const weight = g.pieces * g.single_weight_kg
    const thbCost = weight * g.buy_price_thb
    const cnyCost = thbCost / currentMain.exchange_rate
    return sum + cnyCost
  }, 0)

  const thFeeCNY = localExpenses.value
    .filter(e => e.expense_type === 1)
    .reduce((sum, e) => sum + (e.amount_cny || 0), 0)

  const cnFeeCNY = localExpenses.value
    .filter(e => e.expense_type === 2)
    .reduce((sum, e) => sum + (e.amount_cny || 0), 0)

  return gradeCost + thFeeCNY + cnFeeCNY
})

const costPerKg = computed(() => {
  return totalWeight.value > 0 ? totalCostCNY.value / totalWeight.value : 0
})

// 每公斤摊销费用
const feePerKg = computed(() => {
  const totalFee = localExpenses.value.reduce((sum, e) => sum + (e.amount_cny || 0), 0)
  return totalWeight.value > 0 ? totalFee / totalWeight.value : 0
})

// 泰国费用小计
const thaiExpenseTotalCNY = computed(() => {
  return localExpenses.value
    .filter(e => e.expense_type === 1)
    .reduce((sum, e) => sum + (e.amount_cny || 0), 0)
})

// 中国费用小计
const chinaExpenseTotalCNY = computed(() => {
  return localExpenses.value
    .filter(e => e.expense_type === 2)
    .reduce((sum, e) => sum + (e.amount_cny || 0), 0)
})

const handleReset = () => {
  currentMain.cost_name = ''
  currentMain.exchange_rate = 4.48
  // 添加默认级别数据
  localGrades.value = [
    {
      grade_name: '榴莲AB果',
      pieces: 0,
      single_weight_kg: 0,
      buy_price_thb: 0,
      total_weight_kg: 0,
      factory_unit_cost_cny: 0,
      factory_unit_price_cny: 0,
      domestic_actual_weight_kg: 0,
      actual_unit_price_cny: 0
    },
    {
      grade_name: '榴莲C果',
      pieces: 0,
      single_weight_kg: 0,
      buy_price_thb: 0,
      total_weight_kg: 0,
      factory_unit_cost_cny: 0,
      factory_unit_price_cny: 0,
      domestic_actual_weight_kg: 0,
      actual_unit_price_cny: 0
    },
    {
      grade_name: '榴莲D果',
      pieces: 0,
      single_weight_kg: 0,
      buy_price_thb: 0,
      total_weight_kg: 0,
      factory_unit_cost_cny: 0,
      factory_unit_price_cny: 0,
      domestic_actual_weight_kg: 0,
      actual_unit_price_cny: 0
    }
  ]
  // 添加默认费用明细
  localExpenses.value = [
    // 泰国费用
    {
      expense_type: 1,
      expense_name: '打包费',
      unit_price_thb: 0,
      amount_thb: 0,
      amount_cny: 0,
      description: '金额 = 单价 × 总件数'
    },
    {
      expense_type: 1,
      expense_name: '代办费',
      unit_price_thb: 0,
      amount_thb: 0,
      amount_cny: 0,
      description: '金额 = 单价 × 总件数'
    },
    {
      expense_type: 1,
      expense_name: '农业部检测样果',
      unit_price_thb: 0,
      amount_thb: 0,
      amount_cny: 0,
      description: '固定费用，直接输入金额'
    },
    {
      expense_type: 1,
      expense_name: '开果验肉',
      unit_price_thb: 0,
      amount_thb: 0,
      amount_cny: 0,
      description: '固定费用，直接输入金额'
    },
    {
      expense_type: 1,
      expense_name: '失水',
      unit_price_thb: 0, // 折扣率
      amount_thb: 0,
      amount_cny: 0,
      description: '金额 = 收果价总额/(1-单价) × 单价。一般小于10%'
    },
    {
      expense_type: 1,
      expense_name: '纸箱费用',
      unit_price_thb: 53,
      amount_thb: 53,
      amount_cny: 53 / 4.48,
      description: '金额 = 单价 × 总件数'
    },
    {
      expense_type: 1,
      expense_name: 'DU税费',
      unit_price_thb: 0,
      amount_thb: 5000,
      amount_cny: 5000 / 4.48,
      description: '固定费用，直接输入金额'
    },
    {
      expense_type: 1,
      expense_name: '检测费用',
      unit_price_thb: 0,
      amount_thb: 7000,
      amount_cny: 7000 / 4.48,
      description: '固定费用，直接输入金额'
    },
    {
      expense_type: 1,
      expense_name: '果标',
      unit_price_thb: 0,
      amount_thb: 0,
      amount_cny: 0,
      description: '固定费用，直接输入金额'
    },
    {
      expense_type: 1,
      expense_name: '泰国段运费',
      unit_price_thb: 0,
      amount_thb: 0,
      amount_cny: 0,
      description: '固定费用，直接输入金额'
    },
    // 中国费用
    {
      expense_type: 2,
      expense_name: '清关费',
      amount_cny: 0,
      description: '固定费用，直接输入金额'
    },
    {
      expense_type: 2,
      expense_name: '中国运费',
      amount_cny: 0,
      description: '固定费用，直接输入金额'
    },
    {
      expense_type: 2,
      expense_name: '增值税',
      amount_cny: 0,
      description: '金额 = (收果价总额(฿) + 泰国费用小计(฿)) / 汇率 × 9%'
    },
    {
      expense_type: 2,
      expense_name: '其他费用',
      amount_cny: 0,
      description: '固定费用，直接输入金额'
    }
  ]
  updateDataSnapshot()
}

const handleSave = async () => {
    saving.value = true
    try {
      // 从localStorage获取用户ID
      const userStr = localStorage.getItem('user-info')
      const userId = userStr ? JSON.parse(userStr).id : 0
      
      const data = {
        user_id: userId,
        cost_name: currentMain.cost_name || `${t('costAccounting.costSheet')} ${new Date().toLocaleDateString()}`,
        
        exchange_rate: currentMain.exchange_rate,
        total_pieces: totalPieces.value,
        total_weight_kg: totalWeight.value,
        thai_expense_total_thb: thTotalTHB.value,
        thai_expense_total_cny: thTotalCNY.value,
        china_expense_total_cny: cnTotal.value,
        total_cost_cny: totalCostCNY.value,
        cost_per_kg_cny: costPerKg.value,
        status: 0,
        grades: localGrades.value,
        expenses: localExpenses.value
      }
      
      const res = await costAccountingApi.create(data)
      if (res.code === 200) {
        Object.assign(currentMain, res.data)
        ElMessage.success(t('common.success'))
      }
    } catch (error) {
      console.error('Failed to save:', error)
    } finally {
      saving.value = false
    }
  }



const handleExport = () => {
  const headers = [t('costAccounting.exportHeaders.gradeName'), t('costAccounting.exportHeaders.pieces'), t('costAccounting.exportHeaders.singleWeight'), t('costAccounting.exportHeaders.buyPrice'), t('costAccounting.exportHeaders.totalWeight'), t('costAccounting.exportHeaders.unitCost'), t('costAccounting.exportHeaders.totalCost')]
  const rows = localGrades.value.map(g => [
    g.grade_name,
    g.pieces,
    g.single_weight_kg,
    g.buy_price_thb,
    (g.pieces * g.single_weight_kg).toFixed(2),
    ((g.pieces * g.single_weight_kg * g.buy_price_thb) / currentMain.exchange_rate / g.pieces).toFixed(2),
    ((g.pieces * g.single_weight_kg * g.buy_price_thb) / currentMain.exchange_rate).toFixed(2)
  ])

  let csv = '\uFEFF'
  csv += headers.join(',') + '\n'
  rows.forEach(row => {
    csv += row.join(',') + '\n'
  })

  const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' })
  const link = document.createElement('a')
  link.href = URL.createObjectURL(blob)
  link.download = `cost-accounting-${Date.now()}.csv`
  link.click()
}

const handleUpdate = () => {
  // 当GradePanel组件的数据发生变化时，重新计算所有相关的计算属性
  // 这里不需要做任何具体操作，因为计算属性会自动重新计算
  // 但我们可以在这里添加一些日志或其他逻辑
  console.log('GradePanel data updated, recalculating...')
}

// 重新计算费用（当ExpensePanel中的单价变化时调用）
const handleRecalculateExpenses = () => {
  console.log('[index.vue] handleRecalculateExpenses called, totalBuyPriceTHB:', totalBuyPriceTHB.value)
  
  // 直接在父组件中更新 localExpenses 中的费用
  localExpenses.value = localExpenses.value.map(expense => {
    // 打包费、代办费、纸箱费用：金额 = 单价 × 总件数
    if (['打包费', '代办费', '纸箱费用'].some(item => expense.expense_name?.includes(item))) {
      expense.amount_thb = (expense.unit_price_thb || 0) * totalPieces.value
      expense.amount_cny = expense.amount_thb / currentMain.exchange_rate
      console.log('[index.vue] 费用已更新:', expense.expense_name, {
        unit_price: expense.unit_price_thb,
        totalPieces: totalPieces.value,
        amount_thb: expense.amount_thb
      })
    }
    // 失水费用
    if (expense.expense_name && expense.expense_name.includes('失水')) {
      const lossRate = expense.unit_price_thb || 0
      if (lossRate > 0 && lossRate < 1 && totalBuyPriceTHB.value > 0) {
        expense.amount_thb = totalBuyPriceTHB.value / (1 - lossRate) * lossRate
        expense.amount_cny = expense.amount_thb / currentMain.exchange_rate
        console.log('[index.vue] 失水费用已更新:', expense.amount_thb)
      }
    }
    // 增值税： (收果价总额 + 泰国费用小计) / 汇率 * 9%
    if (expense.expense_name && expense.expense_name.includes('增值税')) {
      const thailandSubtotal = localExpenses.value
        .filter(e => e.expense_type === 1)
        .reduce((sum, e) => sum + (e.amount_thb || 0), 0)
      if (currentMain.exchange_rate > 0) {
        const totalCNY = (totalBuyPriceTHB.value + thailandSubtotal) / currentMain.exchange_rate
        expense.amount_cny = parseFloat((totalCNY * 0.09).toFixed(2))
        console.log('[index.vue] 增值税已更新:', expense.amount_cny)
      }
    }
    return expense
  })
}

const handleCalculate = async () => {
  updateDataSnapshot()
  // 验证必填项
  if (!currentMain.exchange_rate || currentMain.exchange_rate <= 0) {
    ElMessage.error('请设置有效的汇率')
    return
  }

  // 标记为已计算
  calculated.value = true

  // 保存数据到数据库
  await handleSave()
}

onMounted(() => {
  // 初始化时创建一个新的成本核算单
  handleReset()
})
</script>