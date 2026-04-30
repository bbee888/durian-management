<template>
  <div class="bg-white dark:bg-slate-800 rounded shadow border border-slate-200 dark:border-slate-700 overflow-hidden">
    <div class="bg-green-200 px-4 py-3 border-b border-slate-200 dark:border-slate-700 flex items-center justify-between">
      <div class="flex items-center gap-2">
        <i class="ri-wallet-line text-slate-900"></i>
        <span class="font-semibold text-slate-900 dark:text-white">{{ t('costAccounting.expenseDetails') }}</span>
      </div>
    </div>
    <div class="p-4">
      <!-- 泰国费用和中国费用并排显示 -->
      <div class="grid md:grid-cols-3 gap-6">
        <!-- 泰国费用 -->
        <div class="md:col-span-2 space-y-4">
          <div class="bg-green-100 px-4 py-3 border-b border-slate-200 dark:border-slate-700 flex items-center justify-between cursor-pointer" @click="thExpanded = !thExpanded">
            <div class="flex items-center gap-2">
              <span class="font-medium text-slate-700 dark:text-slate-300">{{ t('costAccounting.thailandFee') }}</span>
              <span class="text-sm text-slate-400">(THB)</span>
            </div>
            <div class="flex items-center gap-2">
              <el-button type="primary" size="small" @click.stop="handleAdd('th')">
                <i class="ri-add-line mr-1"></i>{{ t('common.add') }}
              </el-button>
              <el-icon :class="{ 'rotate-180': thExpanded }" class="transition-transform duration-300 text-slate-500">
                <ArrowDown />
              </el-icon>
            </div>
          </div>
          <!-- 泰国费用列标题 (仅PC端显示) -->
          <div v-if="thExpanded" class="hidden md:grid gap-3 mb-2 px-3" style="grid-template-columns: 1fr 1fr 1fr 1fr 60px;">
            <div class="text-slate-600 dark:text-slate-400 text-center">{{ t('costAccounting.expenseItem') }}</div>
            <div class="text-slate-600 dark:text-slate-400 text-center">{{ t('costAccounting.unitPriceTHB') }}</div>
            <div class="text-slate-600 dark:text-slate-400 text-center">{{ t('costAccounting.amountTHB') }}</div>
            <div class="text-slate-600 dark:text-slate-400 text-center">{{ t('costAccounting.equivalentCNY') }}</div>
            <div class="text-slate-600 dark:text-slate-400 text-center">{{ t('common.operation') }}</div>
          </div>
          <div v-if="thExpanded" class="space-y-3">
            <!-- PC端显示 -->
            <div v-for="(expense, index) in thailandExpenses" :key="`th-${index}`" 
                 class="hidden md:grid gap-3 bg-slate-50 dark:bg-slate-700/50 rounded-lg p-3 items-center" style="grid-template-columns: 1fr 1fr 1fr 1fr 60px;">
              <div class="flex items-center gap-2">
                <el-input v-model="expense.expense_name"  class="w-full" @change="handleExpenseNameChange" />
                <el-tooltip :content="expense.description || t('costAccounting.pleaseEnterExpenseInfo')" placement="top" effect="light">
                  <el-icon color="#666" class="cursor-pointer">
                    <Warning />
                  </el-icon>
                </el-tooltip>
              </div>
              <div class="flex items-center gap-2 justify-center">
                <template v-if="['农业部检测样果', '开果验肉', 'DU税费', '检测费用', '果标', '泰国段运费'].some(item => expense.expense_name.includes(item))">
                  <span class="text-slate-400">——</span>
                </template>
                <template v-else>
                  <el-input-number 
                    v-model="expense.unit_price_thb" 
                    :min="0"
                    :max="expense.expense_name.includes('失水') ? 0.1 : undefined" 
                    :step="expense.expense_name.includes('失水') ? 0.01 : 0.1" 
                    :precision="2"  
                    controls-position="right" 
                    @change="handleThAmountChange(expense)"
                  />
                </template>
              </div>
              <div class="flex items-center justify-center gap-2">
                <el-input-number 
                  v-model="expense.amount_thb" 
                  :min="0" 
                  :step="0.1" 
                  :precision="2"  
                  controls-position="right" 
                  @change="handleThAmountChange(expense)"
                  :disabled="['打包费', '代办费', '失水', '纸箱费用'].some(item => expense.expense_name.includes(item))"
                />
              </div>
              <div class="flex items-center justify-center gap-2">
                <span class="text-sm font-medium text-green-500">¥{{ ((expense.amount_thb || 0) / exchangeRate).toFixed(2) }}</span>
              </div>
              <div class="flex items-center justify-center">
                <el-button  type="danger" size="small" circle @click="handleDelete('th', index)">
                  <i class="ri-delete-bin-line"></i>
                </el-button>
              </div>
            </div>
            <!-- 移动端显示 -->
            <div v-for="(expense, index) in thailandExpenses" :key="`th-mobile-${index}`" 
                 class="md:hidden bg-slate-50 dark:bg-slate-700/50 rounded-lg p-3 space-y-3">
              <div class="flex items-center gap-2">
                <el-input v-model="expense.expense_name"  class="w-full" @change="handleExpenseNameChange" />
                <el-tooltip :content="expense.description || t('costAccounting.pleaseEnterExpenseInfo')" placement="top">
                  <el-icon color="#666" class="cursor-pointer">
                    <Warning />
                  </el-icon>
                </el-tooltip>
              </div>
              <div class="grid grid-cols-2 gap-3">
                <div class="space-y-1">
                  <label class="text-xs text-slate-500 dark:text-slate-400">{{ t('costAccounting.unitPriceTHB') }}</label>
                  <template v-if="['农业部检测样果', '开果验肉', 'DU税费', '检测费用', '果标', '泰国段运费'].some(item => expense.expense_name.includes(item))">
                    <div class="flex items-center h-8 bg-slate-100 dark:bg-slate-700/50 justify-center">
                      <span class="text-slate-400">--</span>
                    </div>
                  </template>
                  <template v-else>
                    <el-input-number 
                      v-model="expense.unit_price_thb" 
                      :min="0" 
                      :max="expense.expense_name.includes('失水') ? 0.1 : undefined" 
                      :step="expense.expense_name.includes('失水') ? 0.01 : 0.1" 
                      :precision="2"  
                      controls-position="right" 
                      @change="handleThAmountChange(expense)"
                      class="w-full"
                    />
                  </template>
                </div>
                <div class="space-y-1">
                  <label class="text-xs text-slate-500 dark:text-slate-400">{{ t('costAccounting.amountTHB') }}</label>
                  <el-input-number 
                    v-model="expense.amount_thb" 
                    :min="0" 
                    :step="0.1" 
                    :precision="2"  
                    controls-position="right" 
                    @change="handleThAmountChange(expense)"
                    :disabled="['打包费', '代办费', '失水', '纸箱费用'].some(item => expense.expense_name.includes(item))"
                    class="w-full"
                  />
                </div>
              </div>
              <div class="flex justify-between items-center">
                <div class="flex items-center justify-start gap-2">
                  <label class="text-xs text-slate-500 dark:text-slate-400 block mb-1">{{ t('costAccounting.equivalentCNY') }}</label>
                  <span class="text-sm font-medium text-green-500">¥{{ ((expense.amount_thb || 0) / exchangeRate).toFixed(2) }}</span>
                </div>
                <el-button  type="danger" size="small" circle @click="handleDelete('th', index)">
                  <i class="ri-delete-bin-line"></i>
                </el-button>
              </div>
            </div>
            <div v-if="thailandExpenses.length === 0" class="text-center py-4 text-sm text-slate-400">
              {{ t('costAccounting.noFees') }}
            </div>
            <!-- 泰国费用小计 -->
            <div v-else>
              <!-- PC端显示 -->
              <div v-if="thExpanded" class="hidden md:grid gap-3 text-sm pt-2 border-t border-slate-200 dark:border-slate-700 items-center" style="grid-template-columns: 1fr 1fr 1fr 1fr 60px;">
                <div class="text-slate-600 dark:text-slate-400 font-semibold">{{ t('costAccounting.subtotal') }}</div>
                <div></div>
                <div class="flex items-center justify-center gap-2">
                  <span class="text-slate-600 dark:text-slate-400">฿</span>
                  <span class="font-bold text-accent">{{ thTotalTHB.toFixed(2) }}</span>
                </div>
                <div class="flex items-center justify-center gap-2">
                  <span class="font-bold text-green-500">¥{{ thTotalCNY.toFixed(2) }}</span>
                </div>
                <div></div>
              </div>
              <!-- 移动端显示 -->
              <div class="md:hidden text-sm pt-2 border-t border-slate-200 dark:border-slate-700">
                <div class="font-semibold text-slate-600 dark:text-slate-400 mb-2">{{ t('costAccounting.subtotal') }}</div>
                <div class="grid grid-cols-2 gap-3">
                  <div class="flex items-center gap-2">
                    <span class="text-slate-600 dark:text-slate-400">฿</span>
                    <span class="font-bold text-accent">{{ thTotalTHB.toFixed(2) }}</span>
                  </div>
                  <div class="flex items-center gap-2">
                    <span class="font-bold text-green-500">¥{{ thTotalCNY.toFixed(2) }}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 中国费用 -->
        <div class="md:col-span-1 space-y-4">
          <div class="bg-green-200 px-4 py-3 border-b border-slate-200 dark:border-slate-700 flex items-center justify-between cursor-pointer" @click="cnExpanded = !cnExpanded">
            <div class="flex items-center gap-2">
              <span class="font-medium text-slate-700 dark:text-slate-300">{{ t('costAccounting.chinaFee') }}</span>
              <span class="text-sm text-slate-400">(CNY)</span>
            </div>
            <div class="flex items-center gap-2">
              <el-button type="primary" size="small" @click.stop="handleAdd('cn')">
                <i class="ri-add-line mr-1"></i>{{ t('common.add') }}
              </el-button>
              <el-icon :class="{ 'rotate-180': cnExpanded }" class="transition-transform duration-300 text-slate-500">
                <ArrowDown />
              </el-icon>
            </div>
          </div>
          <!-- 中国费用列标题 (仅PC端显示) -->
          <div v-if="cnExpanded" class="hidden md:grid gap-3 mb-2 px-3" style="grid-template-columns: 1fr 1fr 60px;">
            <div class="text-slate-600 dark:text-slate-400 text-center">{{ t('costAccounting.expenseItem') }}</div>
            <div class="text-slate-600 dark:text-slate-400 text-center">{{ t('costAccounting.amountCNY') }}</div>
            <div class="text-slate-600 dark:text-slate-400 text-center">{{ t('common.operation') }}</div>
          </div>
          <div v-if="cnExpanded" class="space-y-3">
            <!-- PC端显示 -->
            <div v-for="(expense, index) in chinaExpenses" :key="`cn-${index}`"
                 class="hidden md:grid gap-3 bg-slate-50 dark:bg-slate-700/50 rounded-lg p-3 items-center" style="grid-template-columns: 1fr 1fr 60px;">
              <div class="flex items-center justify-center gap-2">
                <el-input v-model="expense.expense_name"  class="w-full" @change="handleExpenseNameChange" />
                <el-tooltip :content="expense.description || t('costAccounting.pleaseEnterExpenseInfo')" placement="top">
                  <el-icon color="#666" class="cursor-pointer">
                    <Warning />
                  </el-icon>
                </el-tooltip>
              </div>
              <div class="flex items-center justify-center gap-2">

                <el-input-number 
                  v-model="expense.amount_cny" 
                  :min="0" 
                  :step="1"  
                  controls-position="right" 
                  :disabled="expense.expense_name.includes('增值税')"
                  @change="$emit('update')"
                />
              </div>
              <div class="flex items-center justify-center">
                <el-button  type="danger" size="small" circle @click="handleDelete('cn', index)">
                  <i class="ri-delete-bin-line"></i>
                </el-button>
              </div>
            </div>
            <!-- 移动端显示 -->
            <div v-for="(expense, index) in chinaExpenses" :key="`cn-mobile-${index}`"
                 class="md:hidden bg-slate-50 dark:bg-slate-700/50 rounded-lg p-3 flex items-center gap-2">
              <div class="flex-1 min-w-0">
                <div class="flex items-center gap-1">
                  <el-input v-model="expense.expense_name"  class="w-full" @change="handleExpenseNameChange" />
                  <el-tooltip :content="expense.description || t('costAccounting.pleaseEnterExpenseInfo')" placement="top">
                    <el-icon color="#666" class="cursor-pointer">
                    <Warning />
                  </el-icon>
                  </el-tooltip>
                </div>
              </div>
              <div class="flex-1 min-w-0">
                  <el-input-number 
                    v-model="expense.amount_cny" 
                    :min="0" 
                    :step="1"  
                    controls-position="right" 
                    :disabled="expense.expense_name.includes('增值税')"
                    @change="$emit('update')" 
                    class="w-full"
                  />
              </div>
              <div class="flex-shrink-0">
                <el-button  type="danger" size="small" circle @click="handleDelete('cn', index)">
                  <i class="ri-delete-bin-line"></i>
                </el-button>
              </div>
            </div>
            <div v-if="chinaExpenses.length === 0" class="text-center py-4 text-sm text-slate-400">
              {{ t('costAccounting.noFees') }}
            </div>
            <!-- 中国费用小计 -->
            <div v-else>
              <!-- PC端显示 -->
              <div v-if="cnExpanded" class="hidden md:grid gap-3 text-sm pt-2 border-t border-slate-200 dark:border-slate-700 items-center" style="grid-template-columns: 1fr 1fr 60px;">
                <div class="text-slate-600 dark:text-slate-400 font-semibold">{{ t('costAccounting.subtotal') }}</div>
                <div class="flex items-center gap-2">
                  <span class="text-slate-400">¥</span>
                  <span class="font-bold text-blue-500">{{ cnTotal.toFixed(2) }}</span>
                </div>
                <div></div>
              </div>
              <!-- 移动端显示 -->
              <div class="md:hidden flex items-center justify-between text-sm pt-2 border-t border-slate-200 dark:border-slate-700">
                <div class="font-semibold text-slate-600 dark:text-slate-400 mb-2">{{ t('costAccounting.subtotal') }}</div>
                <div class="flex items-center gap-2">
                  <span class="text-slate-400">¥</span>
                  <span class="font-bold text-blue-500">{{ cnTotal.toFixed(2) }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch, nextTick } from 'vue'
