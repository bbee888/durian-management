<template>
  <div class="min-h-screen bg-slate-50 dark:bg-slate-900 flex flex-col">
    <!-- 独立Header -->
    <header class="h-14 sm:h-16 border-b border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-800 px-3 sm:px-6 flex items-center justify-between sticky top-0 z-10 shadow-sm">
      <div class="flex items-center gap-2 sm:gap-4">
        <div class="bg-primary p-1.5 sm:p-2 rounded-lg text-white">
          <i class="ri-scales-3-line text-lg sm:text-xl"></i>
        </div>
        <div>
          <h1 class="text-sm sm:text-base font-bold text-slate-900 dark:text-white">{{ t('collection.pageTitle') }}</h1>
        </div>
      </div>
      <div class="flex items-center gap-1 sm:gap-2">
        <LanguageSelector />
        <el-dropdown>
          <div class="flex items-center gap-2 sm:gap-3 px-2 sm:px-3 py-2 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700 cursor-pointer transition-colors">
            <div class="w-7 h-7 sm:w-8 sm:h-8 rounded-full bg-primary/10 flex items-center justify-center overflow-hidden">
              <img :src="`https://picsum.photos/seed/${userInfo.username || 'default'}/100/100`" alt="User Profile" class="w-full h-full object-cover" referrerpolicy="no-referrer" />
            </div>
            <div class="hidden sm:block">
              <p class="text-xs sm:text-sm font-bold">{{ userInfo.username || t('collection.notLoggedIn') }}</p>
              <p class="text-xs text-slate-500 dark:text-slate-400">{{ userInfo.company_name || t('collection.notSetCompany') }}</p>
            </div>
            <el-icon class="text-slate-400"><ArrowDown /></el-icon>
          </div>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item @click="router.push('/profile')">
                <div class="flex items-center gap-2">
                  <el-icon><User /></el-icon>
                  <span>{{ t('profile.title') }}</span>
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
    <div class="flex-1 p-2 sm:p-4 lg:p-6">
      <div class="space-y-6">
        <!-- Tab标签页 -->
        <div class="bg-white dark:bg-slate-800 rounded shadow border border-slate-200 dark:border-slate-700 overflow-hidden">
          <el-tabs v-model="activeTab" class="collection-tabs">
            <!-- Tab 1: 批次采集 -->
            <el-tab-pane :label="t('collection.dataCollection')" name="collect">
              <div class="p-3 sm:p-6">
                <h3 class="text-base sm:text-lg font-semibold mb-3 sm:mb-4 text-slate-800 dark:text-white">{{ t('collection.receiveInfoEntry') }}</h3>
                <el-form :model="collectForm" size="large" label-position="top" label-width="100px" class="w-full">
                  <!-- 第一行：日期 -->
                  <el-form-item :label="t('collection.date')" required>
                    <el-date-picker
                      v-model="collectForm.receive_date"
                      type="date"
                      :placeholder="t('collection.selectDate')"
                      value-format="YYYY-MM-DD"
                      style="width: 100%"
                    />
                  </el-form-item>
                  <!-- 车牌号 -->
                  <el-form-item :label="t('collection.licensePlate')" required>
                    <el-select v-model="collectForm.license_plate" :placeholder="t('collection.selectOrInputLicensePlate')" filterable allow-create clearable style="width: 100%">
                      <el-option v-for="plate in licensePlates" :key="plate.id" :label="plate.license_plate" :value="plate.license_plate" />
                    </el-select>
                  </el-form-item>
                  <!-- 品种 -->
                  <el-form-item :label="t('collection.fruitVariety')" required>
                    <el-select v-model="collectForm.variety_id" :placeholder="t('collection.selectVariety')" filterable allow-create clearable style="width: 100%">
                      <el-option v-for="v in varieties" :key="v.id" :label="v.variety_name" :value="v.id" />
                    </el-select>
                  </el-form-item>
                  <!-- 等级 -->
                  <el-form-item :label="t('collection.specGrade')" required>
                    <el-select v-model="collectForm.grade_id" :placeholder="t('collection.selectGrade')" filterable allow-create clearable style="width: 100%">
                      <el-option v-for="g in grades" :key="g.id" :label="g.grade_name" :value="g.id" />
                    </el-select>
                  </el-form-item>
                  <!-- 总重量 -->
                  <el-form-item :label="t('collection.totalWeightKg')" required>
                    <el-input-number v-model="collectForm.total_weight" :min="0" :precision="2" :step="1" style="width: 100%" />
                  </el-form-item>
                  <!-- 照片 -->
                  <el-form-item :label="t('collection.photoUploadLabel')" required>
                    <input
                      ref="cameraInputRef"
                      type="file"
                      accept="image/*"
                      capture="environment"
                      style="display: none"
                      @change="handleCameraCapture"
                    />
                    <div v-if="!photoUrl" class="camera-trigger" @click="triggerCamera">
                      <div class="flex flex-col items-center gap-1">
                        <el-icon :size="32"><Camera /></el-icon>
                        <span class="text-xs">{{ t('collection.clickToTakePhoto') }}</span>
                      </div>
                    </div>
                    <div v-else class="photo-preview">
                      <img :src="photoUrl" alt="photo" />
                      <div class="photo-preview-actions">
                        <el-icon :size="20" @click="handleReTakePhoto"><RefreshRight /></el-icon>
                        <el-icon :size="20" @click="handlePhotoRemove"><Delete /></el-icon>
                      </div>
                    </div>
                    <p class="text-xs text-slate-500 mt-1">{{ t('collection.cameraOnlyHint') }}</p>
                  </el-form-item>
                  <!-- 按钮行 -->
                  <el-form-item>
                    <div class="flex flex-col sm:flex-row gap-2 w-full">
                      <el-button type="primary" @click="handleSubmit" :loading="submitting" class="flex-1">{{ t('collection.submitRecord') }}</el-button>
                      <el-button @click="handleReset" class="flex-1">{{ t('common.reset') }}</el-button>
                    </div>
                  </el-form-item>
                </el-form>
              </div>
            </el-tab-pane>

            <!-- Tab 2: 采集记录 -->
            <el-tab-pane :label="t('collection.viewRecords')" name="records">
              <div class="p-3 sm:p-4">
                <div class="flex flex-col sm:flex-row sm:items-center gap-2 sm:gap-4 mb-3 sm:mb-4">
                  <div class="flex flex-wrap items-center gap-2">
                    <el-date-picker
                      v-model="filterDate"
                      type="daterange"
                      range-separator="-"
                      :start-placeholder="t('collection.startDate')"
                      :end-placeholder="t('collection.endDate')"
                      value-format="YYYY-MM-DD"
                      size="small"
                      class="!w-40 sm:!w-52"
                      @change="loadRecords"
                    />
                    <el-select v-model="filterLicensePlate" :placeholder="t('collection.all')" clearable size="small" class="!w-24 sm:!w-32" @change="loadRecords">
                      <el-option v-for="plate in licensePlates" :key="plate.id" :label="plate.license_plate" :value="plate.license_plate" />
                    </el-select>
                    <el-select v-model="filterGrade" :placeholder="t('collection.all')" clearable size="small" class="!w-20 sm:!w-24" @change="loadRecords">
                      <el-option v-for="g in grades" :key="g.id" :label="g.grade_name" :value="g.id" />
                    </el-select>
                  </div>
                  <div class="flex items-center gap-2">
                    <el-button size="small" @click="handleClearFilters">{{ t('collection.clearFilters') }}</el-button>
                    <el-dropdown @command="handleExportCommand">
                      <el-button type="success" size="small" :loading="exporting">
                        <el-icon class="mr-1"><Download /></el-icon>{{ t('collection.exportData') }}
                      </el-button>
                      <template #dropdown>
                        <el-dropdown-menu>
                          <el-dropdown-item command="csv">{{ t('collection.exportCsv') }}</el-dropdown-item>
                          <el-dropdown-item command="pdf">{{ t('collection.exportPdfWithImages') }}</el-dropdown-item>
                        </el-dropdown-menu>
                      </template>
                    </el-dropdown>
                  </div>
                  <div class="text-xs sm:text-sm text-slate-500 sm:ml-auto">
                    {{ t('collection.totalRecords', { total }) }}
                  </div>
                </div>

                <div class="overflow-x-auto -mx-3 px-3 sm:mx-0 sm:px-0">
                  <el-table :data="records" v-loading="loading" stripe border class="w-full sm:min-w-full">
                    <el-table-column prop="receive_date" :label="t('collection.collectDate')" />
                    <el-table-column prop="license_plate" :label="t('collection.licensePlate')" />
                    <el-table-column prop="variety_name" :label="t('collection.variety')" show-overflow-tooltip />
                    <el-table-column prop="grade_name" :label="t('collection.grade')" />
                    <el-table-column prop="total_weight" :label="t('collection.totalWeightKg')">
                      <template #default="{ row }">
                        {{ row.total_weight?.toFixed(2) }}
                      </template>
                    </el-table-column>
                    <el-table-column prop="create_time" :label="t('collection.createTime')" width="110" />
                    <el-table-column :label="t('common.operation')" width="130" fixed="right">
                      <template #default="{ row }">
                        <el-button type="primary" size="small" text @click="handleViewDetail(row)">{{ t('common.viewDetail') }}</el-button>
                        <el-button type="danger" size="small" text @click="handleDeleteRecord(row.id)">{{ t('common.delete') }}</el-button>
                      </template>
                    </el-table-column>
                  </el-table>
                </div>

                <!-- 详情弹窗 -->
                <el-dialog v-model="detailVisible" :title="t('common.viewDetail')" :width="dialogWidth" destroy-on-close class="detail-dialog">
                  <div v-if="currentRecord" class="space-y-3 text-sm">
                    <div class="flex flex-col sm:flex-row sm:justify-between border-b border-slate-200 dark:border-slate-700 pb-2 gap-1">
                      <span class="text-slate-500">{{ t('collection.receiveDate') }}</span>
                      <span class="font-medium">{{ currentRecord.receive_date }}</span>
                    </div>
                    <div class="flex flex-col sm:flex-row sm:justify-between border-b border-slate-200 dark:border-slate-700 pb-2 gap-1">
                      <span class="text-slate-500">{{ t('collection.licensePlate') }}</span>
                      <span class="font-medium">{{ currentRecord.license_plate }}</span>
                    </div>
                    <div class="flex flex-col sm:flex-row sm:justify-between border-b border-slate-200 dark:border-slate-700 pb-2 gap-1">
                      <span class="text-slate-500">{{ t('collection.variety') }}</span>
                      <span class="font-medium">{{ currentRecord.variety_name }}</span>
                    </div>
                    <div class="flex flex-col sm:flex-row sm:justify-between border-b border-slate-200 dark:border-slate-700 pb-2 gap-1">
                      <span class="text-slate-500">{{ t('collection.grade') }}</span>
                      <span class="font-medium">{{ currentRecord.grade_name }}</span>
                    </div>
                    <div class="flex flex-col sm:flex-row sm:justify-between border-b border-slate-200 dark:border-slate-700 pb-2 gap-1">
                      <span class="text-slate-500">{{ t('collection.totalWeight') }}</span>
                      <span class="font-medium">{{ currentRecord.total_weight?.toFixed(2) }} KG</span>
                    </div>
                    <div class="flex flex-col sm:flex-row sm:justify-between border-b border-slate-200 dark:border-slate-700 pb-2 gap-1">
                      <span class="text-slate-500">{{ t('collection.createTime') }}</span>
                      <span class="font-medium">{{ currentRecord.create_time }}</span>
                    </div>
                    <div v-if="currentRecord.photo_url" class="pt-2">
                      <span class="text-slate-500 block mb-2">{{ t('collection.photo') }}</span>
                      <el-image :src="`${imageBaseUrl}${currentRecord.photo_url}`" :preview-src-list="[`${imageBaseUrl}${currentRecord.photo_url}`]" fit="cover" class="w-24 h-24 sm:w-32 sm:h-32 rounded border border-slate-200 dark:border-slate-700" />
                    </div>
                  </div>
                </el-dialog>

                <div class="mt-3 sm:mt-4">
                  <el-pagination
                    v-model:current-page="currentPage"
                    v-model:page-size="pageSize"
                    :total="total"
                    :page-sizes="[10, 20, 50, 100]"
                    :small="true"
                    layout="total, prev, pager, next"
                    @size-change="loadRecords"
                    @current-change="loadRecords"
                  />
                </div>
              </div>
            </el-tab-pane>

            <!-- Tab 3: 字典管理 -->
            <el-tab-pane :label="t('collection.dictManagement')" name="dict">
              <div class="p-3 sm:p-4">
                <el-tabs type="border-card" class="dict-tabs">
                  <!-- 品种管理 -->
                  <el-tab-pane :label="t('collection.fruitVarietyMgmt')">
                    <div class="flex flex-col sm:flex-row items-start sm:items-center gap-2 sm:gap-4 mb-3 sm:mb-4">
                      <el-input v-model="newVariety" :placeholder="t('collection.inputNewVariety')" size="small" class="!w-full sm:!w-40" />
                      <el-button type="primary" size="small" @click="handleAddVariety">{{ t('common.add') }}</el-button>
                    </div>
                    <div class="overflow-x-auto -mx-3 px-3 sm:mx-0 sm:px-0">
                      <el-table :data="varieties" stripe border class="min-w-[200px]">
                        <el-table-column prop="id" label="ID" width="50" align="center" />
                        <el-table-column prop="variety_name" :label="t('collection.varietyName')" />
                        <el-table-column :label="t('common.operation')" width="70">
                          <template #default="{ row }">
                            <el-button type="danger" size="small" text @click="handleDeleteVariety(row.id)">{{ t('common.delete') }}</el-button>
                          </template>
                        </el-table-column>
                      </el-table>
                    </div>
                  </el-tab-pane>

                  <!-- 等级管理 -->
                  <el-tab-pane :label="t('collection.specGradeMgmt')">
                    <div class="flex flex-col sm:flex-row items-start sm:items-center gap-2 sm:gap-4 mb-3 sm:mb-4">
                      <el-input v-model="newGrade" :placeholder="t('collection.inputNewGrade')" size="small" class="!w-full sm:!w-40" />
                      <el-button type="primary" size="small" @click="handleAddGrade">{{ t('common.add') }}</el-button>
                    </div>
                    <div class="overflow-x-auto -mx-3 px-3 sm:mx-0 sm:px-0">
                      <el-table :data="grades" stripe border class="min-w-[200px]">
                        <el-table-column prop="id" label="ID" width="50" align="center" />
                        <el-table-column prop="grade_name" :label="t('collection.gradeName')" />
                        <el-table-column :label="t('common.operation')" width="70">
                          <template #default="{ row }">
                            <el-button type="danger" size="small" text @click="handleDeleteGrade(row.id)">{{ t('common.delete') }}</el-button>
                          </template>
                        </el-table-column>
                      </el-table>
                    </div>
                  </el-tab-pane>

                  <!-- 车牌管理 -->
                  <el-tab-pane :label="t('collection.licensePlateMgmt')">
                    <div class="flex flex-col sm:flex-row items-start sm:items-center gap-2 sm:gap-4 mb-3 sm:mb-4">
                      <el-input v-model="newLicensePlate" :placeholder="t('collection.inputNewLicensePlate')" size="small" class="!w-full sm:!w-40" />
                      <el-button type="primary" size="small" @click="handleAddLicensePlate">{{ t('common.add') }}</el-button>
                    </div>
                    <div class="overflow-x-auto -mx-3 px-3 sm:mx-0 sm:px-0">
                      <el-table :data="licensePlates" stripe border class="min-w-[200px]">
                        <el-table-column prop="id" label="ID" width="50" align="center" />
                        <el-table-column prop="license_plate" :label="t('collection.licensePlateNumber')" />
                        <el-table-column :label="t('common.operation')" width="70">
                          <template #default="{ row }">
                            <el-button type="danger" size="small" text @click="handleDeleteLicensePlate(row.id)">{{ t('common.delete') }}</el-button>
                          </template>
                        </el-table-column>
                      </el-table>
                    </div>
                  </el-tab-pane>
                </el-tabs>
              </div>
            </el-tab-pane>
          </el-tabs>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { ElMessage } from 'element-plus'
