<template>
  <div class="p-8">
    <div class="layout-content-container flex flex-col w-full flex-1 px-4 md:px-10">
      <!-- Title and Status Area -->
      <div class="flex flex-wrap justify-between items-end gap-4 mb-8">
        <div class="flex flex-col gap-2">
          <div class="flex items-center gap-3">
            <button
              class="flex items-center justify-center rounded-lg h-8 w-8 bg-slate-200 dark:bg-slate-800 text-slate-600 dark:text-slate-400 hover:bg-primary/20 hover:text-primary transition-all"
            >
              <span class="material-symbols-outlined text-sm"
                ><el-icon><Back /></el-icon
              ></span>
            </button>
            <h1 class="text-3xl font-black leading-tight tracking-tight">装箱结果</h1>
          </div>
          <div class="flex items-center gap-3 px-11">
            <span
              class="bg-primary/20 text-primary text-[10px] font-bold px-2 py-0.5 rounded-full uppercase tracking-wider"
              >Completed</span
            >
            <span class="text-slate-500 dark:text-slate-400 text-sm font-medium"
              >Oct 24, 2023 • 14:20</span
            >
          </div>
        </div>
        <div class="flex gap-3">
          <button
            class="flex items-center justify-center gap-2 rounded-lg h-11 px-4 bg-slate-200 dark:bg-slate-800 text-slate-900 dark:text-slate-100 font-bold text-sm transition-all hover:ring-2 hover:ring-primary/50"
          >
            <span class="material-symbols-outlined text-[18px]"
              ><el-icon><Printer /></el-icon
            ></span>
            <span>打印数据</span>
          </button>
          <button
            class="flex items-center justify-center gap-2 rounded-lg h-11 px-4 bg-primary text-background-dark font-bold text-sm transition-all hover:scale-[1.02] active:scale-95"
          >
            <span class="material-symbols-outlined text-[18px]"
              ><el-icon><Download /></el-icon
            ></span>
            <span>下载数据</span>
          </button>
        </div>
      </div>
      <!-- Metrics Dashboard -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-10">
        <div
          class="flex flex-col gap-1 rounded-xl p-5 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-sm"
        >
          <p
            class="text-slate-500 dark:text-slate-400 text-xs font-semibold uppercase tracking-wider"
          >
            总装箱数
          </p>
          <div class="flex items-baseline gap-2">
            <p class="text-3xl font-black">45</p>
            <span class="text-primary text-xs font-bold">箱</span>
          </div>
        </div>
        <div
          class="flex flex-col gap-1 rounded-xl p-5 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-sm"
        >
          <p
            class="text-slate-500 dark:text-slate-400 text-xs font-semibold uppercase tracking-wider"
          >
            Total Weight
          </p>
          <div class="flex items-baseline gap-2">
            <p class="text-3xl font-black">812.5</p>
            <span class="text-primary text-xs font-bold">kg</span>
          </div>
        </div>
        <div
          class="flex flex-col gap-1 rounded-xl p-5 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-sm"
        >
          <p
            class="text-slate-500 dark:text-slate-400 text-xs font-semibold uppercase tracking-wider"
          >
            匹配成功率
          </p>
          <div class="flex items-baseline gap-2">
            <p class="text-3xl font-black text-primary">98.5%</p>
          </div>
        </div>
        <div
          class="flex flex-col gap-1 rounded-xl p-5 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-sm"
        >
          <p
            class="text-slate-500 dark:text-slate-400 text-xs font-semibold uppercase tracking-wider"
          >
            未匹配数量
          </p>
          <div class="flex items-baseline gap-2">
            <p class="text-3xl font-black text-amber-500">12</p>
            <span class="text-amber-500 text-xs font-bold">个</span>
          </div>
        </div>
      </div>
      <!-- Box Assignments Grid -->
      <div class="mb-12">
        <div class="flex items-center justify-between mb-6">
          <!-- <h2 class="text-2xl font-bold leading-tight tracking-tight">装箱分配</h2> -->
          <div class="flex gap-3">
            <div
              class="flex bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg p-1"
            >
              <button
                @click="switchViewMode('grid')"
                :class="{
                  'bg-primary text-slate-900': viewMode === 'grid',
                  'text-slate-500 dark:text-slate-400 hover:text-slate-900': viewMode !== 'grid'
                }"
                class="px-4 py-1.5 rounded-md font-bold text-sm transition-colors"
              >
                Grid
              </button>
              <button
                @click="switchViewMode('list')"
                :class="{
                  'bg-primary text-slate-900': viewMode === 'list',
                  'text-slate-500 dark:text-slate-400 hover:text-slate-900': viewMode !== 'list'
                }"
                class="px-4 py-1.5 rounded-md font-bold text-sm transition-colors"
              >
                List
              </button>
            </div>
            <button
              class="flex items-center gap-2 px-4 py-2 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg font-bold text-sm hover:bg-slate-50 dark:hover:bg-slate-800 transition-colors"
            >
              <span class="material-symbols-outlined text-lg"
                ><el-icon><Filter /></el-icon
              ></span>
              过滤
            </button>
            <button
              class="flex items-center gap-2 px-6 py-2 bg-primary text-slate-900 rounded-lg font-bold text-sm shadow-lg shadow-primary/20 hover:opacity-90"
            >
              <span class="material-symbols-outlined text-lg"
                ><el-icon><Refresh /></el-icon
              ></span>
              重新生成
            </button>
          </div>
          <span class="text-sm font-medium text-slate-500">6头，显示45箱</span>
        </div>
        <!-- Grid View -->
        <div v-if="viewMode === 'grid'" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4">
          <!-- Box Card 1 -->
          <div
            class="bg-white dark:bg-slate-900 rounded-xl border border-slate-200 dark:border-slate-800 overflow-hidden shadow-sm hover:border-primary/50 transition-colors"
          >
            <div
              class="p-4 border-b border-slate-100 dark:border-slate-800 flex justify-between items-center bg-slate-50/50 dark:bg-slate-800/30"
            >
              <div>
                <p class="text-lg font-bold">Box #1</p>
                <p class="text-xs text-slate-500 dark:text-slate-400 font-medium">
                  A果，6头
                </p>
                <p class="text-xs text-slate-500 dark:text-slate-400 font-medium">
                  总重18,050克，误差：-50克
                </p>
              </div>
            </div>
            <div class="p-4">
              <div class="grid grid-cols-3 gap-3">
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
              </div>
            </div>
          </div>
          <div
            class="bg-white dark:bg-slate-900 rounded-xl border border-slate-200 dark:border-slate-800 overflow-hidden shadow-sm hover:border-primary/50 transition-colors"
          >
            <div
              class="p-4 border-b border-slate-100 dark:border-slate-800 flex justify-between items-center bg-slate-50/50 dark:bg-slate-800/30"
            >
              <div>
                <p class="text-lg font-bold">Box #1</p>
                <p class="text-xs text-slate-500 dark:text-slate-400 font-medium">
                  A果，6头
                </p>
                <p class="text-xs text-slate-500 dark:text-slate-400 font-medium">
                  总重18,050克，误差：-50克
                </p>
              </div>
            </div>
            <div class="p-4">
              <div class="grid grid-cols-3 gap-3">
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
              </div>
            </div>
          </div>
          <div
            class="bg-white dark:bg-slate-900 rounded-xl border border-slate-200 dark:border-slate-800 overflow-hidden shadow-sm hover:border-primary/50 transition-colors"
          >
            <div
              class="p-4 border-b border-slate-100 dark:border-slate-800 flex justify-between items-center bg-slate-50/50 dark:bg-slate-800/30"
            >
              <div>
                <p class="text-lg font-bold">Box #1</p>
                <p class="text-xs text-slate-500 dark:text-slate-400 font-medium">
                  A果，6头
                </p>
                <p class="text-xs text-slate-500 dark:text-slate-400 font-medium">
                  总重18,050克，误差：-50克
                </p>
              </div>
            </div>
            <div class="p-4">
              <div class="grid grid-cols-3 gap-3">
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div
                  class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 p-2 rounded"
                >
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <!-- List View -->
        <div v-else class="grid grid-cols-2 gap-4 my-5">
          <div
            class="bg-white p-3 dark:bg-slate-900 rounded border border-slate-200 dark:border-slate-800 overflow-hidden shadow-sm hover:border-primary/50 transition-colors"
          >
            <div class="flex justify-between items-center">
              <div class="flex flex-col gap-1">
                <div>编号</div>
                <div class="text-xs text-slate-500 dark:text-slate-400">A果 6头</div>
                <div class="text-xs text-slate-500 dark:text-slate-400">总重17800克，误差-200克</div>
              </div>
              <el-divider direction="vertical" />
              <div class="flex items-center gap-3">
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
              </div>
            </div>
          </div>
          <div
            class="bg-white p-3 dark:bg-slate-900 rounded border border-slate-200 dark:border-slate-800 overflow-hidden shadow-sm hover:border-primary/50 transition-colors"
          >
            <div class="flex justify-between items-center">
              <div class="flex flex-col gap-1">
                <div>编号</div>
                <div class="text-xs text-slate-500 dark:text-slate-400">A果 6头</div>
                <div class="text-xs text-slate-500 dark:text-slate-400">总重17800克，误差-200克</div>
              </div>
              <el-divider direction="vertical" />
              <div class="flex items-center gap-3">
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
              </div>
            </div>
          </div>
          <div
            class="bg-white p-3 dark:bg-slate-900 rounded border border-slate-200 dark:border-slate-800 overflow-hidden shadow-sm hover:border-primary/50 transition-colors"
          >
            <div class="flex justify-between items-center">
              <div class="flex flex-col gap-1">
                <div>编号</div>
                <div class="text-xs text-slate-500 dark:text-slate-400">A果 6头</div>
                <div class="text-xs text-slate-500 dark:text-slate-400">总重17800克，误差-200克</div>
              </div>
              <el-divider direction="vertical" />
              <div class="flex items-center gap-3">
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
              </div>
            </div>
          </div>
          <div
            class="bg-white p-3 dark:bg-slate-900 rounded border border-slate-200 dark:border-slate-800 overflow-hidden shadow-sm hover:border-primary/50 transition-colors"
          >
            <div class="flex justify-between items-center">
              <div class="flex flex-col gap-1">
                <div>编号</div>
                <div class="text-xs text-slate-500 dark:text-slate-400">A果 6头</div>
                <div class="text-xs text-slate-500 dark:text-slate-400">总重17800克，误差-200克</div>
              </div>
              <el-divider direction="vertical" />
              <div class="flex items-center gap-3">
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
                <div class="flex flex-col items-center font-mono bg-slate-50 dark:bg-slate-800/50 px-3 py-2 rounded">
                  <div class="text-lg font-bold text-primary">#0001</div>
                  <div class="text-xs text-slate-500 dark:text-slate-400">2000克</div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="mt-8 flex justify-center">
          <button class="text-primary text-sm font-bold flex items-center gap-2 hover:underline">
            加载更多
            <span class="material-symbols-outlined text-sm"
              ><el-icon><ArrowDown /></el-icon
            ></span>
          </button>
        </div>
      </div>
      <!-- Unassigned Items Section -->
      <div
        class="bg-white dark:bg-slate-900 rounded-xl border border-amber-200 dark:border-amber-900/30 overflow-hidden shadow-sm mb-12"
      >
        <div
          class="p-6 border-b border-amber-100 dark:border-amber-900/20 bg-amber-50/50 dark:bg-amber-900/10 flex items-center justify-between"
        >
          <div class="flex items-center gap-3">
            <span class="material-symbols-outlined text-amber-500"
              ><el-icon><WarnTriangleFilled /></el-icon
            ></span>
            <div>
              <h2 class="text-xl font-bold leading-tight tracking-tight">未分配榴莲</h2>
              <p class="text-sm text-slate-500 dark:text-slate-400">
                未分配个数10个，总重17800克
              </p>
            </div>
          </div>
          <span
            class="bg-amber-100 dark:bg-amber-900/40 text-amber-700 dark:text-amber-400 text-xs font-bold px-3 py-1 rounded-full uppercase"
            >12 Items Left</span
          >
        </div>
        <div class="p-6">
          <div class="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-6 gap-4">
            <div
              class="bg-slate-50 dark:bg-slate-800 p-3 rounded-lg border border-slate-100 dark:border-slate-700 text-center"
            >
              <p class="text-xs text-slate-400 font-bold mb-1">ID: X092</p>
              <p class="text-lg font-black text-slate-700 dark:text-slate-200">2,450g</p>
            </div>
            <div
              class="bg-slate-50 dark:bg-slate-800 p-3 rounded-lg border border-slate-100 dark:border-slate-700 text-center"
            >
              <p class="text-xs text-slate-400 font-bold mb-1">ID: X113</p>
              <p class="text-lg font-black text-slate-700 dark:text-slate-200">2,510g</p>
            </div>
            <div
              class="bg-slate-50 dark:bg-slate-800 p-3 rounded-lg border border-slate-100 dark:border-slate-700 text-center"
            >
              <p class="text-xs text-slate-400 font-bold mb-1">ID: X005</p>
              <p class="text-lg font-black text-slate-700 dark:text-slate-200">3,400g</p>
            </div>
            <div
              class="bg-slate-50 dark:bg-slate-800 p-3 rounded-lg border border-slate-100 dark:border-slate-700 text-center"
            >
              <p class="text-xs text-slate-400 font-bold mb-1">ID: X084</p>
              <p class="text-lg font-black text-slate-700 dark:text-slate-200">2,200g</p>
            </div>
            <div
              class="bg-slate-50 dark:bg-slate-800 p-3 rounded-lg border border-slate-100 dark:border-slate-700 text-center"
            >
              <p class="text-xs text-slate-400 font-bold mb-1">ID: X221</p>
              <p class="text-lg font-black text-slate-700 dark:text-slate-200">2,880g</p>
            </div>
            <div
              class="bg-slate-50 dark:bg-slate-800 p-3 rounded-lg border border-slate-100 dark:border-slate-700 text-center"
            >
              <p class="text-xs text-slate-400 font-bold mb-1">ID: X119</p>
              <p class="text-lg font-black text-slate-700 dark:text-slate-200">3,050g</p>
            </div>
            <div
              class="bg-slate-50 dark:bg-slate-800 p-3 rounded-lg border border-slate-100 dark:border-slate-700 text-center"
            >
              <p class="text-xs text-slate-400 font-bold mb-1">ID: X301</p>
              <p class="text-lg font-black text-slate-700 dark:text-slate-200">2,990g</p>
            </div>
            <div
              class="bg-slate-50 dark:bg-slate-800 p-3 rounded-lg border border-slate-100 dark:border-slate-700 text-center"
            >
              <p class="text-xs text-slate-400 font-bold mb-1">ID: X044</p>
              <p class="text-lg font-black text-slate-700 dark:text-slate-200">2,100g</p>
            </div>
            <div
              class="bg-slate-50 dark:bg-slate-800 p-3 rounded-lg border border-slate-100 dark:border-slate-700 text-center"
            >
              <p class="text-xs text-slate-400 font-bold mb-1">ID: X212</p>
              <p class="text-lg font-black text-slate-700 dark:text-slate-200">3,120g</p>
            </div>
            <div
              class="bg-slate-50 dark:bg-slate-800 p-3 rounded-lg border border-slate-100 dark:border-slate-700 text-center"
            >
              <p class="text-xs text-slate-400 font-bold mb-1">ID: X156</p>
              <p class="text-lg font-black text-slate-700 dark:text-slate-200">2,600g</p>
            </div>
            <div
              class="bg-slate-50 dark:bg-slate-800 p-3 rounded-lg border border-slate-100 dark:border-slate-700 text-center"
            >
              <p class="text-xs text-slate-400 font-bold mb-1">ID: X099</p>
              <p class="text-lg font-black text-slate-700 dark:text-slate-200">3,100g</p>
            </div>
            <div
              class="bg-slate-50 dark:bg-slate-800 p-3 rounded-lg border border-slate-100 dark:border-slate-700 text-center"
            >
              <p class="text-xs text-slate-400 font-bold mb-1">ID: X332</p>
              <p class="text-lg font-black text-slate-700 dark:text-slate-200">2,750g</p>
            </div>
          </div>
        </div>
        <div
          class="px-6 py-4 bg-slate-50 dark:bg-slate-800/50 border-t border-slate-100 dark:border-slate-800 text-center"
        >
          <button
            class="text-sm font-bold text-amber-600 dark:text-amber-400 hover:text-amber-500 transition-colors"
          >
            Assign to Secondary Market
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

// Start Sorting页面逻辑
const viewMode = ref<'grid' | 'list'>('grid')

const switchViewMode = (mode: 'grid' | 'list') => {
  viewMode.value = mode
}
</script>