import { useI18n } from 'vue-i18n'
import { ArrowDown, Warning } from '@element-plus/icons-vue'
import { ElMessage, ElTooltip } from 'element-plus'
import type { CostExpense } from '@/api/costAccounting'

const thExpanded = ref(true)
const cnExpanded = ref(true)
const calculated = ref(false)

const props = defineProps<{
  modelValue: CostExpense[]
  exchangeRate: number
  totalPieces: number
  totalBuyPriceTHB?: number
  totalWeight: number
}>()

const emit = defineEmits(['update:modelValue', 'update', 'calculate', 'recalculate'])

const { t } = useI18n()

// 使用 computed 确保 totalBuyPriceTHB 的响应式
const localTotalBuyPriceTHB = computed(() => {
  // console.log('[ExpensePanel] localTotalBuyPriceTHB computed:', props.totalBuyPriceTHB)
  return props.totalBuyPriceTHB ?? 0
})

const thailandExpenses = computed({
  get: () => props.modelValue.filter(e => e.expense_type === 1),
  set: (val) => {
    const others = props.modelValue.filter(e => e.expense_type !== 1)
    emit('update:modelValue', [...others, ...val])
  }
})

const chinaExpenses = computed({
  get: () => props.modelValue.filter(e => e.expense_type === 2),
  set: (val) => {
    const others = props.modelValue.filter(e => e.expense_type !== 2)
    emit('update:modelValue', [...others, ...val])
  }
})

