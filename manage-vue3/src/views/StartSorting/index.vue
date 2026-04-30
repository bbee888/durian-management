<template>
  <div class="p-8">
    <div class="layout-content-container flex flex-col w-full flex-1 px-4 md:px-10">
      <!-- 算法生成 -->
      <div class="mb-6">
        <details
          class="group rounded-lg border border-slate-100 dark:border-slate-800 bg-white shadow-lg dark:bg-slate-800/50 px-4 py-3"
          :open="true">
          <summary
              class="flex cursor-pointer items-center justify-between text-sm font-semibold text-slate-700 dark:text-slate-300">
              <div class="flex items-center gap-2 text-2xl">
                <el-icon>
                  <Setting />
                </el-icon>
                {{ t('startSorting.packingAlgorithmConfig') }}
              </div>
              <span class="material-symbols-outlined text-sm group-open:rotate-180 transition-transform"><el-icon>
                  <ArrowDown />
                </el-icon></span>
            </summary>
            <div class="my-4 grid grid-cols-1 md:grid-cols-3 gap-4">
              <div class="flex flex-col gap-1">
                <div class="text-lg font-semibold text-slate-500 uppercase">{{ t('startSorting.batchSelection') }}</div>
                <el-select v-model="selectedBatch" :placeholder="t('startSorting.selectBatch')" size="large" style="width: 100%" clearable>
                  <el-option v-for="item in batchOptions" :key="item.value" :label="item.label" :value="item.value" />
                </el-select>
              </div>
              <div class="flex flex-col gap-1">
                <span class="text-lg font-semibold text-slate-500 uppercase">{{ t('startSorting.fruitType') }}</span>
                <el-select v-model="sizeType" size="large" style="width: 100%" @change="updateWeightRange">
                  <el-option v-for="item in sizeTypeOptions" :key="item.value" :label="item.label" :value="item.value" />
                </el-select>
              </div>
              <div class="flex flex-col gap-1">
                <div class="text-lg font-semibold text-slate-500 uppercase">{{ t('startSorting.weightDifference') }}
                  <el-tooltip class="box-item" effect="dark" :content="t('startSorting.weightDifferenceTooltip')" placement="top">
                    <el-icon>
                      <InfoFilled />
                    </el-icon></el-tooltip>
                </div>
                <el-select v-model="maxError" size="large" style="width: 100%">
                  <el-option v-for="item in maxErrorOptions" :key="item.value" :label="item.label" :value="item.value" />
                </el-select>
              </div>
            </div>
            <div class="my-4 grid grid-cols-1 md:grid-cols-2 gap-4">
              <div class="flex flex-col gap-1">
                <div class="text-lg font-semibold text-slate-500 uppercase">{{ t('startSorting.targetMinWeight') }}</div>
                <el-input-number v-model="targetMinWeight" :min="1" :max="50" :step="0.01" size="large" style="width: 100%" />
              </div>
              <div class="flex flex-col gap-1">
                <div class="text-lg font-semibold text-slate-500 uppercase">{{ t('startSorting.targetMaxWeight') }}</div>
                <el-input-number v-model="targetMaxWeight" :min="1" :max="50" :step="0.01" size="large" style="width: 100%" />
              </div>
            </div>
            <div class="my-4">
              <button
                class="w-full py-2.5 bg-primary text-background-dark text-sm font-bold rounded-lg hover:opacity-90 active:scale-[0.98] transition-all shadow-sm flex items-center justify-center gap-2"
                :disabled="!selectedBatch || loading" @click="handleGenerate">
                <el-icon v-if="loading" class="animate-spin">
                  <Loading />
                </el-icon>
                <span>{{ loading ? t('startSorting.calculating') : t('startSorting.startPacking') }}</span>
              </button>
            </div>
        </details>
      </div>
      <!-- Title and Status Area -->
      <div class="flex flex-wrap justify-between items-end gap-4 my-10">
        <div class="flex flex-col gap-2">
          <div class="flex items-center gap-3">
            <button
              class="flex items-center justify-center rounded-lg h-8 w-8 bg-slate-200 dark:bg-slate-800 text-slate-600 dark:text-slate-400 hover:bg-primary/20 hover:text-primary transition-all">
              <span class="material-symbols-outlined text-sm"><el-icon>
                  <Back />
                </el-icon></span>
            </button>
            <div class="flex items-center gap-4">
              <div class="text-2xl font-black leading-tight tracking-tight">{{ t('startSorting.packingResult') }}</div>
              <el-select v-model="selectedViewBatch" :placeholder="t('startSorting.selectBatchToView')" size="large" style="width: 450px"
                @change="handleViewBatchChange" clearable>
                <el-option v-for="item in viewBatchOptions" :key="item.value" :label="item.label" :value="item.value">
                  <div class="flex items-center justify-between w-full">
                    <span>{{ item.label }}</span>
                    <el-tag :type="item.status === 2 ? 'success' : 'warning'" size="small">
                      {{ item.status === 2 ? t('startSorting.completed') : t('startSorting.inProgress') }}
                    </el-tag>
                  </div>
                </el-option>
              </el-select>
            </div>
          </div>

        </div>
      </div>
      <!-- Metrics Dashboard -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-10">
        <div
          class="flex flex-col gap-1 rounded-lg p-5 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-sm">
          <p class="text-slate-500 dark:text-slate-400 text-xs font-semibold uppercase tracking-wider">
            {{ t('startSorting.totalBoxes') }}
          </p>
          <div class="flex items-baseline gap-2">
            <p class="text-3xl font-black">{{ packingResult.total_boxes }}</p>
            <span class="text-primary text-xs font-bold">{{ t('startSorting.boxes') }}</span>
          </div>
          <div v-if="isLargeFruit" class="mt-2 text-xs text-slate-500 dark:text-slate-400 space-y-1">
            <div class="flex justify-between">
              <span>{{ t('startSorting.headCount', { count: 5 }) }}:</span>
              <span class="font-bold">{{ boxCountByHead[5] }}{{ t('startSorting.boxes') }}</span>
            </div>
            <div class="flex justify-between">
              <span>{{ t('startSorting.headCount', { count: 6 }) }}:</span>
              <span class="font-bold">{{ boxCountByHead[6] }}{{ t('startSorting.boxes') }}</span>
            </div>
            <div class="flex justify-between">
              <span>{{ t('startSorting.headCount', { count: 7 }) }}:</span>
              <span class="font-bold">{{ boxCountByHead[7] }}{{ t('startSorting.boxes') }}</span>
            </div>
            <div class="flex justify-between">
              <span>{{ t('startSorting.headCount', { count: 8 }) }}:</span>
              <span class="font-bold">{{ boxCountByHead[8] }}{{ t('startSorting.boxes') }}</span>
            </div>
            <div class="flex justify-between">
              <span>{{ t('startSorting.headCount', { count: 9 }) }}:</span>
              <span class="font-bold">{{ boxCountByHead[9] }}{{ t('startSorting.boxes') }}</span>
            </div>
          </div>
          <div v-else class="mt-2 text-xs text-slate-500 dark:text-slate-400 space-y-1">
            <div class="flex justify-between">
              <span>{{ t('startSorting.headCount', { count: 3 }) }}:</span>
              <span class="font-bold">{{ boxCountByHead[3] }}{{ t('startSorting.boxes') }}</span>
            </div>
            <div class="flex justify-between">
              <span>{{ t('startSorting.headCount', { count: 4 }) }}:</span>
              <span class="font-bold">{{ boxCountByHead[4] }}{{ t('startSorting.boxes') }}</span>
            </div>
          </div>
        </div>
        <div
          class="flex flex-col gap-1 rounded-lg p-5 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-sm">
          <p class="text-slate-500 dark:text-slate-400 text-xs font-semibold uppercase tracking-wider">
            {{ t('startSorting.averageWeight') }}
          </p>
          <div class="flex items-baseline gap-2">
            <p class="text-3xl font-black">{{ packingResult.average_weight }}</p>
            <span class="text-primary text-xs font-bold">kg</span>
          </div>
        </div>
        <div
          class="flex flex-col gap-1 rounded-lg p-5 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-sm">
          <p class="text-slate-500 dark:text-slate-400 text-xs font-semibold uppercase tracking-wider">
            {{ t('startSorting.matchRate') }}
          </p>
          <div class="flex items-baseline gap-2">
            <p class="text-3xl font-black text-primary">{{ packingResult.match_rate }}%</p>
          </div>
        </div>
        <div
          class="flex flex-col gap-1 rounded-lg p-5 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-sm">
          <p class="text-slate-500 dark:text-slate-400 text-xs font-semibold uppercase tracking-wider">
            {{ t('startSorting.unmatchedCount') }}
          </p>
          <div class="flex items-baseline gap-2">
            <p class="text-3xl font-black text-amber-500">{{ packingResult.unmatched_count }}</p>
            <span class="text-amber-500 text-xs font-bold">{{ t('startSorting.pieces') }}</span>
          </div>
        </div>
      </div>
      <!-- Box Assignments Grid -->
      <div class="mb-12">
        <div class="flex items-center justify-between mb-6">
          <!-- <h2 class="text-2xl font-bold leading-tight tracking-tight">{{ t('startSorting.packingAssignment') }}</h2> -->
          <div class="flex items-center gap-3">
            <div class="flex bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg p-1">
              <button @click="switchViewMode('grid')" :class="{
                'bg-primary text-slate-900': viewMode === 'grid',
                'text-slate-500 dark:text-slate-400 hover:text-slate-900': viewMode !== 'grid'
              }" class="px-6 py-1.5 rounded-md font-bold text-sm transition-colors">
                {{ t('startSorting.gridView') }}
              </button>
              <button @click="switchViewMode('list')" :class="{
                'bg-primary text-slate-900': viewMode === 'list',
                'text-slate-500 dark:text-slate-400 hover:text-slate-900': viewMode !== 'list'
              }" class="px-6 py-1.5 rounded-md font-bold text-sm transition-colors">
                {{ t('startSorting.listView') }}
              </button>
            </div>


            <!-- <div class="text-sm font-medium text-slate-500">{{ t('startSorting.totalBoxesCount', { count: packingResult.total_boxes }) }}</div> -->
            <el-select v-model="sortBy" size="large" style="width: 150px">
              <el-option v-for="item in sortOptions" :key="item.value" :label="item.label" :value="item.value" />
            </el-select>
          </div>
          <div class="flex gap-3">


            <button @click="handleDownload"
              class="flex items-center justify-center gap-2 rounded-lg h-10 px-4 bg-primary text-background-dark font-bold text-sm transition-all hover:scale-[1.02] active:scale-95 cursor-pointer">
              <el-icon>
                <Download />
              </el-icon>
              <div>{{ t('startSorting.downloadData') }}</div>
            </button>

            <button @click="handleRegenerate"
              class="flex items-center gap-2 px-6 py-2 bg-red-500 text-white rounded-lg font-bold text-sm shadow-lg shadow-primary/20 hover:opacity-90 cursor-pointer">
              <el-icon size="16">
                <Refresh />
              </el-icon>{{ t('startSorting.regenerate') }}
            </button>
          </div>
        </div>
        <!-- Grid View -->
        <div v-if="viewMode === 'grid'" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4">
          <div v-for="box in sortedBoxes" :key="box.box_id"
            class="bg-white dark:bg-slate-900 rounded-lg border border-slate-200 dark:border-slate-800 overflow-hidden shadow-sm hover:border-primary/50 transition-colors">
            <div
              class="p-4 border-b border-slate-100 dark:border-slate-800 flex justify-between items-center bg-slate-50/50 dark:bg-slate-800/30">
              <div>
                <p class="text-lg font-bold">{{ box.box_id }}</p>
                <p class="text-xs text-slate-500 dark:text-slate-400 font-medium">
                  {{ box.fruit_type }}果，{{ box.head_count }}头，{{ packingResult.origin }}
                </p>
                <p class="text-xs text-slate-500 dark:text-slate-400 font-medium">
                  总重{{ box.total_weight }}Kg
                </p>
              </div>
            </div>
            <div class="p-4">
              <div class="grid grid-cols-3 gap-3">
                <div v-for="durian in box.durians" :key="durian.id"
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded">
                  <div class="text-lg font-bold text-primary">{{ durian.id }}</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">{{ durian.weight }}Kg</div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <!-- List View -->
        <div v-else class="grid grid-cols-2 gap-4 my-5">
          <div v-for="box in sortedBoxes" :key="box.box_id"
            class="bg-white p-3 dark:bg-slate-900 rounded border border-slate-200 dark:border-slate-800 overflow-hidden shadow-sm hover:border-primary/50 transition-colors">
            <div class="flex justify-between items-center">
              <div class="flex flex-col gap-1">
                <div class="font-bold">{{ box.box_id }}</div>
                <div class="text-xs text-slate-500 dark:text-slate-400">{{ box.fruit_type }}果 {{ box.head_count }}头，{{
                  packingResult.origin }}
                </div>
                <div class="text-xs text-slate-500 dark:text-slate-400">总重{{ box.total_weight }}Kg</div>
              </div>
              <el-divider direction="vertical" />
              <div class="flex items-center gap-3">
                <div v-for="durian in box.durians" :key="durian.id"
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">{{ durian.id }}</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">{{ durian.weight }}Kg</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
      <!-- Unassigned Items Section -->
      <div v-if="packingResult.unmatched_durians && packingResult.unmatched_durians.length > 0"
        class="bg-white dark:bg-slate-900 rounded-lg border border-amber-200 dark:border-amber-900/30 overflow-hidden shadow-sm mb-12">
        <div
          class="p-6 border-b border-amber-100 dark:border-amber-900/20 bg-amber-50/50 dark:bg-amber-900/10 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <el-icon class="text-amber-500 text-2xl">
              <WarnTriangleFilled />
            </el-icon>
            <div>
              <h2 class="text-xl font-bold leading-tight tracking-tight">{{ t('startSorting.unassignedDurians') }}</h2>
              <p class="text-sm text-slate-500 dark:text-slate-400">
                {{ t('startSorting.unassignedInfo', { count: packingResult.unmatched_count, weight: packingResult.unmatched_total_weight }) }}
              </p>
            </div>
          </div>
          <span
            class="bg-amber-100 dark:bg-amber-900/40 text-amber-700 dark:text-amber-400 text-xs font-bold px-3 py-1 rounded-full uppercase">
            {{ packingResult.unmatched_count }} {{ t('startSorting.pieces') }}
          </span>
        </div>
        <div class="p-6">
          <div class="flex flex-wrap gap-4">
            <div v-for="durian in packingResult.unmatched_durians" :key="durian.id"
              class="bg-slate-50 dark:bg-slate-800 p-3 rounded-lg border border-slate-100 dark:border-slate-700 text-center hover:border-amber-300 transition-colors">
              <p class="text-xs text-slate-400 font-bold mb-1">{{ t('startSorting.id') }}: {{ durian.id }}</p>
              <p class="text-lg font-black text-slate-700 dark:text-slate-200">{{ durian.weight }}Kg</p>
              <p v-if="durian.current_slot_code" class="text-xs text-slate-500 mt-1">{{ t('startSorting.slot') }}: {{ durian.current_slot_code }}
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Back, Printer, Download, ArrowDown, Setting, Loading, Refresh } from '@element-plus/icons-vue'
import { batchApi, userApi } from '@/api'
import * as XLSX from 'xlsx'

