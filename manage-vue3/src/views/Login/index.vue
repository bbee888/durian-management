<template>
  <div class="font-display bg-background-light dark:bg-background-dark text-slate-900 dark:text-slate-100 min-h-screen">
    <div class="flex min-h-screen">
        <!-- Image Section -->
        <div class="hidden lg:flex lg:w-1/2 relative overflow-hidden">
            <div class="absolute inset-0 bg-primary/20 mix-blend-multiply z-10"></div>
            <div class="absolute inset-0 bg-gradient-to-t from-background-dark/80 to-transparent z-20"></div>
            <div 
              class="h-full w-full bg-cover bg-center"
              data-alt="High quality close up of premium Musang King durian fruit"
              :style="{ backgroundImage: `url(${backgroundImage})` }">
            </div>
            <div class="absolute bottom-12 left-12 z-30 max-w-md">
                <div class="flex items-center gap-3 mb-6">
                    <div class="bg-primary p-2 rounded-lg">
                        <el-icon class="text-white text-3xl"><Pear /></el-icon>
                    </div>
                    <h1 class="text-white text-3xl font-black tracking-tight">Durian System</h1>
                </div>
                <p class="text-white/90 text-xl font-medium leading-relaxed">
                    The world's most advanced platform for premium durian orchard management and distribution.
                </p>
            </div>
        </div>
        <!-- Login Form Section -->
        <div
            class="w-full lg:w-1/2 flex flex-col justify-center px-6 py-12 sm:px-12 lg:px-20 xl:px-32 bg-background-light dark:bg-background-dark">
            <div class="mx-auto w-full max-w-md">
                <div class="lg:hidden flex items-center justify-between gap-2 mb-8">
                    <div class="flex items-center gap-2">
                        <el-icon class="text-primary text-4xl"><Pear /></el-icon>
                        <span class="text-2xl font-black tracking-tight">{{ t('login.durianSystem') }}</span>
                    </div>
                    <LanguageSelector />
                </div>
                <div class="hidden lg:flex justify-end mb-4">
                  <LanguageSelector />
                </div>
                <div class="mb-10">
                    <div class="text-3xl font-extrabold tracking-tight">{{ t('login.welcomeBack') }}</div>
                    <p class="mt-2 text-slate-600 dark:text-slate-400">{{ t('login.enterDetails') }}</p>
                </div>
                <form @submit.prevent="handleLogin" class="space-y-6">
                    <div>
                        <label class="block text-sm font-semibold leading-6 text-slate-900 dark:text-slate-100"
                            for="account">{{ t('login.phoneOrUsername') }}</label>
                        <div class="mt-2">
                            <input v-model="loginForm.account" autocomplete="username"
                                class="block w-full rounded-lg border-0 py-3.5 px-4 text-slate-900 dark:text-slate-100 shadow-sm ring-1 ring-inset ring-slate-300 dark:ring-slate-700 placeholder:text-slate-400 focus:ring-2 focus:ring-inset focus:ring-primary dark:bg-slate-900 sm:text-sm sm:leading-6"
                                id="account" name="account" :placeholder="t('login.enterPhoneOrUsername')" required=""
                                type="text" />
                        </div>
                    </div>
                    <div>
                        <div class="flex items-center justify-between">
                            <label class="block text-sm font-semibold leading-6 text-slate-900 dark:text-slate-100"
                                for="password">{{ t('login.password') }}</label>
                        </div>
                        <div class="mt-2 relative">
                            <input v-model="loginForm.password" autocomplete="current-password"
                                class="block w-full rounded-lg border-0 py-3.5 px-4 text-slate-900 dark:text-slate-100 shadow-sm ring-1 ring-inset ring-slate-300 dark:ring-slate-700 placeholder:text-slate-400 focus:ring-2 focus:ring-inset focus:ring-primary dark:bg-slate-900 sm:text-sm sm:leading-6"
                                id="password" name="password" :placeholder="t('login.enterPassword')" required="" :type="showPassword ? 'text' : 'password'" />
                            <button
                                class="absolute inset-y-0 right-0 flex items-center pr-3 text-slate-400 hover:text-primary"
                                type="button" @click="togglePassword">
                                <el-icon><View v-if="!showPassword" /><Hide v-else /></el-icon>
                            </button>
                        </div>
                    </div>
                    <div class="flex items-center justify-between">
                        <div class="flex items-center">
                            <input
                                class="h-4 w-4 rounded border-slate-300 dark:border-slate-700 text-primary focus:ring-primary"
                                id="remember-me" name="remember-me" type="checkbox" v-model="loginForm.remember" />
                            <label class="ml-2 block text-sm text-slate-600 dark:text-slate-400"
                                for="remember-me">{{ t('login.rememberMe') }}</label>
                        </div>
                        <div class="text-sm">
                            <a class="font-semibold text-primary hover:text-primary/80" href="#">{{ t('login.forgotPassword') }}</a>
                        </div>
                    </div>
                    <div>
                        <button
                            class="flex w-full justify-center rounded-lg bg-primary px-4 py-3.5 text-sm font-bold leading-6 text-slate-900 shadow-sm hover:bg-primary/90 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-primary transition-colors"
                            type="submit" :disabled="loading">
                            {{ loading ? t('login.loggingIn') : t('login.login') }}
                        </button>
                    </div>
                </form>
                <div class="mt-10">
                    <div class="relative">
                        <div aria-hidden="true" class="absolute inset-0 flex items-center">
                            <div class="w-full border-t border-slate-200 dark:border-slate-800"></div>
                        </div>
                        <div class="relative flex justify-center text-sm font-medium leading-6">
                            <span class="bg-background-light dark:bg-background-dark px-4 text-slate-500">{{ t('login.needHelp') }}</span>
                        </div>
                    </div>
                    <div class="mt-6 flex justify-center text-sm">
                        <span class="text-slate-600 dark:text-slate-400">{{ t('login.noAccount') }}</span>
                        <router-link class="ml-1 font-semibold text-primary hover:text-primary/80" to="/register">{{ t('login.register') }}</router-link>
                    </div>
                </div>
            </div>
            <footer class="mt-auto pt-10 text-center text-xs text-slate-500">
                <p>© 2026 Durian System. All rights reserved.</p>
                <div class="mt-2 space-x-4">
                    <a class="hover:underline" href="#">{{ t('profile.privacyPolicy') }}</a>
                    <a class="hover:underline" href="#">{{ t('profile.userGuide') }}</a>
                </div>
            </footer>
        </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { userApi } from '@/api'
