<template>
  <div class="bg-white dark:bg-slate-800 rounded shadow border border-slate-200 dark:border-slate-700 overflow-hidden">
    <div class="bg-green-200 px-4 py-3 border-b border-slate-200 dark:border-slate-700 flex items-center justify-between cursor-pointer" @click="isExpanded = !isExpanded">
      <div class="flex items-center gap-2">
        <i class="ri-file-list-3-line text-slate-900"></i>
        <span class="font-semibold text-slate-900 dark:text-white">{{ t('costAccounting.gradeData') }}</span>
      </div>
      <div class="flex items-center gap-3">
        <el-button  type="primary" size="small" @click.stop="handleAdd">
          <i class="ri-add-line mr-1"></i>
          {{ t('common.add') }}
        </el-button>
        <el-icon :class="{ 'rotate-180': isExpanded }" class="transition-transform duration-300 text-slate-500">
          <ArrowDown />
        </el-icon>
      </div>
    </div>
    <div v-if="isExpanded" class="p-4">
      <!-- 桌面端表格 -->
      <div class="hidden md:block">
        <table class="w-full text-sm pc-table" style="table-layout: fixed;">
          <colgroup>
            <col style="width: 100px;">
            <col style="width: 70px;">
            <col style="width: 80px;">
            <col style="width: 80px;">
            <col style="width: 80px;">
            <col style="width: 90px;">
            <col style="width: 90px;">
            <col style="width: 90px;">
            <col style="width: 90px;">
            <col style="width: 90px;">
            <col style="width: 50px;">
          </colgroup>
          <thead>
            <tr class="bg-green-100 text-slate-600 dark:text-slate-400">
              <th class="px-2 py-2 text-left font-semibold text-xs">{{ t('costAccounting.gradeName') }}</th>
              <th class="px-2 py-2 text-center font-semibold text-xs">{{ t('costAccounting.pieces') }}</th>
              <th class="px-2 py-2 text-center font-semibold text-xs">{{ t('costAccounting.singleWeight') }}</th>
              <th class="px-2 py-2 text-center font-semibold text-xs">{{ t('costAccounting.buyPrice') }}</th>
              <th class="px-2 py-2 text-center font-semibold text-xs">{{ t('costAccounting.totalWeight') }}</th>
              <th class="px-2 py-2 text-center font-semibold text-xs">收果总价(฿)</th>
              <th class="px-2 py-2 text-center font-semibold text-xs">{{ t('costAccounting.factoryUnitCost') }}</th>
              <th class="px-2 py-2 text-center font-semibold text-xs">{{ t('costAccounting.factoryUnitPrice') }}</th>
              <th class="px-2 py-2 text-center font-semibold text-xs">{{ t('costAccounting.domesticActualWeight') }}</th>
              <th class="px-2 py-2 text-center font-semibold text-xs">{{ t('costAccounting.actualUnitPrice') }}</th>
              <th class="px-2 py-2"></th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(grade, index) in modelValue" :key="index" class="border-b border-slate-100 dark:border-slate-700 hover:bg-slate-50 dark:hover:bg-slate-700/50">
              <td class="px-2 py-3">
                <el-input v-model="grade.grade_name"  @change="$emit('update')" />
              </td>
              <td class="px-2 py-3 text-center">
                <el-input-number v-model="grade.pieces" :min="0"  controls-position="right" @change="$emit('update')" />
              </td>
              <td class="px-2 py-3 text-center">
                <el-input-number v-model="grade.single_weight_kg" :min="0" :step="0.5" :precision="2"  controls-position="right" @change="$emit('update')" />
              </td>
              <td class="px-2 py-3 text-center">
                <el-input-number v-model="grade.buy_price_thb" :min="0" :step="1"  controls-position="right" @change="$emit('update')" />
              </td>
              <td class="px-2 py-3 text-center font-medium text-slate-600 dark:text-slate-400 text-xs">
                {{ (grade.pieces * grade.single_weight_kg).toFixed(2) }}
              </td>
              <td class="px-2 py-3 text-center font-medium text-slate-600 dark:text-slate-400 text-xs">
                {{ (grade.buy_price_thb * grade.pieces * grade.single_weight_kg).toFixed(2) }}
              </td>
              <td class="px-2 py-3 text-center font-medium text-slate-600 dark:text-slate-400 text-xs">
                {{ getFactoryUnitCost(grade).toFixed(2) }}
              </td>
              <td class="px-2 py-3 text-center font-medium text-slate-600 dark:text-slate-400 text-xs">
                {{ getFactoryUnitPrice(grade).toFixed(2) }}
              </td>
              <td class="px-2 py-3 text-center">    
                <el-input-number v-model="grade.domestic_actual_weight_kg" :min="0" :step="0.5" :precision="2"  controls-position="right" @change="$emit('update')" />
              </td>
              <td class="px-2 py-3 text-center font-medium text-slate-600 dark:text-slate-400 text-xs">
                {{ getActualUnitPrice(grade).toFixed(2) }}
              </td>
              <td class="px-2 py-3 text-center">
                <el-button  type="danger" circle @click="handleDelete(index)">
                  <i class="ri-delete-bin-line"></i>
                </el-button>
              </td>
            </tr>
          </tbody>
          <tfoot>
            <tr class="bg-green-100 font-bold">
              <td class="px-2 py-3 text-slate-600 dark:text-slate-400">{{ t('costAccounting.total') }}</td>
              <td class="px-2 py-3 text-center text-primary">{{ totalPieces }}</td>
              <td class="px-2 py-3"></td>
              <td class="px-2 py-3"></td>
              <td class="px-2 py-3 text-center text-blue-500">{{ totalWeight.toFixed(2) }}</td>
              <td class="px-2 py-3 text-center text-yellow-500">{{ totalBuyPriceTHB.toFixed(2) }}</td>
              <td class="px-2 py-3 text-center text-orange-500">{{ totalFactoryUnitCost.toFixed(2) }}</td>
              <td class="px-2 py-3 text-center text-purple-500">{{ totalFactoryUnitPrice.toFixed(2) }}</td>
              <td class="px-2 py-3 text-center text-cyan-500">{{ totalDomesticActualWeight.toFixed(2) }}</td>
              <td class="px-2 py-3 text-center text-green-500">{{ totalActualUnitPrice.toFixed(2) }}</td>
              <td class="px-2 py-3"></td>
            </tr>
          </tfoot>
        </table>
      </div>

      <!-- 移动端卡片列表 -->
      <div class="md:hidden space-y-4">
        <div v-for="(grade, index) in modelValue" :key="index" class="bg-slate-50 dark:bg-slate-700/50 rounded-lg p-4">
          <div class="flex items-center justify-between mb-3">
            <span class="text-xs font-semibold text-slate-500 dark:text-slate-400">#{{ index + 1 }}</span>
            <el-button  type="danger" size="small" circle @click="handleDelete(index)">
              <i class="ri-delete-bin-line"></i>
            </el-button>
          </div>
          <div class="space-y-3">
            <div>
              <label class="text-xs text-slate-500 dark:text-slate-400 block mb-1">{{ t('costAccounting.gradeName') }}</label>
              <el-input v-model="grade.grade_name"  @change="$emit('update')" />
            </div>
            <div class="grid grid-cols-2 gap-3">
              <div>
                <label class="text-xs text-slate-500 dark:text-slate-400 block mb-1">{{ t('costAccounting.pieces') }}</label>
                <el-input-number v-model="grade.pieces" :min="0"  controls-position="right" @change="$emit('update')" />
              </div>
              <div>
                <label class="text-xs text-slate-500 dark:text-slate-400 block mb-1">{{ t('costAccounting.singleWeight') }}</label>
                <el-input-number v-model="grade.single_weight_kg" :min="0" :step="0.5" :precision="2"  controls-position="right" @change="$emit('update')" />
              </div>
            </div>
            <div>
              <label class="text-xs text-slate-500 dark:text-slate-400 block mb-1">{{ t('costAccounting.buyPrice') }}</label>
              <el-input-number v-model="grade.buy_price_thb" :min="0" :step="1"  controls-position="right" @change="$emit('update')" />
            </div>
            <div class="grid grid-cols-2 gap-3">
              <div>
                <label class="text-xs text-slate-500 dark:text-slate-400 block mb-1">{{ t('costAccounting.totalWeight') }}</label>
                <div class="bg-slate-100 dark:bg-slate-600 rounded-lg p-2 text-center font-medium text-slate-600 dark:text-slate-400">
                  {{ (grade.pieces * grade.single_weight_kg).toFixed(2) }} KG
                </div>
              </div>
              <div>
                <label class="text-xs text-slate-500 dark:text-slate-400 block mb-1">收果总价(THB)</label>
                <div class="bg-slate-100 dark:bg-slate-600 rounded-lg p-2 text-center font-medium text-slate-600 dark:text-slate-400">
                  {{ (grade.buy_price_thb * grade.pieces * grade.single_weight_kg).toFixed(2) }}
                </div>
              </div>
            </div>
            
            
            <div class="grid grid-cols-2 gap-3">
              <div>
                <label class="text-xs text-slate-500 dark:text-slate-400 block mb-1">{{ t('costAccounting.factoryUnitCost') }}</label>
                <div class="bg-slate-100 dark:bg-slate-600 rounded-lg p-2 text-center font-medium text-slate-600 dark:text-slate-400">
                  ¥{{ getFactoryUnitCost(grade).toFixed(2) }}
                </div>
              </div>
              <div>
                <label class="text-xs text-slate-500 dark:text-slate-400 block mb-1">{{ t('costAccounting.factoryUnitPrice') }}</label>
                <div class="bg-slate-100 dark:bg-slate-600 rounded-lg p-2 text-center font-medium text-slate-600 dark:text-slate-400">
                  ¥{{ getFactoryUnitPrice(grade).toFixed(2) }}
                </div>
              </div>
            </div>
            <div class="grid grid-cols-2 gap-3">
              <div>
                <label class="text-xs text-slate-500 dark:text-slate-400 block mb-1">{{ t('costAccounting.domesticActualWeight') }}</label>
                <el-input-number v-model="grade.domestic_actual_weight_kg" :min="0" :step="0.5" :precision="2"  controls-position="right" @change="$emit('update')" />
              </div>
              <div>
                <label class="text-xs text-slate-500 dark:text-slate-400 block mb-1">{{ t('costAccounting.actualUnitPrice') }}</label>
                <div class="bg-slate-100 dark:bg-slate-600 rounded-lg p-2 text-center font-medium text-slate-600 dark:text-slate-400">
                  ¥{{ getActualUnitPrice(grade).toFixed(2) }}
                </div>
              </div>
            </div>
            <div class="flex justify-between text-sm pt-2 border-t border-slate-200 dark:border-slate-600">
              <span class="text-slate-500">{{ t('costAccounting.totalWeight') }}: <span class="font-medium">{{ (grade.pieces * grade.single_weight_kg).toFixed(2) }} KG</span></span>
              <span class="text-green-500 font-bold">¥{{ getTotalCostCNY(grade).toFixed(2) }}</span>
            </div>
          </div>
        </div>

        <!-- 移动端汇总 -->
        <div class="bg-primary/5 rounded-lg p-4">
          <div class="mb-2 font-bold text-slate-600">合计：</div>
          <div class="flex justify-between text-sm mb-2">
            <span class="text-slate-600">{{ t('costAccounting.totalPieces') }}</span>
            <span class="font-bold text-primary">{{ totalPieces }}</span>
          </div>
          <div class="flex justify-between text-sm mb-2">
            <span class="text-slate-600">{{ t('costAccounting.totalWeight') }}</span>
            <span class="font-bold text-blue-500">{{ totalWeight.toFixed(2) }} KG</span>
          </div>
          <div class="flex justify-between text-sm mb-2">
            <span class="text-slate-600">收果总价(THB)</span>
            <span class="font-bold text-yellow-500">{{ totalBuyPriceTHB.toFixed(2) }}</span>
          </div>
          <div class="flex justify-between text-sm mb-2">
            <span class="text-slate-600">{{ t('costAccounting.factoryUnitCost') }} </span>
            <span class="font-bold text-orange-500">¥{{ totalFactoryUnitCost.toFixed(2) }}</span>
          </div>
          <div class="flex justify-between text-sm mb-2">
            <span class="text-slate-600">{{ t('costAccounting.factoryUnitPrice') }} </span>
            <span class="font-bold text-purple-500">¥{{ totalFactoryUnitPrice.toFixed(2) }}</span>
          </div>
          <div class="flex justify-between text-sm mb-2">
            <span class="text-slate-600">{{ t('costAccounting.domesticActualWeight') }} </span>
            <span class="font-bold text-cyan-500">{{ totalDomesticActualWeight.toFixed(2) }} KG</span>
          </div>
          <div class="flex justify-between text-sm mb-2">
            <span class="text-slate-600">{{ t('costAccounting.actualUnitPrice') }} </span>
            <span class="font-bold text-green-500">¥{{ totalActualUnitPrice.toFixed(2) }}</span>
          </div>
        </div>

        <el-button v-if="modelValue.length === 0" type="primary" class="w-full" @click="handleAdd">
          <i class="ri-add-line mr-1"></i>
          {{ t('costAccounting.addGrade') }}
        </el-button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { ArrowDown } from '@element-plus/icons-vue'