const { t } = useI18n();

// Start Sorting页面逻辑
const viewMode = ref<'grid' | 'list'>('grid')

// 装箱结果数据
const packingResult = ref<any>({
  batch_no: '',
  fruit_type: '',
  origin: '',
  total_boxes: 0,
  average_weight: 0,
  match_rate: 0,
  unmatched_count: 0,
  unmatched_durians: [],
  unmatched_total_weight: 0,
  boxes: []
})

// 排序方式
const sortBy = ref('default')
const sortOptions = computed(() => [
  { value: 'default', label: t('startSorting.defaultSort') },
  { value: 'total_weight_asc', label: t('startSorting.sortByTotalWeightAsc') },
  { value: 'total_weight_desc', label: t('startSorting.sortByTotalWeightDesc') },
  { value: 'error_asc', label: t('startSorting.sortByErrorAsc') },
  { value: 'error_desc', label: t('startSorting.sortByErrorDesc') }
])
// 计算排序后的箱子列表
const sortedBoxes = computed(() => {
  if (!packingResult.value.boxes || packingResult.value.boxes.length === 0) {
    return []
  }

  const boxes = [...packingResult.value.boxes]

  switch (sortBy.value) {
    case 'total_weight_asc':
      return boxes.sort((a, b) => a.total_weight - b.total_weight)
    case 'total_weight_desc':
      return boxes.sort((a, b) => b.total_weight - a.total_weight)
    case 'error_asc':
      return boxes.sort((a, b) => a.error - b.error)
    case 'error_desc':
      return boxes.sort((a, b) => b.error - a.error)
    case 'default':
    default:
      return boxes
  }
})