import { User, SwitchButton, ArrowDown, Camera, Download, RefreshRight, Delete } from '@element-plus/icons-vue'
import { jsPDF } from 'jspdf'
import html2canvas from 'html2canvas'
import { weightCollectionApi } from '@/api/weightCollection'
import LanguageSelector from '@/components/LanguageSelector.vue'

const router = useRouter()
const { t, locale } = useI18n()

// API 基础地址（用于拼接图片完整 URL）
const baseUrl = import.meta.env.VITE_API_BASE_URL
// 图片基础地址（去掉 /api 后缀）
const imageBaseUrl = baseUrl.replace(/\/api$/, '')

// 响应式弹窗宽度
const dialogWidth = computed(() => {
  return window.innerWidth < 640 ? '90%' : '500px'
})

// 用户信息
const userInfo = ref<any>({
  username: '',
  company_name: '',
})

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

const handleLogoutClick = async () => {
  localStorage.removeItem('auth-token')
  localStorage.removeItem('user-info')
  router.push('/login')
}

onMounted(() => {
  loadUserInfo()
  loadDictionaries()
  loadRecords()
})

// Tab状态
const activeTab = ref('collect')

// 获取当天日期
const getToday = () => {
  const today = new Date()
  const year = today.getFullYear()
  const month = String(today.getMonth() + 1).padStart(2, '0')
  const day = String(today.getDate()).padStart(2, '0')
  return `${year}-${month}-${day}`
}

