<template>
  <div class="p-8 max-w-4xl mx-auto space-y-6">
    <!-- 页面标题 -->
    <div class="flex items-center gap-3">
      <span class="material-symbols-outlined text-primary text-3xl">
        <el-icon><User /></el-icon>
      </span>
      <h1 class="text-2xl font-bold">{{ t('profile.title') }}</h1>
    </div>

    <!-- 用户信息卡片 -->
    <div class="bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl p-6 shadow-sm">
      <div class="flex flex-col md:flex-row items-start md:items-center gap-6">
        <!-- 头像 -->
        <div class="relative">
          <div class="w-24 h-24 rounded-full bg-primary/20 flex items-center justify-center text-primary text-3xl font-bold">
            {{ userInfo.username?.charAt(0)?.toUpperCase() || 'U' }}
          </div>
          <button
            class="absolute bottom-0 right-0 w-8 h-8 bg-primary text-background-dark rounded-full flex items-center justify-center shadow-lg hover:scale-110 transition-transform"
            @click="openAvatarDialog"
          >
            <span class="material-symbols-outlined text-sm"><el-icon><UserFilled /></el-icon></span>
          </button>
        </div>

        <!-- 用户基本信息 -->
        <div class="flex-1 space-y-2">
          <h2 class="text-xl font-bold">{{ userInfo.company_name || t('profile.notSetCompany') }}</h2>
          <div class="flex flex-wrap gap-4 text-sm text-slate-500">
            <span class="flex items-center gap-1">
              <span class="material-symbols-outlined text-base"><el-icon><User /></el-icon></span>
              {{ userInfo.contact_name || t('profile.notSet') }}
            </span>
            <span class="flex items-center gap-1">
              <span class="material-symbols-outlined text-base"><el-icon><Iphone /></el-icon></span>
              {{ userInfo.contact_phone || t('profile.notSet') }}
            </span>
          </div>
          <div class="flex items-center gap-2">
            <span
              :class="[
                'px-2 py-0.5 text-xs rounded-full',
                userInfo.account_status === 1 ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'
              ]"
            >
              {{ userInfo.account_status === 1 ? t('profile.normal') : t('profile.disabled') }}
            </span>
            <span class="text-xs text-slate-400">
              {{ t('profile.registerTime') }}：{{ userInfo.created_at || t('profile.unknown') }}
            </span>
          </div>
        </div>

        <!-- 编辑按钮 -->
        <button
          @click="openEditDialog"
          class="flex items-center gap-2 px-4 py-2 border border-primary/30 rounded-lg text-primary hover:bg-primary/10 transition-colors"
        >

            <el-icon><Edit /></el-icon>
            <div>{{ t('profile.editProfile') }}</div>
        
        
        </button>
      </div>
    </div>

    <!-- 功能卡片网格 -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <!-- 账户安全 -->
      <div class="bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl p-6 shadow-sm">
        <div class="flex items-center gap-3 mb-4">
          <div class="w-10 h-10 rounded-lg bg-blue-100 flex items-center justify-center text-blue-600">
            <span class="material-symbols-outlined"><el-icon><User /></el-icon></span>
          </div>
          <div class="text-lg font-semibold">{{ t('profile.accountSecurity') }}</div>
        </div>
        <div class="space-y-3">
          <button
            @click="openPasswordDialog"
            class="w-full flex items-center justify-between p-3 rounded-lg hover:bg-slate-50 dark:hover:bg-slate-800/50 transition-colors cursor-pointer"
          >
            <div class="flex items-center gap-3">
              <span class="material-symbols-outlined text-slate-400"><el-icon><Lock /></el-icon></span>
              <span class="text-sm">{{ t('profile.changePassword') }}</span>
            </div>
            <span class="material-symbols-outlined text-slate-300 text-sm">chevron_right</span>
          </button>
          <button
            class="w-full flex items-center justify-between p-3 rounded-lg hover:bg-slate-50 dark:hover:bg-slate-800/50 transition-colors cursor-pointer"
          >
            <div class="flex items-center gap-3">
              <el-icon><Email /></el-icon>
              <span class="text-sm">{{ t('profile.emailVerification') }}</span>
            </div>
            <span class="text-xs text-slate-400">{{ t('profile.notBound') }}</span>
          </button>
          <button
            class="w-full flex items-center justify-between p-3 rounded-lg hover:bg-slate-50 dark:hover:bg-slate-800/50 transition-colors cursor-pointer"
          >
            <div class="flex items-center gap-3">
              <span class="material-symbols-outlined text-slate-400"><el-icon><Iphone /></el-icon></span>
              <span class="text-sm">{{ t('profile.phoneVerification') }}</span>
            </div>
            <span class="text-xs text-green-500">{{ t('profile.bound') }}</span>
          </button>
        </div>
      </div>

      <!-- 系统设置 -->
      <div class="bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl p-6 shadow-sm">
        <div class="flex items-center gap-3 mb-4">
          <div class="w-10 h-10 rounded-lg bg-purple-100 flex items-center justify-center text-purple-600">
            <span class="material-symbols-outlined"><el-icon><Setting /></el-icon></span>
          </div>
          <h3 class="text-lg font-semibold">{{ t('profile.systemSettings') }}</h3>
        </div>
        <div class="space-y-3">
          <div class="flex items-center justify-between p-3 rounded-lg">
            <div class="flex items-center gap-3">
              <el-icon><Sunny /></el-icon>
              <span class="text-sm">{{ t('profile.darkMode') }}</span>
            </div>
            <el-switch v-model="settings.darkMode" @change="toggleDarkMode" />
          </div>
          <div class="flex items-center justify-between p-3 rounded-lg">
            <div class="flex items-center gap-3">
              <el-icon><Message /></el-icon>
              <span class="text-sm">{{ t('profile.notifications') }}</span>
            </div>
            <el-switch v-model="settings.notifications" />
          </div>
          <div class="flex items-center justify-between p-3 rounded-lg">
            <div class="flex items-center gap-3">
              <el-icon><Position /></el-icon>
              <span class="text-sm">{{ t('profile.language') }}</span>
            </div>
            <el-select v-model="settings.language" size="small" style="width: 100px">
              <el-option :label="t('profile.simplifiedChinese')" value="zh-CN" />
              <el-option label="English" value="en" />
            </el-select>
          </div>
        </div>
      </div>

      <!-- 订阅信息 -->
      <div class="bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl p-6 shadow-sm">
        <div class="flex items-center gap-3 mb-4">
          <div class="w-10 h-10 rounded-lg bg-green-100 flex items-center justify-center text-green-600">
            <el-icon><Memo /></el-icon>
          </div>
          <h3 class="text-lg font-semibold">{{ t('profile.subscriptionInfo') }}</h3>
        </div>
        <div class="space-y-3">
          <div class="p-3 bg-gradient-to-r from-primary/10 to-primary/5 rounded-lg">
            <div class="flex items-center justify-between">
              <span class="text-sm text-slate-500">{{ t('profile.currentPlan') }}</span>
              <span class="font-bold text-primary">{{ subscription.plan_name || t('profile.freeVersion') }}</span>
            </div>
          </div>
          <div class="grid grid-cols-2 gap-3">
            <div class="p-3 rounded-lg bg-slate-50 dark:bg-slate-800/50">
              <p class="text-xs text-slate-400">{{ t('profile.batchLimit') }}</p>
              <p class="font-semibold">{{ subscription.max_batches_per_month || 0 }}/月</p>
            </div>
            <div class="p-3 rounded-lg bg-slate-50 dark:bg-slate-800/50">
              <p class="text-xs text-slate-400">{{ t('profile.perBatchCount') }}</p>
              <p class="font-semibold">{{ subscription.max_durians_per_batch || 0 }}</p>
            </div>
          </div>
          <div class="flex items-center justify-between text-sm">
            <span class="text-slate-400">{{ t('profile.validUntil') }}</span>
            <span>{{ subscription.end_time || t('profile.permanent') }}</span>
          </div>
        </div>
      </div>

      <!-- 关于 -->
      <div class="bg-white dark:bg-background-dark/40 border border-primary/10 rounded-xl p-6 shadow-sm">
        <div class="flex items-center gap-3 mb-4">
          <div class="w-10 h-10 rounded-lg bg-orange-100 flex items-center justify-center text-orange-600">
            <el-icon><InfoFilled /></el-icon>
          </div>
          <h3 class="text-lg font-semibold">{{ t('profile.about') }}</h3>
        </div>
        <div class="space-y-3">
          <div class="flex items-center justify-between p-3 rounded-lg hover:bg-slate-50 dark:hover:bg-slate-800/50 transition-colors cursor-pointer">
            <div class="flex items-center gap-3">
              <el-icon><Help /></el-icon>
              <span class="text-sm">{{ t('profile.userGuide') }}</span>
            </div>
            <span class="material-symbols-outlined text-slate-300 text-sm">open_in_new</span>
          </div>
          <div class="flex items-center justify-between p-3 rounded-lg hover:bg-slate-50 dark:hover:bg-slate-800/50 transition-colors cursor-pointer">
            <div class="flex items-center gap-3">
              <el-icon><Help /></el-icon>
              <span class="text-sm">{{ t('profile.privacyPolicy') }}</span>
            </div>
            <span class="material-symbols-outlined text-slate-300 text-sm">open_in_new</span>
          </div>
          <div class="flex items-center justify-between p-3 rounded-lg">
            <div class="flex items-center gap-3">
              <el-icon><Help /></el-icon>
              <span class="text-sm">{{ t('profile.versionInfo') }}</span>
            </div>
            <span class="text-xs text-slate-400">v1.0.0</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 退出登录按钮 -->
    <div class="flex justify-center pt-4">
      <button
        @click="handleLogout"
        class="flex items-center gap-2 px-8 py-3 bg-red-500 text-white rounded-lg hover:bg-red-600 transition-colors shadow-lg shadow-red-500/20"
      >
        <span class="material-symbols-outlined">logout</span>
        {{ t('profile.logout') }}
      </button>
    </div>

    <!-- 编辑资料对话框 -->
    <el-dialog v-model="editDialogVisible" :title="t('profile.editProfile')" width="500px">
      <el-form :model="editForm" label-width="100px">
        <el-form-item :label="t('profile.username')">
          <el-input v-model="userInfo.username" disabled />
        </el-form-item>
        <el-form-item :label="t('profile.companyName')">
          <el-input v-model="editForm.company_name" :placeholder="t('profile.enterCompanyName')" />
        </el-form-item>
        <el-form-item :label="t('profile.contactPerson')">
          <el-input v-model="editForm.contact_name" :placeholder="t('profile.enterContactPerson')" />
        </el-form-item>
        <el-form-item :label="t('profile.contactPhone')">
          <el-input v-model="editForm.contact_phone" :placeholder="t('profile.enterContactPhone')" />
        </el-form-item>
        <el-form-item :label="t('profile.companyAddress')">
          <el-input v-model="editForm.company_address" type="textarea" :rows="2" :placeholder="t('profile.enterCompanyAddress')" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="editDialogVisible = false">{{ t('profile.cancel') }}</el-button>
        <el-button type="primary" @click="saveUserInfo" :loading="saving">{{ t('profile.save') }}</el-button>
      </template>
    </el-dialog>

    <!-- 修改密码对话框 -->
    <el-dialog v-model="passwordDialogVisible" :title="t('profile.changePassword')" width="450px">
      <el-form :model="passwordForm" :rules="passwordRules" ref="passwordFormRef" label-width="100px">
        <el-form-item :label="t('profile.currentPassword')" prop="oldPassword">
          <el-input v-model="passwordForm.oldPassword" type="password" show-password :placeholder="t('profile.enterCurrentPassword')" />
        </el-form-item>
        <el-form-item :label="t('profile.newPassword')" prop="newPassword">
          <el-input v-model="passwordForm.newPassword" type="password" show-password :placeholder="t('profile.enterNewPassword')" />
        </el-form-item>
        <el-form-item :label="t('profile.confirmPassword')" prop="confirmPassword">
          <el-input v-model="passwordForm.confirmPassword" type="password" show-password :placeholder="t('profile.enterConfirmPassword')" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="passwordDialogVisible = false">{{ t('profile.cancel') }}</el-button>
        <el-button type="primary" @click="changePassword" :loading="changingPassword">{{ t('profile.confirmChange') }}</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { ElMessage, ElMessageBox, type FormInstance } from 'element-plus'
