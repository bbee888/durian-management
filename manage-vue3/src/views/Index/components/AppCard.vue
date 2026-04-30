<template>
  <div 
    class="group relative bg-white dark:bg-slate-800 rounded-2xl p-5 sm:p-6 border border-slate-200/60 dark:border-slate-700/60 shadow-sm hover:shadow-xl hover:shadow-primary/10 transition-all duration-300 cursor-pointer hover:border-primary/50 hover:-translate-y-1 overflow-hidden"
    @click="$emit('click')"
  >
    <!-- 背景光效 -->
    <div class="absolute inset-0 bg-gradient-to-br from-primary/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300"></div>
    
    <!-- 图标区域 -->
    <div class="relative w-14 h-14 sm:w-16 sm:h-16 bg-gradient-to-br from-primary/10 to-orange-500/10 rounded-2xl flex items-center justify-center mb-4 sm:mb-5 group-hover:from-primary/20 group-hover:to-orange-500/20 transition-all duration-300">
      <i :class="['text-2xl sm:text-3xl text-primary', icon]"></i>
      <div class="absolute inset-0 rounded-2xl border border-primary/0 group-hover:border-primary/30 transition-colors"></div>
    </div>

    <!-- 内容区域 -->
    <div class="relative">
      <h3 class="text-base sm:text-lg font-bold text-slate-900 dark:text-white mb-2">
        {{ title }}
      </h3>
      <p v-if="description" class="text-sm text-slate-500 dark:text-slate-400 line-clamp-2">
        {{ description }}
      </p>
    </div>

    <!-- 箭头指示 -->
    <div class="relative mt-4 flex justify-end opacity-0 group-hover:opacity-100 transition-opacity duration-300">
      <i class="ri-arrow-right-line text-primary text-base group-hover:translate-x-1 transition-transform"></i>
    </div>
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
  },
  description: {
    type: String,
    default: ''
  }
})

defineEmits(['click'])
</script>

<style scoped>
/* 自定义样式 */
</style>