const thTotalTHB = computed(() => thailandExpenses.value.reduce((s, e) => s + (e.amount_thb || 0), 0))
const thTotalCNY = computed(() => thTotalTHB.value / props.exchangeRate)
const cnTotal = computed(() => chinaExpenses.value.reduce((s, e) => s + (e.amount_cny || 0), 0))
const totalFee = computed(() => thTotalCNY.value + cnTotal.value)

const feePerKg = computed(() => {
  // 每公斤摊销 = 费用总计 / 总净重
  return props.totalWeight > 0 ? totalFee.value / props.totalWeight : 0
})

// 检查费用项目是否匹配指定类型
const isExpenseType = (expenseName: string, type: string): boolean => {
  if (!expenseName) return false
  // 精确匹配或包含指定关键词
  return expenseName === type || expenseName.includes(type)
}

// 重新计算所有泰国费用
const recalculateThailandExpenses = () => {
  // console.log('[ExpensePanel] recalculateThailandExpenses called')
  // console.log('[ExpensePanel] localTotalBuyPriceTHB:', localTotalBuyPriceTHB.value)
  // console.log('[ExpensePanel] props.totalBuyPriceTHB:', props.totalBuyPriceTHB)
  
  // 使用 localTotalBuyPriceTHB，确保有值
  const totalBuyPrice = localTotalBuyPriceTHB.value
  
  // 计算泰国费用
  const updatedThailandExpenses = thailandExpenses.value.map(expense => {
    const newExpense = { ...expense }
    
    if (isExpenseType(newExpense.expense_name, '打包费')) {
      // 打包费: 金额 = 单价 * 总件数
      newExpense.amount_thb = (newExpense.unit_price_thb || 0) * props.totalPieces
    } else if (isExpenseType(newExpense.expense_name, '纸箱费用')) {
      // 纸箱费用: 金额 = 单价 * 总件数
      newExpense.amount_thb = (newExpense.unit_price_thb || 0) * props.totalPieces
    } else if (isExpenseType(newExpense.expense_name, '失水')) {
      // 失水: 金额 = 收果总价/(1-单价)*单价   单价即为失水率
      const lossRate = newExpense.unit_price_thb || 0
      
      // console.log('[ExpensePanel] 失水计算:', {
      //   lossRate,
      //   totalBuyPrice,
      //   formula: `amount = ${totalBuyPrice} / (1 - ${lossRate}) * ${lossRate}`
      // })
 
      // 防止除以零
      if (lossRate > 0 && lossRate < 0.1 && totalBuyPrice > 0) {
        newExpense.amount_thb = totalBuyPrice / (1 - lossRate) * lossRate
        // console.log('[ExpensePanel] 失水金额计算结果:', newExpense.amount_thb)
      } else {
        newExpense.amount_thb = 0
        // console.log('[ExpensePanel] 失水金额为0，原因:', {
        //   lossRateInvalid: lossRate <= 0 || lossRate >= 0.1,
        //   totalBuyPriceIsZero: totalBuyPrice === 0
        // })
      }
    } else if (isExpenseType(newExpense.expense_name, '代办费')) {
      // 代办费: 金额 = 单价 * 总件数
      newExpense.amount_thb = (newExpense.unit_price_thb || 0) * props.totalPieces
    }
    // 农业部检测样果、开果验肉、DU税费、检测费用、果标、泰国段运费：直接输入金额，不计算
    
    // 计算折合人民币
    newExpense.amount_cny = (newExpense.amount_thb || 0) / props.exchangeRate
    
    return newExpense
  })
  
  // 更新泰国费用
  thailandExpenses.value = updatedThailandExpenses
  
  emit('update')
  
  // 确保泰国费用更新后再计算增值税
  setTimeout(() => {
    calculateVAT()
  }, 0)
}