import { User, Lock } from '@element-plus/icons-vue'
import { userApi } from '@/api'

const { t } = useI18n();

const router = useRouter()

// 用户信息
const userInfo = ref<any>({
  username: '',
  company_name: '',
  contact_name: '',
  contact_phone: '',
  company_address: '',
  account_status: 1,
  created_at: ''
})

// 订阅信息
const subscription = ref<any>({
  plan_name: '免费版',
  max_batches_per_month: 0,
  max_durians_per_batch: 0,
  end_time: ''
})

// 设置
const settings = reactive({
  darkMode: false,
  notifications: true,
  language: 'zh-CN'
})

// 编辑对话框
const editDialogVisible = ref(false)
const editForm = reactive({
  company_name: '',
  contact_name: '',
  contact_phone: '',
  company_address: ''
})
const saving = ref(false)

// 修改密码对话框
const passwordDialogVisible = ref(false)
const passwordFormRef = ref<FormInstance>()
const passwordForm = reactive({
  oldPassword: '',
  newPassword: '',
  confirmPassword: ''
})
const changingPassword = ref(false)

const passwordRules = {
  oldPassword: [{ required: true, message: t('profile.enterCurrentPassword'), trigger: 'blur' }],
  newPassword: [
    { required: true, message: t('profile.enterNewPassword'), trigger: 'blur' },
    { min: 6, message: t('profile.passwordMinLength'), trigger: 'blur' }
  ],
  confirmPassword: [
    { required: true, message: t('profile.enterConfirmPassword'), trigger: 'blur' },
    {
      validator: (rule: any, value: string, callback: any) => {
        if (value !== passwordForm.newPassword) {
          callback(new Error(t('profile.passwordsNotMatch')))
        } else {
          callback()
        }
      },
      trigger: 'blur'
    }
  ]
}

