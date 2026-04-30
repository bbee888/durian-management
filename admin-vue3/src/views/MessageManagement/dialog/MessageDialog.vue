<template>
  <el-dialog v-model="dialogVisible" title="发送消息" width="600px">
    <el-form ref="formRef" :model="form" :rules="rules" label-width="100px">
      <el-form-item label="标题" prop="title">
        <el-input v-model="form.title" placeholder="请输入消息标题" />
      </el-form-item>
      <el-form-item label="内容" prop="content">
        <el-input v-model="form.content" type="textarea" :rows="4" placeholder="请输入消息内容" />
      </el-form-item>
      <el-form-item label="目标" prop="target_type">
        <el-radio-group v-model="form.target_type" @change="handleTargetTypeChange">
          <el-radio :value="0">全体用户</el-radio>
          <el-radio :value="1">指定用户</el-radio>
        </el-radio-group>
      </el-form-item>
      <el-form-item
        v-if="form.target_type === 1"
        label="选择用户"
        prop="target_user_ids"
      >
        <el-select
          v-model="form.target_user_ids"
          multiple
          filterable
          placeholder="请选择接收消息的用户"
          style="width: 100%"
          v-loading="loadingUsers"
        >
          <el-option
            v-for="user in userList"
            :key="user.id"
            :label="`${user.contact_name} (${user.contact_phone})`"
            :value="user.id"
          />
        </el-select>
        <div class="text-xs text-gray-400 mt-1">
          已选择 {{ form.target_user_ids.length }} 个用户
        </div>
      </el-form-item>
    </el-form>
    <template #footer>
      <el-button @click="handleCancel">取消</el-button>
      <el-button type="primary" @click="handleSubmit" :loading="submitLoading">
        {{ form.target_type === 1 ? `发送给 ${form.target_user_ids.length} 位用户` : '发送给全体用户' }}
      </el-button>
    </template>
  </el-dialog>
</template>

<script setup lang="ts">
import { ref, reactive, defineProps, defineEmits, onMounted, computed } from 'vue'
import { ElMessage } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'
import { adminApi } from '@/services'

const props = defineProps({
  visible: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits(['update:visible', 'success'])

const formRef = ref<FormInstance>()
const submitLoading = ref(false)
const userList = ref<any[]>([])
const loadingUsers = ref(false)

const dialogVisible = computed({
  get: () => props.visible,
  set: (value) => emit('update:visible', value)
})

const form = reactive({
  title: '',
  content: '',
  target_type: 0,
  target_user_ids: [] as number[]
})

const rules: FormRules = {
  title: [{ required: true, message: '请输入标题', trigger: 'blur' }],
  content: [{ required: true, message: '请输入内容', trigger: 'blur' }],
  target_user_ids: [
    {
      validator: (rule: any, value: any, callback: any) => {
        if (form.target_type === 1 && (!value || value.length === 0)) {
          callback(new Error('请至少选择一个用户'))
        } else {
          callback()
        }
      },
      trigger: 'change'
    }
  ]
}

// 加载用户列表
const loadUserList = async () => {
  loadingUsers.value = true
  try {
    const res: any = await adminApi.getUsers({
      page: 1,
      size: 1000 // 获取所有用户用于选择
    })
    userList.value = res.list || []
  } catch (error) {
    console.error('加载用户列表失败:', error)
    ElMessage.error('加载用户列表失败')
  } finally {
    loadingUsers.value = false
  }
}

// 当弹窗显示时加载用户列表
onMounted(() => {
  if (props.visible) {
    loadUserList()
  }
})

const handleTargetTypeChange = (value: number) => {
  // 当切换到指定用户时，清空已选用户
  if (value === 1) {
    form.target_user_ids = []
  }
}

const handleCancel = () => {
  resetForm()
  emit('update:visible', false)
}

const resetForm = () => {
  form.title = ''
  form.content = ''
  form.target_type = 0
  form.target_user_ids = []
  formRef.value?.resetFields()
}

const handleSubmit = async () => {
  if (!formRef.value) return

  // 验证：如果选择指定用户，必须至少选择一个用户
  if (form.target_type === 1 && form.target_user_ids.length === 0) {
    ElMessage.warning('请至少选择一个用户')
    return
  }

  await formRef.value.validate()

  submitLoading.value = true
  try {
    // 准备提交数据
    const submitData = {
      title: form.title,
      content: form.content,
      target_type: form.target_type,
      // 只有选择指定用户时才提交target_user_ids
      target_user_ids: form.target_type === 1 ? form.target_user_ids : []
    }

    await adminApi.createMessage(submitData)
    ElMessage.success(
      form.target_type === 1
        ? `成功发送给 ${form.target_user_ids.length} 位用户`
        : '成功发送给全体用户'
    )
    emit('update:visible', false)
    emit('success')
    resetForm()
  } catch (error: any) {
    console.error('发送消息失败:', error)
    ElMessage.error(error?.message || '发送失败')
  } finally {
    submitLoading.value = false
  }
}
</script>