import type { CostGrade } from '@/api/costAccounting'

const isExpanded = ref(true)

const props = defineProps<{
  modelValue: CostGrade[]
  exchangeRate: number
  feeTotal: number
  totalWeight: number
}>()

const emit = defineEmits(['update:modelValue', 'update'])

const { t } = useI18n()

const totalPieces = computed(() => props.modelValue.reduce((s, g) => s + g.pieces, 0))
const totalBuyPriceTHB = computed(() => props.modelValue.reduce((s, g) => s + g.buy_price_thb * g.pieces * g.single_weight_kg, 0))
const totalFactoryUnitCost = computed(() => props.modelValue.reduce((s, g) => s + getFactoryUnitCost(g) * g.pieces, 0))
const totalFactoryUnitPrice = computed(() => props.modelValue.reduce((s, g) => s + getFactoryUnitPrice(g) * g.pieces, 0))
const totalDomesticActualWeight = computed(() => props.modelValue.reduce((s, g) => s + (g.domestic_actual_weight_kg || 0), 0))
const totalActualUnitPrice = computed(() => props.modelValue.reduce((s, g) => s + getActualUnitPrice(g) * g.pieces, 0))

// 每公斤摊销 = 费用总计/总净重
const feePerKg = computed(() => {
  if (props.totalWeight <= 0) return 0
  return props.feeTotal / props.totalWeight
})