const handleThAmountChange = (expense: CostExpense) => {
  // console.log('[ExpensePanel] handleThAmountChange called')
  // console.log('[ExpensePanel] current totalBuyPriceTHB:', props.totalBuyPriceTHB)
  
  // 检查打包费、代办费、纸箱费用的总件数
  if (['打包费', '代办费', '纸箱费用'].some(item => expense.expense_name.includes(item))) {
    if (props.totalPieces === 0) {
      ElMessage.warning(t('costAccounting.totalPiecesZero'))
    }
  }
  
  // 通知父组件重新计算（父组件的 computed 已经更新好了）
  emit('recalculate')
}

// 处理费用项目名称变化
const handleExpenseNameChange = () => {
  // console.log('[ExpensePanel] handleExpenseNameChange called')
  // console.log('[ExpensePanel] current totalBuyPriceTHB:', props.totalBuyPriceTHB)
  
  // 如果 totalBuyPriceTHB 还没有值，不计算
  if (!props.totalBuyPriceTHB || props.totalBuyPriceTHB === 0) {
    // console.log('[ExpensePanel] totalBuyPriceTHB 为 0，稍后会自动触发计算')
    return
  }
  
  // 重新计算所有费用
  recalculateThailandExpenses()
  // 计算增值税
  calculateVAT()
  // 触发更新
  emit('update')
}