// 统计不同头数的箱数
const boxCountByHead = computed(() => {
  if (!packingResult.value.boxes || packingResult.value.boxes.length === 0) {
    return {
      5: 0,
      6: 0,
      7: 0,
      8: 0,
      9: 0,
      3: 0,
      4: 0
    }
  }

  const counts: Record<number, number> = {
    5: 0,
    6: 0,
    7: 0,
    8: 0,
    9: 0,
    3: 0,
    4: 0
  }

  packingResult.value.boxes.forEach((box: any) => {
    const headCount = Number(box.head_count)
    if (headCount in counts) {
      counts[headCount]++
    }
  })

  return counts
})

// 判断是大果还是小果（根据实际数据中的头数）
const isLargeFruit = computed(() => {
  if (!packingResult.value.boxes || packingResult.value.boxes.length === 0) {
    return sizeType.value === 'large'
  }
  // 检查第一个箱子的头数来判断
  const firstHeadCount = packingResult.value.boxes[0]?.head_count
  return firstHeadCount === 6 || firstHeadCount === 5 || firstHeadCount === 7 || firstHeadCount === 8 || firstHeadCount === 9
})

const selectedBatch = ref<number | null>(null)  // 算法配置中选择的新批次（用于装箱）
const selectedViewBatch = ref<number | null>(null)  // 查看结果选择的批次（用于显示）
const loading = ref(false)
const batchOptions = ref<{ value: number; label: string }[]>([])  // 可用于装箱的批次（进行中）
const viewBatchOptions = ref<{ value: number; label: string; status: number }[]>([])  // 可查看的批次（已完成）

