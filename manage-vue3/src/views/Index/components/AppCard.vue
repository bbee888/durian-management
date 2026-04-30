<template>
  <div 
    class="bg-white dark:bg-slate-800 rounded-xl p-6 border border-slate-200 dark:border-slate-700 shadow-sm hover:shadow-md transition-all cursor-pointer hover:border-primary group"
    @click="$emit('click')"
  >
    <!-- 图标区域 -->
    <div class="w-16 h-16 bg-gradient-to-br from-primary/10 to-primary/5 rounded-2xl flex items-center justify-center mb-4 group-hover:from-primary/20 group-hover:to-primary/10 transition-colors">
      <i :class="['text-3xl text-primary', icon]"></i>
    </div>

    <!-- 标题 -->
    <h3 class="text-sm md:text-lg font-bold text-slate-900 dark:text-white">{{ title }}</h3>
  </div>
</template>

<script setup lang="ts">
defineProps({
  icon: {
    type: String,
    required: true
  },
  title: {
    type: String,
    required: true
  }
})

defineEmits(['click'])
</script>

<style scoped>
/* 自定义样式 */
</style>