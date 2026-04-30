<script setup lang="ts">
import { onMounted, computed, ref } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import MainLayout from './components/layout/MainLayout.vue';
import { useAppStore } from './stores/app';

const appStore = useAppStore();
const route = useRoute();
const router = useRouter();

// 标记路由守卫是否已就绪
const isGuardReady = ref(false);

// 监听路由守卫完成
router.isReady().then(() => {
  isGuardReady.value = true;
});

// 计算属性：判断是否使用主布局
const useLayout = computed(() => {
  // 确保路由守卫已就绪后再判断
  if (!isGuardReady.value) {
    return false; // 未就绪时不显示任何布局
  }
  // 使用路由的 meta 信息判断是否为公共页面
  return !route.meta?.public;
});

onMounted(() => {
  // 应用初始化
  appStore.addNotification('系统已启动', 'success');
});
</script>

<template>
  <!-- 公共页面（登录、注册）不使用主布局，直接显示 -->
  <router-view v-if="!useLayout" />
  <!-- 其他页面使用主布局 -->
  <MainLayout v-else />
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