import { Pear, View, Hide } from '@element-plus/icons-vue'
import backgroundImage from '@/assets/images/loginBg.png'
import LanguageSelector from '@/components/LanguageSelector.vue'

const { t } = useI18n();

const router = useRouter()
const loading = ref(false)
const showPassword = ref(false)

const loginForm = reactive({
  account: '',
  password: '',
  remember: false
})

const togglePassword = () => {
  showPassword.value = !showPassword.value
}

const handleLogin = async () => {
  if (!loginForm.account || !loginForm.password) {
    alert(t('login.pleaseEnterAccountAndPassword'))
    return
  }

  loading.value = true
  try {
    const credentials: { phone?: string; username?: string; password: string } = {
      password: loginForm.password
    }
    
    const isPhone = /^1[3-9]\d{9}$/.test(loginForm.account)
    if (isPhone) {
      credentials.phone = loginForm.account
    } else {
      credentials.username = loginForm.account
    }

    const res = await userApi.login(credentials)

    if (res.code === 200) {
      localStorage.setItem('auth-token', res.data.token)
      localStorage.setItem('user-info', JSON.stringify(res.data))
      router.push('/')
    } else {
      alert(res.message || t('login.loginFailed'))
    }
  } catch (error: any) {
    console.error('登录错误:', error)
    alert(error?.response?.data?.detail || t('login.loginFailed'))
  } finally {
    loading.value = false
  }
}
</script>
