<template>
  <div class="p-8 space-y-8 mx-auto w-full">
    <!-- Excel Operations Card -->
    <section class="bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl p-6 shadow-sm">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-6">
        <div class="space-y-1">
          <h3 class="text-lg font-bold flex items-center gap-2">
            <span class="material-symbols-outlined text-primary"><el-icon><Document /></el-icon></span>
            {{ t('dataManagement.uploadData') }}
          </h3>
          <p class="text-sm text-slate-500">{{ t('dataManagement.uploadDataHint') }}</p>
        </div>
        <div class="flex flex-col sm:flex-row gap-3">
          <a
            class="text-primary text-sm font-medium hover:underline flex items-center justify-center px-4 py-2"
            href="#"
            @click.prevent="downloadTemplate"
          >
            <span class="material-symbols-outlined text-sm mr-1"
              ><el-icon><Download /></el-icon
            ></span>
            {{ t('dataManagement.downloadTemplate') }}
          </a>
          <button
            @click="openUploadDialog"
            class="bg-primary text-background-dark px-6 py-3 rounded-lg font-bold text-sm hover:opacity-90 transition-opacity flex items-center justify-center gap-2 shadow-lg shadow-primary/20 cursor-pointer"
          >
            <el-icon><Upload /></el-icon>
            {{ t('dataManagement.uploadExcel') }}
          </button>

          <button
            @click="openUploadDialog"
            class="bg-primary text-background-dark px-6 py-3 rounded-lg font-bold text-sm hover:opacity-90 transition-opacity flex items-center justify-center gap-2 shadow-lg shadow-primary/20 cursor-pointer"
          >
            <el-icon><Plus /></el-icon>
            {{ t('dataManagement.manualAdd') }}
          </button>
        </div>
      </div>
    </section>
    <!-- 筛选条件：批次 果型 产地 状态 添加时间-->
    <section class="bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl shadow-sm p-6">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4">
        <!-- 批次选择 -->
        <div class="flex flex-col gap-2">
          <label class="text-sm font-medium text-slate-600">{{ t('dataManagement.batch') }}</label>
          <el-select
            v-model="filterForm.batch_no"
            :placeholder="t('dataManagement.selectBatch')"
            clearable
            @change="handleFilterChange"
          >
            <el-option
              v-for="item in batchList"
              :key="item.id"
              :label="item.batch_no"
              :value="item.batch_no"
            />
          </el-select>
        </div>

        <!-- 果型选择 -->
        <div class="flex flex-col gap-2">
          <label class="text-sm font-medium text-slate-600">{{ t('dataManagement.fruitType') }}</label>
          <el-select
            v-model="filterForm.fruit_type"
            :placeholder="t('dataManagement.selectFruitType')"
            clearable
            @change="handleFilterChange"
          >
            <el-option
              v-for="item in fruitTypes"
              :key="item.code"
              :label="item.name"
              :value="item.code"
            />
          </el-select>
        </div>

        <!-- 产地选择 -->
        <div class="flex flex-col gap-2">
          <label class="text-sm font-medium text-slate-600">{{ t('dataManagement.origin') }}</label>
          <el-select
            v-model="filterForm.origin"
            :placeholder="t('dataManagement.selectOrigin')"
            clearable
            @change="handleFilterChange"
          >
            <el-option
              v-for="item in origins"
              :key="item.code"
              :label="item.name"
              :value="item.code"
            />
          </el-select>
        </div>

        <!-- 状态选择 -->
        <div class="flex flex-col gap-2">
          <label class="text-sm font-medium text-slate-600">{{ t('dataManagement.status') }}</label>
          <el-select
            v-model="filterForm.status"
            :placeholder="t('dataManagement.selectStatus')"
            clearable
            @change="handleFilterChange"
          >
            <el-option :label="t('dataManagement.statusPending')" :value="1" />
            <el-option :label="t('dataManagement.statusGrouped')" :value="2" />
            <el-option :label="t('dataManagement.statusPacked')" :value="3" />
            <el-option :label="t('dataManagement.statusException')" :value="4" />
          </el-select>
        </div>

        <!-- 添加时间 -->
        <div class="flex flex-col gap-2">
          <label class="text-sm font-medium text-slate-600">{{ t('dataManagement.addTime') }}</label>
          <el-date-picker
            v-model="dataPicker"
            type="date"
            :placeholder="t('dataManagement.selectDate')"
            value-format="YYYY-MM-DD"
            @change="handleDateChange"
          />
        </div>
      </div>
    </section>
    <!-- Inventory Table Section -->
    <section
      class="bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl shadow-sm overflow-hidden"
    >
      <div
        class="p-6 border-b border-primary/10"
      >
        <h3 class="text-lg font-bold">{{ t('dataManagement.title') }}</h3>
      </div>
      <template v-if="total > 0">
      <div class="overflow-x-auto">
        <el-table :data="tableData" stripe style="width: 100%">
          <el-table-column prop="batch_no" :label="t('dataManagement.batchNo')" width="200" />
          <el-table-column prop="serial_no" :label="t('dataManagement.serialNo')" />
          <el-table-column prop="weight" :label="t('dataManagement.weight')" />
          <el-table-column prop="fruit_type" :label="t('dataManagement.fruitType')" />
          <el-table-column prop="origin" :label="t('dataManagement.origin')" />
          <el-table-column prop="status" :label="t('dataManagement.status')" />
          <el-table-column prop="group_id" :label="t('dataManagement.groupId')" />
          <el-table-column prop="is_locked" :label="t('dataManagement.isLocked')" />
          <el-table-column prop="created_at" :label="t('dataManagement.addTime')" width="200" />
          <el-table-column fixed="right" :label="t('common.operation')" width="160">
            <template #default>
              <el-button link type="success" size="small">{{ t('common.edit') }}</el-button>
              <el-button link type="warning" size="small">{{ t('common.delete') }}</el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
      <div
        class="p-4 bg-background-light/50 dark:bg-background-dark/20 border-t border-primary/10 flex items-center justify-between text-xs text-slate-500"
      >
        <p>{{ t('dataManagement.totalData', { total }) }}</p>
        <div class="flex gap-2">
          <el-pagination
            background
            layout="total, sizes, prev, pager, next, jumper"
            :total="total"
            v-model:current-page="params.page"
            v-model:page-size="params.size"
            :page-sizes="[10, 20, 30, 50]"
            @current-change="handlePageChange"
            @size-change="handleSizeChange"
            size="small"
          />
        </div>
      </div>
      </template>
      <template v-else>
        <el-empty description="暂无数据"></el-empty>
      </template>
    </section>

    <!-- 上传Excel弹窗 - 使用组件 -->
    <BatchAdd
      v-model="uploadDialogVisible"
      @success="handleUploadSuccess"
    />
  </div>