// 采集表单
const collectForm = reactive({
  receive_date: getToday(),
  license_plate: '',
  variety_id: null as number | null,
  grade_id: null as number | null,
  total_weight: 0,
  photo: null as File | null,
})
const submitting = ref(false)
const cameraInputRef = ref<HTMLInputElement | null>(null)
const photoUrl = ref('')
const submitResult = ref<any>(null)

// 字典数据
const varieties = ref<any[]>([])
const grades = ref<any[]>([])
const licensePlates = ref<any[]>([])
const newVariety = ref('')
const newGrade = ref('')
const newLicensePlate = ref('')

// 记录列表
const records = ref<any[]>([])
const loading = ref(false)
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(20)
const filterDate = ref<[string, string] | null>(null)
const filterLicensePlate = ref<string | null>(null)
const filterGrade = ref<number | null>(null)
const exporting = ref(false)
const detailVisible = ref(false)
const currentRecord = ref<any>(null)

// 查看详情
const handleViewDetail = (row: any) => {
  currentRecord.value = row
  detailVisible.value = true
}

// 给图片添加时间戳水印
const addTimestampWatermark = async (file: File): Promise<File> => {
  return new Promise((resolve, reject) => {
    const img = new Image()
    const url = URL.createObjectURL(file)

    img.onload = () => {
      const canvas = document.createElement('canvas')
      canvas.width = img.width
      canvas.height = img.height
      const ctx = canvas.getContext('2d')!

      // 绘制原图
      ctx.drawImage(img, 0, 0)

      // 时间戳文本
      const now = new Date()
      const timestamp = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')} ${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}:${String(now.getSeconds()).padStart(2, '0')}`

      // 计算字体大小（根据图片宽度自适应）
      const fontSize = Math.max(14, Math.floor(img.width / 25))
      ctx.font = `bold ${fontSize}px Arial, sans-serif`
      ctx.textBaseline = 'bottom'

      // 文字位置（左下角）
      const padding = fontSize
      const x = padding
      const y = img.height - padding

      // 绘制文字阴影背景（提高可读性）
      const textWidth = ctx.measureText(timestamp).width
      ctx.fillStyle = 'rgba(0, 0, 0, 0.5)'
      ctx.fillRect(x - 4, y - fontSize - 4, textWidth + 8, fontSize + 8)

      // 绘制文字
      ctx.fillStyle = 'rgba(255, 255, 255, 0.95)'
      ctx.fillText(timestamp, x, y)

      // 转换为 Blob → File
      canvas.toBlob((blob) => {
        URL.revokeObjectURL(url)
        if (blob) {
          const newFile = new File([blob], file.name, { type: file.type, lastModified: Date.now() })
          resolve(newFile)
        } else {
          reject(new Error('Canvas to Blob failed'))
        }
      }, file.type, 0.92)
    }

    img.onerror = () => {
      URL.revokeObjectURL(url)
      reject(new Error('Image load failed'))
    }

    img.src = url
  })
}