// 监听 modelValue 的变化（用于调试）
watch(
  () => props.modelValue,
  (newVal) => {
    console.log('[ExpensePanel] modelValue changed')
  },
  { deep: true }
)

// 计算中国费用中的增值税
const calculateVAT = () => {
  // 创建一个新数组，包含全新的对象，避免引用问题
  const updatedExpenses = chinaExpenses.value.map(expense => {
    const newExpense = { ...expense }

    if (isExpenseType(newExpense.expense_name, '增值税')) {
      // 增值税公式：(收果价总额(฿) + 泰国费用小计(฿)) / 汇率 * 9%
      const thailandSubtotal = thailandExpenses.value.reduce((sum, e) => sum + (e.amount_thb || 0), 0)
      const totalBuyPrice = props.totalBuyPriceTHB ?? 0
      // 防止除以零或无效值
      if (props.exchangeRate > 0 && !isNaN(totalBuyPrice) && !isNaN(thailandSubtotal)) {
        const totalCNY = (totalBuyPrice + thailandSubtotal) / props.exchangeRate
        newExpense.amount_cny = parseFloat((totalCNY * 0.09).toFixed(2))
      } else {
        newExpense.amount_cny = 0
      }
    }

    return newExpense
  })

  // 通过computed的set方法更新数据
  chinaExpenses.value = updatedExpenses

  emit('update')
}

