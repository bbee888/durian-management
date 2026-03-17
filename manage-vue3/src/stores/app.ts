import { defineStore } from 'pinia';
import { ref, computed } from 'vue';

export const useAppStore = defineStore('app', () => {
  //状态
  const isLoading = ref(false);
  const sidebarCollapsed = ref(false);
  const notifications = ref<
    Array<{
      id: string;
      message: string;
      type: 'success' | 'error' | 'warning' | 'info';
      timestamp: Date;
    }>
  >([]);

  //计属性
  const unreadNotifications = computed(() => notifications.value.filter(n => n.type !== 'info'));

  const hasUnreadNotifications = computed(() => unreadNotifications.value.length > 0);

  //动作
  const setLoading = (loading: boolean) => {
    isLoading.value = loading;
  };

  const toggleSidebar = () => {
    sidebarCollapsed.value = !sidebarCollapsed.value;
  };

  const addNotification = (
    message: string,
    type: 'success' | 'error' | 'warning' | 'info' = 'info'
  ) => {
    const notification = {
      id: Date.now().toString(),
      message,
      type,
      timestamp: new Date(),
    };
    notifications.value.push(notification);

    // 3秒后自动移除通知
    setTimeout(() => {
      removeNotification(notification.id);
    }, 3000);
  };

  const removeNotification = (id: string) => {
    const index = notifications.value.findIndex(n => n.id === id);
    if (index > -1) {
      notifications.value.splice(index, 1);
    }
  };

  const clearAllNotifications = () => {
    notifications.value = [];
  };

  return {
    //状态
    isLoading,
    sidebarCollapsed,
    notifications,

    // 计算属性
    unreadNotifications,
    hasUnreadNotifications,

    //动作
    setLoading,
    toggleSidebar,
    addNotification,
    removeNotification,
    clearAllNotifications,
  };
});