// 加载字典数据
const loadDictionaries = async () => {
  try {
    const [varietyRes, gradeRes, plateRes] = await Promise.all([
      weightCollectionApi.getVarieties(),
      weightCollectionApi.getGrades(),
      weightCollectionApi.getLicensePlates(),
    ])
    varieties.value = varietyRes || []
    grades.value = gradeRes || []
    licensePlates.value = plateRes || []
  } catch (error) {
    console.error('加载字典失败:', error)
  }
}

// 加载记录
const loadRecords = async () => {
  loading.value = true
  try {
    const res: any = await weightCollectionApi.getRecords({
      page: currentPage.value,
      size: pageSize.value,
      start_date: filterDate.value?.[0],
      end_date: filterDate.value?.[1],
      license_plate: filterLicensePlate.value,
      grade_id: filterGrade.value,
    })
    if (res.code === 200) {
      records.value = res.data || []
      total.value = res.total || 0
    }
  } catch (error) {
    console.error('加载记录失败:', error)
  } finally {
    loading.value = false
  }
}

// 清除筛选
const handleClearFilters = () => {
  filterDate.value = null
  filterLicensePlate.value = null
  filterGrade.value = null
  loadRecords()
}

// 下拉导出命令
const handleExportCommand = (command: string) => {
  if (command === 'csv') {
    handleExportCsv()
  } else if (command === 'pdf') {
    handleExportPdf()
  }
}

