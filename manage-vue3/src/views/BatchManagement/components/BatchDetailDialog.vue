<template>
  <el-dialog v-model="dialogVisible" :title="t('batchManagement.viewDetail')" width="600px">
    <div v-if="currentBatch" class="space-y-6">
      <div class="grid grid-cols-2 gap-4">
        <div class="bg-slate-50 dark:bg-slate-800/50 p-4 rounded-lg">
          <p class="text-xs text-slate-500 uppercase tracking-wider mb-1">批次编号</p>
          <p class="text-lg font-bold text-primary">{{ currentBatch.batch_no }}</p>
        </div>
        <div class="bg-slate-50 dark:bg-slate-800/50 p-4 rounded-lg">
          <p class="text-xs text-slate-500 uppercase tracking-wider mb-1">状态</p>
          <span
            :class="{
              'bg-blue-100 text-blue-700': currentBatch.status === 1,
              'bg-green-100 text-green-700': currentBatch.status === 2,
              'bg-slate-100 text-slate-700': currentBatch.status === 3,
            }"
            class="text-xs font-bold px-2 py-1 rounded-full"
          >
            {{ getStatusText(currentBatch.status) }}
          </span>
        </div>
      </div>
      <div class="grid grid-cols-4 gap-4">
        <div class="bg-slate-50 dark:bg-slate-800/50 p-4 rounded-lg text-center">
          <p class="text-2xl font-black">{{ currentBatch.total_count }}</p>
          <p class="text-xs text-slate-500">总数量</p>
        </div>
        <div class="bg-slate-50 dark:bg-slate-800/50 p-4 rounded-lg text-center">
          <p class="text-2xl font-black text-green-500">{{ currentBatch.packed_count }}</p>
          <p class="text-xs text-slate-500">已装箱</p>
        </div>
        <div class="bg-slate-50 dark:bg-slate-800/50 p-4 rounded-lg text-center">
          <p class="text-2xl font-black text-amber-500">{{ currentBatch.unassigned_count }}</p>
          <p class="text-xs text-slate-500">未装箱</p>
        </div>
        <div class="bg-slate-50 dark:bg-slate-800/50 p-4 rounded-lg text-center">
          <p class="text-2xl font-black text-blue-500">{{ currentBatch.group_count }}</p>
          <p class="text-xs text-slate-500">箱数</p>
        </div>
      </div>
      <div class="grid grid-cols-2 gap-4">
        <div class="bg-slate-50 dark:bg-slate-800/50 p-4 rounded-lg">
          <p class="text-xs text-slate-500 uppercase tracking-wider mb-1">果型</p>
          <p class="font-bold">{{ currentBatch.fruit_type || '-' }}</p>
        </div>
        <div class="bg-slate-50 dark:bg-slate-800/50 p-4 rounded-lg">
          <p class="text-xs text-slate-500 uppercase tracking-wider mb-1">产地</p>
          <p class="font-bold">{{ currentBatch.origin || '-' }}</p>
        </div>
      </div>
      <div class="grid grid-cols-2 gap-4">
        <div class="bg-slate-50 dark:bg-slate-800/50 p-4 rounded-lg">
          <p class="text-xs text-slate-500 uppercase tracking-wider mb-1">平均重量</p>
          <p class="font-bold">{{ currentBatch.avg_weight }} kg</p>
        </div>
        <div class="bg-slate-50 dark:bg-slate-800/50 p-4 rounded-lg">
          <p class="text-xs text-slate-500 uppercase tracking-wider mb-1">总重量</p>
          <p class="font-bold">{{ currentBatch.total_weight }} kg</p>
        </div>
      </div>
      <div class="text-sm text-slate-500">
        创建时间: {{ currentBatch.created_at }}
      </div>
    </div>
  </el-dialog>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'
import { useI18n } from 'vue-i18n'

const { t } = useI18n();

const props = defineProps({
  visible: {
    type: Boolean,
    default: false
  },
  currentBatch: {
    type: Object,
    default: null
  }
})

const emit = defineEmits(['update:visible'])

const dialogVisible = ref(props.visible)

watch(() => props.visible, (newVal) => {
  dialogVisible.value = newVal
})

watch(dialogVisible, (newVal) => {
  emit('update:visible', newVal)
})

const getStatusText = (status: number) => {
  const map: Record<number, string> = {
    1: '进行中',
    2: '已完成',
    3: '已归档'
  }
  return map[status] || '未知'
}
</script>
