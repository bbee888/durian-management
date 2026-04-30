<template>
  <el-dialog
    v-model="dialogVisible"
    :title="dialogTitle"
    width="500px"
    :close-on-click-modal="false"
    @closed="resetForm"
  >
    <el-form
      ref="formRef"
      :model="form"
      :rules="rules"
      label-width="100px"
    >
      <el-form-item label="用户名" prop="username">
        <el-input v-model="form.username" placeholder="请输入用户名" :disabled="!!form.id" />
      </el-form-item>
      <el-form-item label="密码" prop="password" v-if="!form.id">
        <el-input v-model="form.password" type="password" placeholder="请输入密码" show-password />
      </el-form-item>
      <el-form-item label="公司名称" prop="company_name">
        <el-input v-model="form.company_name" placeholder="请输入公司名称" />
      </el-form-item>
      <el-form-item label="联系人" prop="contact_name">
        <el-input v-model="form.contact_name" placeholder="请输入联系人姓名" />
      </el-form-item>
      <el-form-item label="联系电话" prop="contact_phone">
        <el-input v-model="form.contact_phone" placeholder="请输入联系电话" />
      </el-form-item>
    </el-form>
    <template #footer>
      <el-button @click="handleCancel">取消</el-button>
      <el-button type="primary" @click="handleSubmit" :loading="submitting">确定</el-button>
    </template>
  </el-dialog>
</template>

<script setup lang="ts">
import { ref, reactive, defineProps, defineEmits, computed, watch } from 'vue'
import { ElMessage } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'
import { adminApi } from '@/services'

const props = defineProps({
  visible: {
    type: Boolean,
    default: false
  },
  user: {
    type: Object,
    default: null
  }
})

const emit = defineEmits(['update:visible', 'success'])

const formRef = ref<FormInstance>()
const submitting = ref(false)
const dialogTitle = ref('添加用户')

const dialogVisible = computed({
  get: () => props.visible,
  set: (value) => emit('update:visible', value)
})

const form = reactive({
  id: null as number | null,
  username: '',
  password: '',
  company_name: '',
  contact_name: '',
  contact_phone: ''
})

const rules: FormRules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 3, max: 20, message: '用户名长度在 3-20 个字符', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码长度不能少于 6 位', trigger: 'blur' }
  ],
  company_name: [
    { message: '请输入公司名称', trigger: 'blur' }
  ],
  contact_name: [
    { message: '请输入联系人姓名', trigger: 'blur' }
  ],
  contact_phone: [
    { message: '请输入联系电话', trigger: 'blur' },
    { pattern: /^1[3-9]\d{9}$/, message: '请输入正确的手机号', trigger: 'blur' }
  ]
}

const resetForm = () => {
  formRef.value?.resetFields()
  form.id = null
  form.username = ''
  form.password = ''
  form.company_name = ''
  form.contact_name = ''
  form.contact_phone = ''
}

watch(() => props.user, (newUser) => {
  if (newUser) {
    dialogTitle.value = '编辑用户'
    Object.assign(form, {
      id: newUser.id,
      username: newUser.username,
      password: '',
      company_name: newUser.company_name,
      contact_name: newUser.contact_name,
      contact_phone: newUser.contact_phone
    })
  } else {
    dialogTitle.value = '添加用户'
    resetForm()
  }
}, { immediate: true })



const handleCancel = () => {
  emit('update:visible', false)
  resetForm()
}

const handleSubmit = async () => {
  if (!formRef.value) return

  await formRef.value.validate(async (valid) => {
    if (!valid) return

    submitting.value = true
    try {
      if (form.id) {
        const updateData: any = {
          company_name: form.company_name,
          contact_name: form.contact_name,
          contact_phone: form.contact_phone
        }
        if (form.password) {
          updateData.password = form.password
        }
        await adminApi.updateUser(form.id, updateData)
        ElMessage.success('更新成功')
      } else {
        await adminApi.createUser({
          username: form.username,
          password: form.password,
          company_name: form.company_name,
          contact_name: form.contact_name,
          contact_phone: form.contact_phone
        })
        ElMessage.success('添加成功')
      }
      emit('update:visible', false)
      emit('success')
      resetForm()
    } catch (error: any) {
      ElMessage.error(error?.message || '操作失败')
    } finally {
      submitting.value = false
    }
  })
}
</script>