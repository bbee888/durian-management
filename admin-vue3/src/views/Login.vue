<template>
  <div class="min-h-screen flex items-center justify-center bg-gray-100">
    <div class="w-full max-w-md">
      <!-- Logo -->
      <div class="text-center mb-8">
        <h1 class="text-3xl font-bold text-gray-800">榴莲分拣系统</h1>
        <p class="text-gray-500 mt-2">管理后台</p>
      </div>

      <!-- 登录表单 -->
      <div class="bg-white rounded-xl shadow-lg p-8">
        <h2 class="text-xl font-semibold text-gray-800 mb-6">账号登录</h2>

        <el-form ref="formRef" :model="form" :rules="rules" @submit.prevent="handleLogin">
          <el-form-item prop="username">
            <el-input
              v-model="form.username"
              placeholder="请输入用户名"
              size="large"
              :prefix-icon="User"
            />
          </el-form-item>

          <el-form-item prop="password">
            <el-input
              v-model="form.password"
              type="password"
              placeholder="请输入密码"
              size="large"
              :prefix-icon="Lock"
              show-password
              @keyup.enter="handleLogin"
            />
          </el-form-item>

          <el-form-item>
            <el-button
              type="primary"
              size="large"
              class="w-full"
              :loading="loading"
              @click="handleLogin"
            >
              登 录
            </el-button>
          </el-form-item>
        </el-form>
      </div>

      <p class="text-center text-gray-400 text-sm mt-6">
        © 2026 榴莲分拣系统. All rights reserved.
      </p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, type FormInstance, type FormRules } from 'element-plus'
import { User, Lock } from '@element-plus/icons-vue'
import { adminApi } from '@/services'

const router = useRouter()
const formRef = ref<FormInstance>()
const loading = ref(false)

const form = reactive({
  username: '',
  password: ''
})

const rules: FormRules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }]
}

const handleLogin = async () => {
  if (!formRef.value) return

  await formRef.value.validate(async (valid) => {
    if (!valid) return

    loading.value = true
    try {
      const res: any = await adminApi.login(form.username, form.password)
      console.log('[LOGIN SUCCESS] Response:', res)
      console.log('[LOGIN SUCCESS] Token:', res.access_token ? res.access_token.substring(0, 50) + '...' : 'NO TOKEN')

      localStorage.setItem('admin_token', res.access_token)
      localStorage.setItem('admin_info', JSON.stringify(res.admin))

      ElMessage.success('登录成功')
      router.push('/dashboard')
    } catch (error: any) {
      console.log('[LOGIN ERROR]', error)
      ElMessage.error(error?.response?.data?.detail || '登录失败')
    } finally {
      loading.value = false
    }
  })
}
</script>