// 大小果选择
const sizeType = ref('large')
const sizeTypeOptions = computed(() => [
  { value: 'large', label: t('startSorting.largeBox') },
  { value: 'small', label: t('startSorting.smallBox') }
])

// 误差范围选择
const maxError = ref(1000)
const maxErrorOptions = computed(() => [
  { value: 500, label: t('startSorting.errorWithin05kg') },
  { value: 800, label: t('startSorting.errorWithin08kg') },
  { value: 1000, label: t('startSorting.errorWithin1kg') },
  { value: 1200, label: t('startSorting.errorWithin12kg') },
  { value: 1500, label: t('startSorting.errorWithin15kg') },
  { value: 2000, label: t('startSorting.errorWithin2kg') },
  { value: 0, label: t('startSorting.noErrorCalculation') },
])

// 目标重量范围
const targetMinWeight = ref(18.9)
const targetMaxWeight = ref(19.05)

// 更新重量范围
const updateWeightRange = () => {
  if (sizeType.value === 'large') {
    targetMinWeight.value = 18.9
    targetMaxWeight.value = 19.05
  } else {
    targetMinWeight.value = 10.9
    targetMaxWeight.value = 11.05
  }
}


// 产地字典缓存
const originDictMap = ref<Record<string, string>>({})

// 获取产地字典映射
const getOriginDict = async () => {
  // 如果已缓存,直接返回
  if (Object.keys(originDictMap.value).length > 0) {
    return originDictMap.value
  }

  try {
    const res: any = await userApi.getDicts('origin')
    if (res.code === 200 && res.data) {
      originDictMap.value = res.data.reduce((acc: Record<string, string>, item: any) => {
        acc[item.code] = item.name
        return acc
      }, {})
    }
  } catch (error) {
    console.error(t('startSorting.fetchOriginDictFailed'), error)
  }

  return originDictMap.value
}