// 加载用户信息
const loadUserInfo = async () => {
  try {
    const res = await userApi.getProfile()
    if (res.code === 200) {
      const data = res.data
      userInfo.value = {
        username: data.username || '',
        company_name: data.company_name || '',
        contact_name: data.contact_name || '',
        contact_phone: data.contact_phone || '',
        company_address: data.company_address || '',
        account_status: data.status || 1,
        created_at: data.created_at || ''
      }

      // 更新localStorage中的用户信息
      localStorage.setItem('user-info', JSON.stringify({
        company_name: data.company_name,
        username: data.username,
        contact_phone: data.contact_phone,
      }))

      subscription.value = {
        plan_name: data.package_name || data.package_type || '免费版',
        max_batches_per_month: data.max_batches_per_month || 0,
        max_durians_per_batch: data.max_durians_per_batch || 0,
        end_time: data.package_end || ''
      }
    }
  } catch (error: any) {
    console.error('加载用户信息失败:', error)
    // 如果API调用失败，尝试使用localStorage中的数据
    const userStr = localStorage.getItem('user-info')
    if (userStr) {
      try {
        const userData = JSON.parse(userStr)
        userInfo.value = {
          username: userData.username || '',
          company_name: userData.company_name || '',
          contact_name: userData.contact_name || '',
          contact_phone: userData.contact_phone || '',
          company_address: userData.company_address || '',
          account_status: 1,
          created_at: userData.created_at || ''
        }
      } catch (e) {
        console.error('解析localStorage数据失败:', e)
      }
    }
  }
}

