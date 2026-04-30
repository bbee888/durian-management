<template>
  <el-dialog v-model="dialogVisible" :title="dialogTitle" width="500px">
    <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
      <el-form-item label="用户名" prop="username">
        <el-input v-model="form.username" :disabled="!!form.id" />
      </el-form-item>
      <el-form-item label="密码" prop="password" v-if="!form.id">
        <el-input v-model="form.password" type="password" show-password />
      </el-form-item>
      <el-form-item label="姓名" prop="real_name">
        <el-input v-model="form.real_name" />
      </el-form-item>
      <el-form-item label="邮箱" prop="email">
        <el-input v-model="form.email" />
      </el-form-item>
      <el-form-item label="手机号" prop="phone">
        <el-input v-model="form.phone" />
      </el-form-item>
      <el-form-item label="角色" prop="role_id">
        <el-select v-model="form.role_id">
          <el-option label="超级管理员" :value="1" />
          <el-option label="运营人员" :value="2" />
        </el-select>
      </el-form-item>
      <el-form-item label="状态" v-if="form.id">
        <el-switch v-model="form.is_active" />
      </el-form-item>
    </el-form>
    <template #footer>
      <el-button @click="handleCancel">取消</el-button>
      <el-button type="primary" @click="handleSubmit" :loading="submitLoading">确定</el-button>
    </template>
  </el-dialog>
</template>

<script setup lang="ts">
import { ref, reactive, defineProps, defineEmits, watch, computed } from 'vue'
import { ElMessage } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'
import { adminApi } from '@/services'

const props = defineProps({
  visible: {
    type: Boolean,
    default: false
  },
  admin: {
    type: Object,
    default: null
  }
})

const emit = defineEmits(['update:visible', 'success'])

const formRef = ref<FormInstance>()
const submitLoading = ref(false)
const dialogTitle = ref('新增管理员')

const dialogVisible = computed({
  get: () => props.visible,
  set: (value) => emit('update:visible', value)
})

const form = reactive({
  id: null as number | null,
  username: '',
  password: '',
  real_name: '',
  email: '',
  phone: '',
  role_id: 1,
  is_active: true
})

const rules: FormRules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }],
  real_name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
  role_id: [{ required: true, message: '请选择角色', trigger: 'change' }]
}

const resetForm = () => {
  Object.assign(form, {
    id: null,
    username: '',
    password: '',
    real_name: '',
    email: '',
    phone: '',
    role_id: 1,
    is_active: true
  })
  formRef.value?.resetFields()
}

// 监听admin变化，更新表单数据
watch(() => props.admin, (newAdmin) => {
  if (newAdmin) {
    dialogTitle.value = '编辑管理员'
    Object.assign(form, {
      id: newAdmin.id,
      username: newAdmin.username,
      password: '',
      real_name: newAdmin.real_name,
      email: newAdmin.email,
      phone: newAdmin.phone,
      role_id: newAdmin.role_id,
      is_active: newAdmin.is_active
    })
  } else {
    dialogTitle.value = '新增管理员'
    resetForm()
  }
}, { immediate: true })



const handleCancel = () => {
  emit('update:visible', false)
  resetForm()
}

const handleSubmit = async () => {
  if (!formRef.value) return
  await formRef.value.validate()

  submitLoading.value = true
  try {
    if (form.id) {
      const updateData: any = { ...form }
      delete updateData.username
      delete updateData.password
      await adminApi.updateAdmin(form.id, updateData)
      ElMessage.success('更新成功')
    } else {
      await adminApi.createAdmin(form)
      ElMessage.success('创建成功')
    }
    emit('update:visible', false)
    emit('success')
    resetForm()
  } catch (error: any) {
    ElMessage.error(error?.message || '操作失败')
  } finally {
    submitLoading.value = false
  }
}
</script>