// 获取批次列表（status=1 进行中）- 用于装箱
const fetchBatchList = async () => {
  try {
    console.log(t('startSorting.fetchBatchListFailed'))
    const res: any = await batchApi.getBatchList({ page: 1, size: 100, status: 1 })
    console.log('批次列表响应6666:', res)

    if (res.code === 200) {
      const originDict = await getOriginDict()

      const options = (res.data.list || []).map((batch: any) => {
        const originName = originDict[batch.origin] || batch.origin || t('startSorting.unknownOrigin')
        return {
          value: batch.id,
          label: `${batch.batch_no} - ${batch.fruit_type}${t('startSorting.fruitUnit')} - ${originName} (${batch.total_count}${t('startSorting.pieces')})`
        }
      })

      batchOptions.value = options

      console.log('批次选项:', batchOptions.value)

      if (batchOptions.value.length === 1) {
        selectedBatch.value = batchOptions.value[0].value
      }
    } else {
      ElMessage.error(res.message || t('startSorting.fetchBatchListFailed'))
    }
  } catch (error) {
    console.error(t('startSorting.fetchBatchListFailed'), error)
    ElMessage.error(t('startSorting.fetchBatchListFailed'))
  }
}

// 获取已完成的批次列表（status=2 已完成）- 用于查看
const fetchViewBatchList = async () => {
  try {
    console.log(t('startSorting.fetchCompletedBatchListFailed'))
    const res: any = await batchApi.getBatchList({ page: 1, size: 100, status: 2 })
    console.log('已完成批次列表响应:', res)

    if (res.code === 200) {
      const originDict = await getOriginDict()

      viewBatchOptions.value = (res.data.list || []).map((batch: any) => {
        const originName = originDict[batch.origin] || batch.origin || t('startSorting.unknownOrigin')
        return {
          value: batch.id,
          label: `${batch.batch_no} - ${batch.fruit_type}${t('startSorting.fruitUnit')} - ${originName} (${batch.total_count}${t('startSorting.pieces')})`,
          status: batch.status
        }
      })
      console.log('查看批次选项:', viewBatchOptions.value)

      if (viewBatchOptions.value.length > 0 && !selectedViewBatch.value) {
        selectedViewBatch.value = viewBatchOptions.value[0].value
        await fetchPackingResult(selectedViewBatch.value)
      }
    } else {
      ElMessage.error(res.message || t('startSorting.fetchCompletedBatchListFailed'))
    }
  } catch (error) {
    console.error(t('startSorting.fetchCompletedBatchListFailed'), error)
    ElMessage.error(t('startSorting.fetchCompletedBatchListFailed'))
  }
}