// 打开编辑对话框
const openEditDialog = () => {
  editForm.company_name = userInfo.value.company_name
  editForm.contact_name = userInfo.value.contact_name
  editForm.contact_phone = userInfo.value.contact_phone
  editForm.company_address = userInfo.value.company_address
  editDialogVisible.value = true
}

// 保存用户信息
const saveUserInfo = async () => {
  saving.value = true
  try {
    const res = await userApi.updateProfile(editForm)
    if (res.code === 200) {
      ElMessage.success('保存成功')
      await loadUserInfo()
      editDialogVisible.value = false
    } else {
      ElMessage.error(res.message || '保存失败')
    }
  } catch (error: any) {
    console.error('保存用户信息失败:', error)
    ElMessage.error(error?.response?.data?.detail || '保存失败')
  } finally {
    saving.value = false
  }
}

// 打开修改密码对话框
const openPasswordDialog = () => {
  passwordForm.oldPassword = ''
  passwordForm.newPassword = ''
  passwordForm.confirmPassword = ''
  passwordDialogVisible.value = true
}

// 修改密码
const changePassword = async () => {
  await passwordFormRef.value?.validate()
  changingPassword.value = true
  try {
    const res = await userApi.changePassword({
      old_pwd: passwordForm.oldPassword,
      new_pwd: passwordForm.newPassword
    })
    if (res.code === 200) {
      ElMessage.success('密码修改成功')
      passwordDialogVisible.value = false
    } else {
      ElMessage.error(res.message || '修改失败')
    }
  } catch (error: any) {
    console.error('修改密码失败:', error)
    ElMessage.error(error?.response?.data?.detail || '修改失败')
  } finally {
    changingPassword.value = false
  }
}

// 打开头像对话框
const openAvatarDialog = () => {
  ElMessage.info('头像上传功能开发中')
}

// 切换深色模式
const toggleDarkMode = (value: boolean) => {
  // TODO: 实现深色模式切换
  console.log('深色模式:', value)
}

// 退出登录
const handleLogout = async () => {
  try {
    await ElMessageBox.confirm('确定要退出登录吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    localStorage.removeItem('auth-token')
    localStorage.removeItem('user-info')
    ElMessage.success('已退出登录')
    router.push('/login')
  } catch {
    // 取消退出
  }
}

onMounted(() => {
  loadUserInfo()
  // 初始化深色模式
  settings.darkMode = document.documentElement.classList.contains('dark')
})
</script>
