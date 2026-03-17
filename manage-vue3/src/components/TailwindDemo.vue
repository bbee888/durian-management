<template>
  <div class="p-8 space-y-8">
    <h1 class="text-3xl font-bold mb-6">Tailwind CSS 自定义配置演示</h1>

    <!-- 颜色演示 -->
    <section class="bg-background-light dark:bg-background-dark p-6 rounded-lg">
      <h2 class="text-xl font-semibold mb-4">自定义颜色</h2>
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div class="bg-primary text-background-dark p-4 rounded-lg">
          <p class="font-medium">Primary Color</p>
          <p class="text-sm">#49ec13</p>
        </div>
        <div
          class="bg-background-light dark:bg-background-dark border-2 border-primary p-4 rounded-lg"
        >
          <p class="font-medium">Background Light</p>
          <p class="text-sm">#f6f8f6</p>
        </div>
        <div class="bg-background-dark text-background-light p-4 rounded-lg">
          <p class="font-medium">Background Dark</p>
          <p class="text-sm">#152210</p>
        </div>
      </div>
    </section>

    <!-- 圆角演示 -->
    <section class="bg-background-light dark:bg-background-dark p-6 rounded-lg">
      <h2 class="text-xl font-semibold mb-4">自定义圆角</h2>
      <div class="flex flex-wrap gap-4">
        <div
          class="bg-primary text-background-dark p-4 rounded-sm w-24 h-24 flex items-center justify-center"
        >
          <span class="text-sm">sm</span>
        </div>
        <div
          class="bg-primary text-background-dark p-4 rounded-lg w-24 h-24 flex items-center justify-center"
        >
          <span class="text-sm">lg</span>
        </div>
        <div
          class="bg-primary text-background-dark p-4 rounded-xl w-24 h-24 flex items-center justify-center"
        >
          <span class="text-sm">xl</span>
        </div>
        <div
          class="bg-primary text-background-dark p-4 rounded-full w-24 h-24 flex items-center justify-center"
        >
          <span class="text-sm">full</span>
        </div>
      </div>
    </section>

    <!-- 字体演示 -->
    <section class="bg-background-light dark:bg-background-dark p-6 rounded-lg">
      <h2 class="text-xl font-semibold mb-4">自定义字体</h2>
      <div class="space-y-2">
        <p class="font-display text-lg">这是使用 Inter 字体的显示文本</p>
        <p class="text-sm text-gray-600 dark:text-gray-300">
          Font family: Inter, ui-sans-serif, system-ui, sans-serif
        </p>
      </div>
    </section>

    <!-- 暗色模式切换 -->
    <section class="bg-background-light dark:bg-background-dark p-6 rounded-lg">
      <h2 class="text-xl font-semibold mb-4">暗色模式支持</h2>
      <button
        @click="toggleDarkMode"
        class="bg-primary hover:opacity-90 text-background-dark font-medium py-2 px-4 rounded-lg transition-all"
      >
        {{ isDarkMode ? '切换到浅色模式' : '切换到暗色模式' }}
      </button>
      <p class="mt-2 text-sm text-gray-600 dark:text-gray-300">
        当前模式: {{ isDarkMode ? '暗色模式' : '浅色模式' }}
      </p>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';

const isDarkMode = ref(false);

const toggleDarkMode = () => {
  isDarkMode.value = !isDarkMode.value;
  if (isDarkMode.value) {
    document.documentElement.classList.add('dark');
  } else {
    document.documentElement.classList.remove('dark');
  }
};

onMounted(() => {
  // 检查系统偏好设置
  if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
    isDarkMode.value = true;
    document.documentElement.classList.add('dark');
  }
});
</script>

<style scoped>
/* 可以在这里添加额外的自定义样式 */
</style>
