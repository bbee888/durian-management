<template>
  <div class="p-8 space-y-8 mx-auto w-full">
    <!-- Excel Operations Card -->
    <section class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <div
        class="lg:col-span-2 bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl p-6 shadow-sm"
      >
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-6">
          <div class="space-y-1">
            <h3 class="text-lg font-bold flex items-center gap-2">
              <span class="material-symbols-outlined text-primary"
                ><el-icon><Document /></el-icon
              ></span>
              上传数据
            </h3>
            <p class="text-sm text-slate-500">请上传Excel数据，请按右侧模板填写数据。</p>
          </div>
          <div class="flex flex-col sm:flex-row gap-3">
            <a
              class="text-primary text-sm font-medium hover:underline flex items-center justify-center px-4 py-2"
              href="#"
            >
              <span class="material-symbols-outlined text-sm mr-1"
                ><el-icon><Download /></el-icon
              ></span>
              下载模板
            </a>
            <button
              class="bg-primary text-background-dark px-6 py-3 rounded-lg font-bold text-sm hover:opacity-90 transition-opacity flex items-center justify-center gap-2 shadow-lg shadow-primary/20"
            >
              <el-icon><Upload /></el-icon>
              上传Excel数据
            </button>
          </div>
        </div>
      </div>
      <!-- Status Indicator Card -->
      <div
        class="bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl p-6 shadow-sm flex items-center gap-4"
      >
        <div
          class="size-12 rounded-full bg-primary/20 flex items-center justify-center text-primary"
        >
          <span class="material-symbols-outlined text-3xl"
            ><el-icon><CircleCheck /></el-icon
          ></span>
        </div>
        <div>
          <p class="text-xs uppercase tracking-wider font-bold text-slate-400">上传状态</p>
          <p class="text-lg font-bold">开始装箱</p>
          <p class="text-[10px] text-slate-500">今日上传: 2 mins ago</p>
        </div>
      </div>
    </section>
    <!-- Inventory Table Section -->
    <section
      class="bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl shadow-sm overflow-hidden"
    >
      <div
        class="p-6 border-b border-primary/10 flex flex-col md:flex-row md:items-center justify-between gap-4"
      >
        <h3 class="text-lg font-bold">数据列表</h3>
        <div class="flex items-center gap-3">
          <div class="relative flex-1">
            <el-date-picker v-model="dataPicker" type="date" placeholder="选择日期" />
            <!-- <span
              class="material-symbols-outlined absolute left-3 top-1/2 -translate-y-1/2 text-slate-400 text-lg"
              ><el-icon><Search /></el-icon></span
            >
            <input
              class="w-full pl-10 pr-4 py-2 rounded-lg border-primary/10 bg-background-light dark:bg-background-dark/60 text-sm focus:ring-primary focus:border-primary"
              placeholder="搜索"
              type="text"
            /> -->
          </div>
          <!-- <button
            class="p-2 border border-primary/20 rounded-lg hover:bg-primary/10 text-slate-600 dark:text-slate-400 transition-colors"
          >
            <span class="material-symbols-outlined block"><el-icon><RefreshRight /></el-icon></span>
          </button> -->
        </div>
      </div>
      <div class="overflow-x-auto">
        <el-table :data="tableData" stripe height="500" style="width: 100%">
          <el-table-column type="selection" width="55" />
          <!-- <el-table-column prop="index" label="序号" width="80" /> -->
          <el-table-column prop="weight" label="重量" width="180" />
          <el-table-column prop="grade" label="等级" width="180" />
          <el-table-column prop="origin" label="产地" width="180" />
          <el-table-column prop="create_time" label="添加时间" width="180" />
          <el-table-column prop="packed_time" label="装箱时间" />
          <el-table-column fixed="right" label="操作" min-width="120">
      <template #default>
        <el-button link type="success" size="small">
          编辑
        </el-button>
        <el-button link type="success" size="small">删除</el-button>
      </template>
    </el-table-column>
        </el-table>
      </div>
      <div
        class="p-4 bg-background-light/50 dark:bg-background-dark/20 border-t border-primary/10 flex items-center justify-between text-xs text-slate-500"
      >
        <p>Showing 4 of 128 entries</p>
        <div class="flex gap-2">
          <el-pagination background layout="prev, pager, next" :total="total" size="small" />
        </div>
      </div>
    </section>
    <!-- Bottom Controls & Form -->
    <section class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <!-- Add Form -->
      <div
        class="bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl p-6 shadow-sm"
      >
        <h3 class="text-md font-bold mb-4 flex items-center gap-2">
          <span class="material-symbols-outlined text-primary"
            ><el-icon><CirclePlus /></el-icon
          ></span>
          快速添加
        </h3>
        <form class="flex flex-col sm:flex-row gap-4">
          <div class="flex-1">
            <label class="block text-[12px] font-bold uppercase text-slate-400 mb-1 ml-1"
              >编号</label
            >
            <input
              class="w-full px-4 py-2 rounded-lg border-primary/10 bg-background-light dark:bg-background-dark/60 text-sm focus:ring-primary focus:border-primary"
              placeholder="e.g. MSK-2023-009"
              type="text"
            />
          </div>
          <div class="sm:w-32">
            <label class="block text-[12px] font-bold uppercase text-slate-400 mb-1 ml-1"
              >重要 (g)</label
            >
            <input
              class="w-full px-4 py-2 rounded-lg border-primary/10 bg-background-light dark:bg-background-dark/60 text-sm focus:ring-primary focus:border-primary"
              placeholder="1500"
              type="number"
            />
          </div>
          <div class="flex items-end">
            <button
              class="bg-primary/20 text-primary border border-primary/30 px-6 py-2 rounded-lg font-bold text-sm hover:bg-primary hover:text-background-dark transition-all w-full sm:w-auto"
              type="submit"
            >
              添加
            </button>
          </div>
        </form>
      </div>
      <!-- Batch Operations -->
      <div
        class="bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl p-6 shadow-sm flex flex-col justify-between"
      >
        <div>
          <h3 class="text-md font-bold mb-2 flex items-center gap-2">
            <span class="material-symbols-outlined text-primary"
              ><el-icon><Delete /></el-icon
            ></span>
            数据清理
          </h3>
          <p class="text-sm text-slate-500 mb-4">
            Quickly organize your database by removing stale or unassigned records that haven't been
            sorted.
          </p>
        </div>
        <div class="flex justify-end">
          <button
            class="bg-red-500/10 text-red-500 border border-red-500/20 px-6 py-2 rounded-lg font-bold text-sm hover:bg-red-500 hover:text-white transition-all flex items-center gap-2"
          >
            <span class="material-symbols-outlined text-lg"
              ><el-icon><Delete /></el-icon
            ></span>
            Clear All Unassigned
          </button>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { durianApi } from '@/services';
import { onMounted, ref } from 'vue';
// Data Management页面逻辑
const dataPicker = ref('');
// 完成 tableData的获取逻辑 接口是getAllDurian
const tableData = ref([]);
const total = ref(0);
const params = ref({
  page: 1,
  limit: 10,
});
const getTableData = async () => {
  try {
    const res = await durianApi.getAllDurian(params.value); 
    if (res.code == 200) {
      tableData.value = res.data.data;
      total.value = res.data.total;
      console.log('获取到的数据:', tableData.value);
    }
  } catch (error) {
    console.error('获取数据失败:', error);
  }
};
onMounted(async () => {
    await getTableData();
});
</script>