// 导出 CSV
const handleExportCsv = async () => {
  exporting.value = true
  try {
    const res: any = await weightCollectionApi.getRecords({
      page: 1,
      size: 10000,
      start_date: filterDate.value?.[0],
      end_date: filterDate.value?.[1],
      license_plate: filterLicensePlate.value,
      grade_id: filterGrade.value,
    })
    const data = res.data || []
    if (data.length === 0) {
      ElMessage.warning(t('collection.noDataToExport'))
      return
    }
    // 生成CSV
    const headers = [t('collection.collectDate'), t('collection.licensePlate'), t('collection.variety'), t('collection.grade'), t('collection.totalWeightKg'), t('collection.createTime')]
    const rows = data.map((item: any) => [
      item.receive_date,
      item.license_plate,
      item.variety_name,
      item.grade_name,
      item.total_weight?.toFixed(2),
      item.create_time,
    ])
    const csvContent = [headers, ...rows].map(row => row.map((cell: any) => `"${cell || ''}"`).join(',')).join('\n')
    const BOM = '\uFEFF'
    const blob = new Blob([BOM + csvContent], { type: 'text/csv;charset=utf-8' })
    const url = URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.download = `${t('collection.title')}_${new Date().toISOString().slice(0, 10)}.csv`
    link.click()
    URL.revokeObjectURL(url)
    ElMessage.success(t('collection.exportSuccess', { count: data.length }))
  } catch (error) {
    console.error(t('common.error'), error)
    ElMessage.error(t('common.error'))
  } finally {
    exporting.value = false
  }
}

