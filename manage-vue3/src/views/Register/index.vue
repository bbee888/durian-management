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
                    Join the world's most advanced platform for premium durian orchard management and distribution.
                </p>
            </div>
        </div>
        <!-- Register Form Section -->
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
                    <div class="text-3xl font-extrabold tracking-tight">{{ t('register.title') }}</div>
                    <p class="mt-2 text-slate-600 dark:text-slate-400">{{ t('register.description') }}</p>
                </div>
                <form @submit.prevent="handleRegister" class="space-y-6">
                    <div>
                        <label class="block text-sm font-semibold leading-6 text-slate-900 dark:text-slate-100"
                            for="username">{{ t('register.username') }}</label>
                        <div class="mt-2">
                            <input v-model="registerForm.username" autocomplete="username"
                                class="block w-full rounded-lg border-0 py-3.5 px-4 text-slate-900 dark:text-slate-100 shadow-sm ring-1 ring-inset ring-slate-300 dark:ring-slate-700 placeholder:text-slate-400 focus:ring-2 focus:ring-inset focus:ring-primary dark:bg-slate-900 sm:text-sm sm:leading-6"
                                id="username" name="username" :placeholder="t('register.enterUsername')" required
                                type="text" />
                        </div>
                    </div>
                    <div>
                        <label class="block text-sm font-semibold leading-6 text-slate-900 dark:text-slate-100"
                            for="phone">{{ t('register.phone') }}</label>
                        <div class="mt-2">
                            <input v-model="registerForm.phone" autocomplete="tel"
                                class="block w-full rounded-lg border-0 py-3.5 px-4 text-slate-900 dark:text-slate-100 shadow-sm ring-1 ring-inset ring-slate-300 dark:ring-slate-700 placeholder:text-slate-400 focus:ring-2 focus:ring-inset focus:ring-primary dark:bg-slate-900 sm:text-sm sm:leading-6"
                                id="phone" name="phone" :placeholder="t('register.enterPhone')" required
                                type="tel" />
                        </div>
                    </div>
                    <div>
                        <div class="flex items-center justify-between">
                            <label class="block text-sm font-semibold leading-6 text-slate-900 dark:text-slate-100"
                                for="password">{{ t('register.password') }}</label>
                        </div>
                        <div class="mt-2 relative">
                            <input v-model="registerForm.password" autocomplete="new-password"
                                class="block w-full rounded-lg border-0 py-3.5 px-4 text-slate-900 dark:text-slate-100 shadow-sm ring-1 ring-inset ring-slate-300 dark:ring-slate-700 placeholder:text-slate-400 focus:ring-2 focus:ring-inset focus:ring-primary dark:bg-slate-900 sm:text-sm sm:leading-6"
                                id="password" name="password" :placeholder="t('register.enterPassword')" required :type="showPassword ? 'text' : 'password'" />
                            <button
                                class="absolute inset-y-0 right-0 flex items-center pr-3 text-slate-400 hover:text-primary"
                                type="button" @click="togglePassword">
                                <el-icon><View v-if="!showPassword" /><Hide v-else /></el-icon>
                            </button>
                        </div>
                    </div>
                    <div>
                        <label class="block text-sm font-semibold leading-6 text-slate-900 dark:text-slate-100"
                            for="confirmPassword">{{ t('register.confirmPassword') }}</label>
                        <div class="mt-2 relative">
                            <input v-model="registerForm.confirmPassword" autocomplete="new-password"
                                class="block w-full rounded-lg border-0 py-3.5 px-4 text-slate-900 dark:text-slate-100 shadow-sm ring-1 ring-inset ring-slate-300 dark:ring-slate-700 placeholder:text-slate-400 focus:ring-2 focus:ring-inset focus:ring-primary dark:bg-slate-900 sm:text-sm sm:leading-6"
                                id="confirmPassword" name="confirmPassword" :placeholder="t('register.enterConfirmPassword')" required :type="showConfirmPassword ? 'text' : 'password'" />
                            <button
                                class="absolute inset-y-0 right-0 flex items-center pr-3 text-slate-400 hover:text-primary"
                                type="button" @click="toggleConfirmPassword">
                                <el-icon><View v-if="!showConfirmPassword" /><Hide v-else /></el-icon>
                            </button>
                        </div>
                    </div>
                    <div>
                        <label class="block text-sm font-semibold leading-6 text-slate-900 dark:text-slate-100"
                            for="companyName">{{ t('register.companyName') }}</label>
                        <div class="mt-2">
                            <input v-model="registerForm.companyName" autocomplete="organization"
                                class="block w-full rounded-lg border-0 py-3.5 px-4 text-slate-900 dark:text-slate-100 shadow-sm ring-1 ring-inset ring-slate-300 dark:ring-slate-700 placeholder:text-slate-400 focus:ring-2 focus:ring-inset focus:ring-primary dark:bg-slate-900 sm:text-sm sm:leading-6"
                                id="companyName" name="companyName" :placeholder="t('register.enterCompanyName')"
                                type="text" required />
                        </div>
                    </div>
                    <!-- 验证码部分暂时隐藏 -->
                    <!-- <div>
                        <label class="block text-sm font-semibold leading-6 text-slate-900 dark:text-slate-100"
                            for="verificationCode">验证码</label>
                        <div class="mt-2 flex gap-3">
                            <input v-model="registerForm.verificationCode"
                                class="flex-1 rounded-lg border-0 py-3.5 px-4 text-slate-900 dark:text-slate-100 shadow-sm ring-1 ring-inset ring-slate-300 dark:ring-slate-700 placeholder:text-slate-400 focus:ring-2 focus:ring-inset focus:ring-primary dark:bg-slate-900 sm:text-sm sm:leading-6"
                                id="verificationCode" name="verificationCode" placeholder="请输入验证码"
                                type="text" />
                            <button
                                type="button"
                                @click="sendVerificationCode"
                                :disabled="!canSendCode || countdown > 0"
                                class="px-6 py-3.5 rounded-lg font-bold text-sm whitespace-nowrap transition-colors cursor-pointer"
                                :class="canSendCode && countdown === 0
                                    ? 'bg-primary text-slate-900 hover:bg-primary/90'
                                    : 'bg-slate-200 dark:bg-slate-700 text-slate-500 dark:text-slate-400 cursor-not-allowed'"
                            >
                                {{ countdown > 0 ? `${countdown}秒后重试` : '获取验证码' }}
                            </button>
                        </div>
                    </div> -->
                    <div class="flex items-center">
                        <input
                            class="h-4 w-4 rounded border-slate-300 dark:border-slate-700 text-primary focus:ring-primary"
                            id="agree-terms" name="agree-terms" type="checkbox" v-model="registerForm.agreeTerms" />
                        <label class="ml-2 block text-sm text-slate-600 dark:text-slate-400"
                            for="agree-terms">{{ t('register.agreeTerms', { terms: t('register.termsOfService'), privacy: t('register.privacyPolicy') }) }}</label>
                    </div>
                    <div>
                        <button
                            class="flex w-full justify-center rounded-lg bg-primary px-4 py-3.5 text-sm font-bold leading-6 text-slate-900 shadow-sm hover:bg-primary/90 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-primary transition-colors"
                            type="submit" :disabled="loading || !registerForm.agreeTerms">
                            {{ loading ? t('register.registering') : t('register.register') }}
                        </button>
                    </div>
                </form>
                <div class="mt-10">
                    <div class="relative">
                        <div aria-hidden="true" class="absolute inset-0 flex items-center">
                            <div class="w-full border-t border-slate-200 dark:border-slate-800"></div>
                        </div>
                        <div class="relative flex justify-center text-sm font-medium leading-6">
                            <span class="bg-background-light dark:bg-background-dark px-4 text-slate-500">{{ t('register.alreadyHaveAccount') }}</span>
                        </div>
                    </div>
                    <div class="mt-6 flex justify-center text-sm">
                        <a class="font-semibold text-primary hover:text-primary/80" href="/login">{{ t('register.loginNow') }}</a>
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
import { ref, reactive, computed, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { ElMessage } from 'element-plus'
import { Pear, View, Hide } from '@element-plus/icons-vue'
import { userApi } from '@/api'
import backgroundImage from '@/assets/images/loginBg.png'
import LanguageSelector from '@/components/LanguageSelector.vue'

const { t } = useI18n();

const router = useRouter()
const loading = ref(false)
const showPassword = ref(false)
const showConfirmPassword = ref(false)
const countdown = ref(0)
let countdownTimer: number | null = null

const registerForm = reactive({
  username: '',
  phone: '',
  password: '',
  confirmPassword: '',
  companyName: '',
  verificationCode: '',
  agreeTerms: false
})

// 检查是否可以发送验证码
const canSendCode = computed(() => {
  const phoneRegex = /^1[3-9]\d{9}$/
  return phoneRegex.test(registerForm.phone)
})

const togglePassword = () => {
  showPassword.value = !showPassword.value
}

const toggleConfirmPassword = () => {
  showConfirmPassword.value = !showConfirmPassword.value
}

// 发送验证码
const sendVerificationCode = async () => {
  if (!canSendCode.value) {
    ElMessage.warning('请输入有效的手机号')
    return
  }

  try {
    const res = await userApi.getVerificationCode(registerForm.phone)
    if (res.code === 200) {
      ElMessage.success(res.message || '验证码已发送至您的手机')

      // 开始倒计时
      countdown.value = 60
      countdownTimer = window.setInterval(() => {
        countdown.value--
        if (countdown.value <= 0) {
          clearInterval(countdownTimer!)
          countdownTimer = null
        }
      }, 1000)
    } else {
      ElMessage.error(res.message || '发送验证码失败')
    }
  } catch (error: any) {
    console.error('发送验证码错误:', error)
    ElMessage.error(error?.response?.data?.detail || '发送验证码失败,请稍后重试')
  }
}

const validateForm = () => {
  if (!registerForm.username) {
    alert(t('register.usernameRequired'))
    return false
  }
  if (!registerForm.phone) {
    alert(t('register.phoneRequired'))
    return false
  }
  const phoneRegex = /^1[3-9]\d{9}$/
  if (!phoneRegex.test(registerForm.phone)) {
    alert(t('register.phoneInvalid'))
    return false
  }
  if (!registerForm.password) {
    alert(t('register.passwordRequired'))
    return false
  }
  if (registerForm.password.length < 6) {
    alert(t('register.passwordTooShort'))
    return false
  }
  if (registerForm.password !== registerForm.confirmPassword) {
    alert(t('register.passwordMismatch'))
    return false
  }
  if (!registerForm.companyName) {
    alert(t('register.companyNameRequired'))
    return false
  }
  return true
}

const handleRegister = async () => {
  if (!registerForm.agreeTerms) {
    ElMessage.warning(t('register.agreeTermsRequired'))
    return
  }

  if (!validateForm()) {
    return
  }

  loading.value = true
  try {
    const res = await userApi.register({
      username: registerForm.username,
      phone: registerForm.phone,
      password: registerForm.password,
      company_name: registerForm.companyName
    })

    if (res.code === 200) {
      ElMessage.success(res.message || t('register.registerSuccess'))
      router.push('/login')
    } else {
      ElMessage.error(res.message || t('register.registerFailed'))
    }
  } catch (error: any) {
    console.error('注册错误:', error)
    ElMessage.error(error?.response?.data?.detail || t('register.registerFailed'))
  } finally {
    loading.value = false
  }
}

// 组件卸载时清除倒计时定时器
onUnmounted(() => {
  if (countdownTimer) {
    clearInterval(countdownTimer)
  }
})
</script>
