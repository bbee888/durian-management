import { defineStore } from 'pinia';
import { ref } from 'vue';

export interface User {
  id: string;
  name: string;
  email: string;
  role: 'admin' | 'operator' | 'viewer';
  avatar: string;
  lastLogin: Date;
}

export const useUserStore = defineStore('user', () => {
  //状态
  const currentUser = ref<User | null>(null);
  const isAuthenticated = ref(false);
  const loginAttempts = ref(0);

  //动作
  const login = (email: string, password: string) => {
    //模拟登录逻辑
    if (email === 'admin@example.com' && password === 'password') {
      currentUser.value = {
        id: '1',
        name: 'Admin User',
        email: 'admin@example.com',
        role: 'admin',
        avatar: 'https://picsum.photos/seed/admin/100/100',
        lastLogin: new Date(),
      };
      isAuthenticated.value = true;
      loginAttempts.value = 0;
      return true;
    } else {
      loginAttempts.value++;
      return false;
    }
  };

  const logout = () => {
    currentUser.value = null;
    isAuthenticated.value = false;
  };

  const updateProfile = (data: Partial<User>) => {
    if (currentUser.value) {
      Object.assign(currentUser.value, data);
    }
  };

  return {
    //状态
    currentUser,
    isAuthenticated,
    loginAttempts,

    // 动作
    login,
    logout,
    updateProfile,
  };
});