</template>

<script setup lang="ts">
import { durianApi, batchApi, userApi } from '@/api';
import { onMounted, ref } from 'vue';
import { useI18n } from 'vue-i18n';
import { ElMessage } from 'element-plus';
import { Upload, Download, Document, Plus } from '@element-plus/icons-vue';
import BatchAdd from '../components/batchAdd.vue';

const { t } = useI18n();

// Data Management页面逻辑
const dataPicker = ref('');
const tableData = ref([]);
const total = ref(0);

// 筛选表单
const filterForm = ref({
  batch_no: '',
  fruit_type: '',
  origin: '',
  status: undefined as number | undefined
});

// 批次列表
const batchList = ref<any[]>([]);

// 数据字典
const fruitTypes = ref<any[]>([]);
const origins = ref<any[]>([]);

const params = ref({
  page: 1,
  size: 20,
  start_time: '',
  end_time: ''
});

// 上传弹窗
const uploadDialogVisible = ref(false);

// 获取表格数据
const getTableData = async () => {
  try {
    // 合并筛选条件到请求参数
    const requestParams = {
      ...params.value,
      batch_no: filterForm.value.batch_no || undefined,
      grade: filterForm.value.fruit_type || undefined,
      origin: filterForm.value.origin || undefined,
      status: filterForm.value.status || undefined
    };

    const res = await durianApi.getAllDurian(requestParams);
    console.log('榴莲数据:', res);
    if (res.code == 200) {
      tableData.value = res.data.list || [];
      total.value = res.data.total || 0;
    }
  } catch (error) {
    console.error('获取数据失败:', error);
  }
};

// 分页变化
const handlePageChange = (page: number) => {
  params.value.page = page;
  getTableData();
};

// 每页条数变化
const handleSizeChange = (size: number) => {
  params.value.size = size;
  params.value.page = 1; // 重置到第一页
  getTableData();
};

// 日期变化
const handleDateChange = (date: string) => {
  if (date) {
    params.value.start_time = date;
    params.value.end_time = date;
  } else {
    params.value.start_time = '';
    params.value.end_time = '';
  }
  params.value.page = 1;
  getTableData();
};

// 打开上传弹窗
const openUploadDialog = () => {
  uploadDialogVisible.value = true;
};

// 上传成功回调
const handleUploadSuccess = async () => {
  // 刷新数据
  await getTableData();
};

// 下载模板
const downloadTemplate = async () => {
  try {
    const res = await durianApi.downloadTemplate();
    const blob = new Blob([res as any], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' });
    const url = window.URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = '榴莲数据模板.xlsx';
    link.click();
    window.URL.revokeObjectURL(url);
  } catch (error) {
    console.error('下载模板失败:', error);
  }
};

// 加载批次列表
const loadBatchList = async () => {
  try {
    const res = await batchApi.getBatchList({ page: 1, size: 100 });
    if (res.code === 200) {
      batchList.value = res.data.list || [];
    }
  } catch (error) {
    console.error('加载批次列表失败:', error);
  }
};

// 加载数据字典
const loadDicts = async () => {
  try {
    // 获取果型字典
    const fruitTypeRes = await userApi.getDicts('fruit_type');
    if (fruitTypeRes.code === 200) {
      fruitTypes.value = fruitTypeRes.data || [];
    }

    // 获取产地质典
    const originRes = await userApi.getDicts('origin');
    if (originRes.code === 200) {
      origins.value = originRes.data || [];
    }
  } catch (error) {
    console.error('加载字典数据失败:', error);
  }
};

// 筛选条件变化
const handleFilterChange = () => {
  params.value.page = 1;
  getTableData();
};

onMounted(async () => {
  // 加载批次列表
  await loadBatchList();
  // 加载字典数据
  await loadDicts();
  // 加载表格数据
  await getTableData();
});
</script>