// 图片 URL 转 Base64
const imageUrlToBase64 = async (url: string): Promise<string | null> => {
  try {
    const response = await fetch(url)
    const blob = await response.blob()
    return new Promise((resolve) => {
      const reader = new FileReader()
      reader.onloadend = () => resolve(reader.result as string)
      reader.readAsDataURL(blob)
    })
  } catch (e) {
    console.error('图片加载失败:', url, e)
    return null
  }
}

// 导出 PDF（含图片）- 使用 html2canvas 截图方案，解决 jsPDF 不支持中文/泰文/越南文字体问题
const handleExportPdf = async () => {
  exporting.value = true

  // 强制同步语言状态
  const savedLang = localStorage.getItem('language')
  const validLangs = ['zh-CN', 'th-TH', 'vi-VN']
  if (savedLang && validLangs.includes(savedLang) && locale.value !== savedLang) {
    console.warn('[PDF Export] Locale mismatch detected, syncing:', locale.value, '->', savedLang)
    locale.value = savedLang as any
  }
  console.log('[PDF Export] Current locale:', locale.value)

  try {
    const res: any = await weightCollectionApi.getRecords({
      page: 1,
      size: 10000,
      start_date: filterDate.value?.[0],
      end_date: filterDate.value?.[1],
      license_plate: filterLicensePlate.value,
      grade_id: filterGrade.value,
    })
    const data = res.data || []
    if (data.length === 0) {
      ElMessage.warning(t('collection.noDataToExport'))
      return
    }

    const doc = new jsPDF({ orientation: 'landscape', unit: 'mm', format: 'a4' })
    const pageWidth = doc.internal.pageSize.getWidth()
    const pageHeight = doc.internal.pageSize.getHeight()

    // === 第一页：表格页 ===
    // 构建临时 HTML 用于截图（浏览器自动处理多语言字体）
    const tableHtml = document.createElement('div')
    tableHtml.style.cssText = 'position:fixed;left:-9999px;top:0;width:1100px;padding:24px;background:#fff;font-family:system-ui,-apple-system,sans-serif;'
    tableHtml.innerHTML = `
      <h2 style="margin:0 0 8px;font-size:20px;">${t('collection.title')}</h2>
      <div style="font-size:12px;color:#666;margin-bottom:12px;">${t('common.export')}: ${new Date().toLocaleString()} &nbsp;|&nbsp; ${t('collection.totalRecords', { total: data.length })}</div>
      <table style="width:100%;border-collapse:collapse;font-size:12px;">
        <thead>
          <tr style="background:#3b82f6;color:#fff;">
            <th style="padding:8px 10px;border:1px solid #ddd;text-align:left;">${t('collection.date')}</th>
            <th style="padding:8px 10px;border:1px solid #ddd;text-align:left;">${t('collection.licensePlate')}</th>
            <th style="padding:8px 10px;border:1px solid #ddd;text-align:left;">${t('collection.variety')}</th>
            <th style="padding:8px 10px;border:1px solid #ddd;text-align:left;">${t('collection.grade')}</th>
            <th style="padding:8px 10px;border:1px solid #ddd;text-align:left;">${t('collection.totalWeight')}</th>
            <th style="padding:8px 10px;border:1px solid #ddd;text-align:left;">${t('collection.createTime')}</th>
          </tr>
        </thead>
        <tbody>
          ${data.map((item: any, idx: number) => `
            <tr style="background:${idx % 2 === 0 ? '#fff' : '#f8fafc'};">
              <td style="padding:6px 10px;border:1px solid #ddd;">${item.receive_date || ''}</td>
              <td style="padding:6px 10px;border:1px solid #ddd;">${item.license_plate || ''}</td>
              <td style="padding:6px 10px;border:1px solid #ddd;">${item.variety_name || ''}</td>
              <td style="padding:6px 10px;border:1px solid #ddd;">${item.grade_name || ''}</td>
              <td style="padding:6px 10px;border:1px solid #ddd;">${item.total_weight?.toFixed(2) || ''}</td>
              <td style="padding:6px 10px;border:1px solid #ddd;">${item.create_time || ''}</td>
            </tr>
          `).join('')}
        </tbody>
      </table>
    `
    document.body.appendChild(tableHtml)
    const tableCanvas = await html2canvas(tableHtml, { scale: 2, useCORS: true, backgroundColor: '#ffffff' })
    document.body.removeChild(tableHtml)

    const tableImgData = tableCanvas.toDataURL('image/png')
    const imgWidth = pageWidth - 20
    const imgHeight = (tableCanvas.height * imgWidth) / tableCanvas.width
    // 如果内容超过一页，需要分页
    if (imgHeight <= pageHeight - 15) {
      doc.addImage(tableImgData, 'PNG', 10, 5, imgWidth, imgHeight)
    } else {
      // 分页处理：把长图按页高切分
      const pageContentHeight = pageHeight - 15
      const totalPages = Math.ceil(imgHeight / pageContentHeight)
      for (let p = 0; p < totalPages; p++) {
        if (p > 0) doc.addPage()
        doc.addImage(tableImgData, 'PNG', 10, 5 - p * pageContentHeight, imgWidth, imgHeight)
      }
    }

    // === 图片详情页 ===
    let hasImages = false
    for (let i = 0; i < data.length; i++) {
      const item = data[i]
      if (item.photo_url) {
        hasImages = true
        doc.addPage()

        // 详情页标题也用 html2canvas 截图（确保多语言字体正确）
        const detailHtml = document.createElement('div')
        detailHtml.style.cssText = 'position:fixed;left:-9999px;top:0;width:1100px;padding:24px;background:#fff;font-family:system-ui,-apple-system,sans-serif;'
        detailHtml.innerHTML = `
          <h3 style="margin:0 0 8px;font-size:16px;">${t('collection.recordDetail')} - ${item.receive_date} / ${item.license_plate}</h3>
          <div style="font-size:13px;color:#333;">
            <span style="margin-right:24px;">${t('collection.variety')}: ${item.variety_name || '-'}</span>
            <span style="margin-right:24px;">${t('collection.grade')}: ${item.grade_name || '-'}</span>
            <span>${t('collection.totalWeight')}: ${item.total_weight?.toFixed(2) || '-'} KG</span>
          </div>
        `
        document.body.appendChild(detailHtml)
        const detailCanvas = await html2canvas(detailHtml, { scale: 2, useCORS: true, backgroundColor: '#ffffff' })
        document.body.removeChild(detailHtml)

        const detailImgData = detailCanvas.toDataURL('image/png')
        const detailImgWidth = pageWidth - 20
        const detailImgHeight = (detailCanvas.height * detailImgWidth) / detailCanvas.width
        doc.addImage(detailImgData, 'PNG', 10, 5, detailImgWidth, detailImgHeight)

        // 现场照片
        const imageUrl = `${imageBaseUrl}${item.photo_url}`
        const base64 = await imageUrlToBase64(imageUrl)
        if (base64) {
          const photoWidth = pageWidth - 20
          const photoHeight = photoWidth * 0.6
          doc.addImage(base64, 'JPEG', 10, 5 + detailImgHeight + 5, photoWidth, photoHeight)
        }
      }
    }

    doc.save(`${t('collection.title')}_${new Date().toISOString().slice(0, 10)}.pdf`)
    ElMessage.success(`${t('collection.title')} PDF ${t('common.success')}${hasImages ? ` (${t('collection.photo')})` : ''}`)
  } catch (error) {
    console.error('PDF export failed:', error)
    ElMessage.error(t('collection.pdfExportFailed'))
  } finally {
    exporting.value = false
  }
}