const handleAdd = (type: string) => {
  const newExpense: CostExpense = {
    expense_type: type === 'th' ? 1 : 2,
    expense_name: '',
    unit_price_thb: type === 'th' ? 0 : undefined,
    amount_thb: type === 'th' ? 0 : undefined,
    amount_cny: type === 'th' ? 0 : 0
  }

  if (type === 'th') {
    thailandExpenses.value = [...thailandExpenses.value, newExpense]
    // 重新计算泰国费用
    setTimeout(() => {
      recalculateThailandExpenses()
    }, 0)
  } else {
    chinaExpenses.value = [...chinaExpenses.value, newExpense]
    // 重新计算增值税
    setTimeout(() => {
      calculateVAT()
    }, 0)
  }
  emit('update')
}

const handleDelete = (type: string, index: number) => {
  if (type === 'th') {
    const newList = [...thailandExpenses.value]
    newList.splice(index, 1)
    thailandExpenses.value = newList
    // 重新计算泰国费用
    setTimeout(() => {
      recalculateThailandExpenses()
    }, 0)
  } else {
    const newList = [...chinaExpenses.value]
    newList.splice(index, 1)
    chinaExpenses.value = newList
    // 重新计算增值税
    setTimeout(() => {
      calculateVAT()
    }, 0)
  }
  emit('update')
}

const handleCalculate = () => {
  // 验证必填项
  if (!props.exchangeRate || props.exchangeRate <= 0) {
    ElMessage.error(t('costAccounting.pleaseSetValidExchangeRate'))
    return
  }

  // 计算所有费用项目
  thailandExpenses.value.forEach(expense => {
    handleThAmountChange(expense)
  })

  // 计算中国费用中的增值税
  calculateVAT()

  // 标记为已计算
  calculated.value = true

  // 触发更新
  emit('update')
  emit('calculate')
}
</script>