// 切换查看批次
const handleViewBatchChange = async (batchId: number | null) => {
  if (batchId) {
    await fetchPackingResult(batchId)
  } else {
    // 清空选择时重置数据
    packingResult.value = {
      batch_no: '',
      fruit_type: '',
      origin: '',
      total_boxes: 0,
      average_weight: 0,
      match_rate: 0,
      unmatched_count: 0,
      unmatched_durians: [],
      unmatched_total_weight: 0,
      boxes: []
    }
  }
}

// 开始装箱算法
const handleGenerate = async () => {
  console.log(t('startSorting.startPacking'))
  console.log('选中的批次:', selectedBatch.value)
  console.log('大小果类型:', sizeType.value)
  console.log('误差范围:', maxError.value)
  console.log('目标最小重量:', targetMinWeight.value)
  console.log('目标最大重量:', targetMaxWeight.value)

  if (!selectedBatch.value) {
    ElMessage.warning(t('startSorting.selectBatchFirst'))
    return
  }

  if (targetMinWeight.value >= targetMaxWeight.value) {
    ElMessage.warning(t('startSorting.minWeightMustBeLessThanMax'))
    return
  }

  loading.value = true
  try {
    const apiUrl = `${import.meta.env.VITE_API_BASE_URL}/packing/match`
    console.log('请求 URL:', apiUrl)
    console.log('请求数据:', {
      batch_id: selectedBatch.value,
      size_type: sizeType.value,
      max_error: maxError.value,
      target_min: targetMinWeight.value,
      target_max: targetMaxWeight.value
    })

    const res = await fetch(apiUrl, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('auth-token')}`
      },
      body: JSON.stringify({
        batch_id: selectedBatch.value,
        size_type: sizeType.value,
        max_error: maxError.value,
        target_min: targetMinWeight.value,
        target_max: targetMaxWeight.value
      })
    })

    console.log('响应状态:', res.status)
    const data = await res.json()
    console.log('响应数据:', data)

    if (res.ok && data.code === 200) {
      ElMessage.success(t('startSorting.matchSuccess', { count: data.data?.box_count || 0 }))

      const completedBatchId = selectedBatch.value
      selectedBatch.value = null

      await Promise.all([
        fetchBatchList(),
        fetchViewBatchList()
      ])

      await fetchPackingResult(completedBatchId)
      selectedViewBatch.value = completedBatchId
    } else {
      ElMessage.error(data.detail || data.message || t('startSorting.matchFailed'))
    }
  } catch (error: any) {
    console.error(t('startSorting.packingFailed'), error)
    ElMessage.error(error.message || t('startSorting.packingFailed'))
  } finally {
    loading.value = false
  }
}

// 获取装箱结果
const fetchPackingResult = async (batchId: number) => {
  try {
    const apiUrl = `${import.meta.env.VITE_API_BASE_URL}/packing/result/${batchId}`
    console.log('请求URL:', apiUrl)

    const res = await fetch(apiUrl, {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('auth-token')}`
      }
    })

    console.log('响应状态:', res.status)

    if (!res.ok) {
      const errorData = await res.json().catch(() => ({}))
      console.error('API错误:', errorData)
      ElMessage.error(errorData.detail || t('startSorting.fetchPackingResultFailed'))
      return
    }

    const data = await res.json()
    console.log('响应数据:', data)

    if (data.code === 200) {
      packingResult.value = data.data
    } else {
      ElMessage.error(data.message || t('startSorting.fetchPackingResultFailed'))
    }
  } catch (error) {
    console.error(t('startSorting.fetchPackingResultFailed'), error)
    ElMessage.error(t('startSorting.fetchPackingResultFailed'))
  }
}

