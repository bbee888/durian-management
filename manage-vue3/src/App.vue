<script setup lang="ts">
import { onMounted } from 'vue';
import MainLayout from './components/layout/MainLayout.vue';
import { useAppStore } from './stores/app';

const appStore = useAppStore();

onMounted(() => {
  //应用初始化
  appStore.addNotification('系统已启动', 'success');
});
</script>

<template>
  <MainLayout />
</template>

<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

body {
  font-family: 'Inter', sans-serif;
  margin: 0;
  padding: 0;
}

/*全局加载指示器 */
.loading-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(255, 255, 255, 0.8);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 9999;
}
</style>