// 提交记录
const handleSubmit = async () => {
  if (!collectForm.receive_date) {
    ElMessage.warning(t('collection.pleaseSelectReceiveDate'))
    return
  }
  if (!collectForm.license_plate) {
    ElMessage.warning(t('collection.pleaseSelectOrInputLicensePlate'))
    return
  }
  if (!collectForm.variety_id) {
    ElMessage.warning(t('collection.pleaseSelectVariety'))
    return
  }
  if (!collectForm.grade_id) {
    ElMessage.warning(t('collection.pleaseSelectGrade'))
    return
  }
  if (!collectForm.total_weight || collectForm.total_weight <= 0) {
    ElMessage.warning(t('collection.pleaseInputValidWeight'))
    return
  }
  if (!collectForm.photo) {
    ElMessage.warning(t('collection.pleaseUploadPhoto'))
    return
  }

  submitting.value = true
  try {
    const formData = new FormData()
    formData.append('receive_date', collectForm.receive_date)
    formData.append('license_plate', collectForm.license_plate)
    formData.append('variety_id', String(collectForm.variety_id!))
    formData.append('grade_id', String(collectForm.grade_id!))
    formData.append('total_weight', String(collectForm.total_weight))
    formData.append('photo', collectForm.photo)

    const res = await weightCollectionApi.createRecord(formData)
    if (res.id) {
      ElMessage.success(t('common.success'))
      submitResult.value = res
      console.log('提交结果:', res)
      handleReset()
      loadRecords()
      loadDictionaries()
    }
  } catch (error) {
    console.error(t('collection.submitFailed'), error)
    ElMessage.error(t('common.error'))
  } finally {
    submitting.value = false
  }
}