// 切换视图模式
const switchViewMode = (mode: 'grid' | 'list') => {
  viewMode.value = mode
}

// 下载数据到Excel
const handleDownload = () => {
  if (!packingResult.value.boxes || packingResult.value.boxes.length === 0) {
    ElMessage.warning(t('startSorting.noDataToDownload'))
    return
  }

  try {
    const workbook = XLSX.utils.book_new()

    const isLarge = packingResult.value.boxes[0]?.head_count === 6
    const colCount = isLarge ? 6 : 3

    const excelData: any[] = []

    const headers = [t('startSorting.id')]
    for (let i = 1; i <= colCount; i++) {
      headers.push(`${i}`)
    }
    headers.push(`${t('startSorting.totalWeight')}(Kg)`)
    excelData.push(headers)

    packingResult.value.boxes.forEach((box: any) => {
      const row: any[] = [box.box_id]

      for (let i = 0; i < colCount; i++) {
        if (box.durians[i]) {
          row.push(box.durians[i].id)
        } else {
          row.push('')
        }
      }

      row.push(box.total_weight)
      excelData.push(row)
    })

    const worksheet = XLSX.utils.aoa_to_sheet(excelData)

    const colWidths = [{ wch: 12 }]
    for (let i = 0; i < colCount; i++) {
      colWidths.push({ wch: 10 })
    }
    colWidths.push({ wch: 12 })
    worksheet['!cols'] = colWidths

    XLSX.utils.book_append_sheet(workbook, worksheet, 'Packing Data')

    const fileName = `${packingResult.value.batch_no}_${t('startSorting.packingResult')}.xlsx`

    XLSX.writeFile(workbook, fileName)

    ElMessage.success(t('startSorting.dataExported'))
  } catch (error) {
    console.error(t('startSorting.downloadFailed'), error)
    ElMessage.error(t('startSorting.downloadFailed'))
  }
}
// 重新生成装箱结果
const handleRegenerate = async () => {
  if (!packingResult.value || !packingResult.value.batch_no) {
    ElMessage.warning(t('startSorting.noPackingResultToReset'))
    return
  }

  await ElMessageBox.confirm(
    t('startSorting.confirmResetMessage'),
    t('startSorting.confirmReset'),
    {
      confirmButtonText: t('common.confirm'),
      cancelButtonText: t('common.cancel'),
      type: 'warning'
    }
  )

  try {
    const apiUrl = `${import.meta.env.VITE_API_BASE_URL}/packing/reset`

    const res = await fetch(apiUrl, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('auth-token')}`
      },
      body: JSON.stringify({
        batch_id: selectedViewBatch.value
      })
    })

    const data = await res.json()

    if (res.ok && data.code === 200) {
      ElMessage.success(data.message || t('startSorting.resetSuccess'))
      await Promise.all([
        fetchBatchList(),
        fetchViewBatchList()
      ])
      packingResult.value = {
        batch_no: '',
        fruit_type: '',
        origin: '',
        total_boxes: 0,
        average_weight: 0,
        match_rate: 0,
        unmatched_count: 0,
        unmatched_durians: [],
        unmatched_total_weight: 0,
        boxes: []
      }
      selectedViewBatch.value = null
    } else {
      ElMessage.error(data.detail || data.message || t('startSorting.resetFailed'))
    }
  } catch (error: any) {
    if (error !== 'cancel') {
      console.error(t('startSorting.resetPackingResultFailed'), error)
      ElMessage.error(error.message || t('startSorting.resetPackingResultFailed'))
    }
  }
}

// 暴露方法给父组件调用
defineExpose({
  fetchPackingResult
})

// 组件挂载时获取批次列表
onMounted(async () => {
  console.log('StartSorting 组件已挂载')
  // 同时获取两个批次列表，避免打开下拉框时卡顿
  await Promise.all([
    fetchBatchList(),        // 获取可装箱的批次（进行中）
    fetchViewBatchList()     // 获取可查看的批次（已完成）
  ])
})
</script>