// 出厂单件成本(¥) = 单件净重(KG) * 收果价 / 汇率 + 单件净重(KG) * 每公斤摊销
const getFactoryUnitCost = (grade: CostGrade) => {
  if (grade.single_weight_kg <= 0) return 0
  return (grade.single_weight_kg * grade.buy_price_thb) / props.exchangeRate + grade.single_weight_kg * feePerKg.value
}

// 出厂净果价(¥/KG) = 出厂单件成本(¥) / 单件净重(KG)
const getFactoryUnitPrice = (grade: CostGrade) => {
  if (grade.single_weight_kg <= 0) return 0
  return getFactoryUnitCost(grade) / grade.single_weight_kg
}

// 实际净果价(¥/KG) = 出厂单件成本(¥) / 国内实际净重(KG)
const getActualUnitPrice = (grade: CostGrade) => {
  if (grade.domestic_actual_weight_kg <= 0) return 0
  return getFactoryUnitCost(grade) / grade.domestic_actual_weight_kg
}

const getTotalCostCNY = (grade: CostGrade) => {
  return getFactoryUnitCost(grade) * grade.pieces
}

const totalCostCNY = computed(() => props.modelValue.reduce((s, g) => s + getTotalCostCNY(g), 0))

const handleAdd = () => {
  const newGrade: CostGrade = {
    grade_name: '',
    pieces: 0,
    single_weight_kg: 10,
    buy_price_thb: 100
  }
  emit('update:modelValue', [...props.modelValue, newGrade])
  emit('update')
}

const handleDelete = (index: number) => {
  const newList = [...props.modelValue]
  newList.splice(index, 1)
  emit('update:modelValue', newList)
  emit('update')
}
</script>

<style scoped>
.pc-table {
 :deep(.el-input-number) {
    width: 100px;
 }
}
</style>