// 重置表单（保留车牌号、品种、等级）
const handleReset = () => {
  collectForm.receive_date = getToday()
  collectForm.total_weight = 0
  collectForm.photo = null
  submitResult.value = null
  photoUrl.value = ''
  // 重置原生 input，允许再次选择同一文件
  if (cameraInputRef.value) {
    cameraInputRef.value.value = ''
  }
}

// 触发摄像头拍照
const triggerCamera = () => {
  cameraInputRef.value?.click()
}

// 摄像头拍照回调（添加时间戳水印）
const handleCameraCapture = async (event: Event) => {
  const input = event.target as HTMLInputElement
  const file = input.files?.[0]
  if (!file) return

  try {
    const watermarkedFile = await addTimestampWatermark(file)
    collectForm.photo = watermarkedFile
    photoUrl.value = URL.createObjectURL(watermarkedFile)
  } catch (error) {
    console.error('Watermark failed, using original:', error)
    collectForm.photo = file
    photoUrl.value = URL.createObjectURL(file)
  }
}

// 重拍
const handleReTakePhoto = () => {
  // 清除当前图片
  collectForm.photo = null
  photoUrl.value = ''
  if (cameraInputRef.value) {
    cameraInputRef.value.value = ''
  }
  // 重新打开摄像头
  triggerCamera()
}

// 移除图片
const handlePhotoRemove = () => {
  collectForm.photo = null
  photoUrl.value = ''
  if (cameraInputRef.value) {
    cameraInputRef.value.value = ''
  }
}

// 添加品种
const handleAddVariety = async () => {
  if (!newVariety.value.trim()) {
    ElMessage.warning(t('collection.pleaseInputVarietyName'))
    return
  }
  try {
    await weightCollectionApi.createVariety({ variety_name: newVariety.value })
    ElMessage.success(t('common.success'))
    newVariety.value = ''
    loadDictionaries()
  } catch (error: any) {
    ElMessage.error(error.message || t('common.error'))
  }
}

// 删除品种
const handleDeleteVariety = async (id: number) => {
  try {
    await weightCollectionApi.deleteVariety(id)
    ElMessage.success(t('common.success'))
    loadDictionaries()
  } catch (error) {
    console.error('Delete variety failed:', error)
  }
}

// 添加等级
const handleAddGrade = async () => {
  if (!newGrade.value.trim()) {
    ElMessage.warning(t('collection.pleaseInputGradeName'))
    return
  }
  try {
    await weightCollectionApi.createGrade({ grade_name: newGrade.value })
    ElMessage.success(t('common.success'))
    newGrade.value = ''
    loadDictionaries()
  } catch (error: any) {
    ElMessage.error(error.message || t('common.error'))
  }
}

// 删除等级
const handleDeleteGrade = async (id: number) => {
  try {
    await weightCollectionApi.deleteGrade(id)
    ElMessage.success(t('common.success'))
    loadDictionaries()
  } catch (error) {
    console.error('Delete grade failed:', error)
  }
}

// 添加车牌
const handleAddLicensePlate = async () => {
  if (!newLicensePlate.value.trim()) {
    ElMessage.warning(t('collection.pleaseInputLicensePlate'))
    return
  }
  try {
    await weightCollectionApi.createLicensePlate({ license_plate: newLicensePlate.value })
    ElMessage.success(t('common.success'))
    newLicensePlate.value = ''
    loadDictionaries()
  } catch (error: any) {
    ElMessage.error(error.message || t('common.error'))
  }
}

// 删除车牌
const handleDeleteLicensePlate = async (id: number) => {
  try {
    await weightCollectionApi.deleteLicensePlate(id)
    ElMessage.success(t('common.success'))
    loadDictionaries()
  } catch (error) {
    console.error('Delete license plate failed:', error)
  }
}

// 删除记录
const handleDeleteRecord = async (id: number) => {
  try {
    await weightCollectionApi.deleteRecord(id)
    ElMessage.success(t('common.success'))
    loadRecords()
  } catch (error) {
    console.error('Delete record failed:', error)
  }
}
</script>

<style scoped>
.collection-tabs :deep(.el-tabs__header) {
  margin: 0;
  background-color: #f5f7fa;
  padding: 0 16px;
}

.collection-tabs :deep(.el-tabs__nav-wrap::after) {
  height: 1px;
}

/* 拍照按钮 */
.camera-trigger {
  width: 148px;
  height: 148px;
  border: 1px dashed #c0ccda;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: border-color 0.3s;
  background: #fafafa;
}
.camera-trigger:hover {
  border-color: #409eff;
}

/* 图片预览 */
.photo-preview {
  width: 148px;
  height: 148px;
  border-radius: 6px;
  overflow: hidden;
  position: relative;
  border: 1px solid #c0ccda;
}
.photo-preview img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.photo-preview-actions {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 28px;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  color: #fff;
  cursor: pointer;
}
.photo-preview-actions .el-icon:hover {
  color: #409eff;
}
</style>
