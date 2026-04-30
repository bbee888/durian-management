<template>
  <el-dialog
    v-model="dialogVisible"
    title="编辑用户套餐"
    width="500px"
    :close-on-click-modal="false"
  >
    <el-form
      ref="formRef"
      :model="form"
      :rules="rules"
      label-width="100px"
    >
      <el-form-item label="用户名">
        <el-input v-model="userName" disabled />
      </el-form-item>
      <el-form-item label="当前套餐">
        <el-tag v-if="currentPlan" :type="getPlanTagType(currentPlan.plan_code)">
          {{ getPlanName(currentPlan.plan_code) }}
        </el-tag>
        <el-tag v-else type="info">无套餐</el-tag>
      </el-form-item>
      <el-form-item label="选择套餐" prop="plan_id">
        <el-select v-model="form.plan_id" placeholder="请选择套餐" style="width: 100%">
          <el-option
            v-for="plan in planList"
            :key="plan.id"
            :label="plan.name"
            :value="plan.id"
          />
        </el-select>
      </el-form-item>
      <el-form-item label="套餐状态" prop="status">
        <el-select v-model="form.status" placeholder="请选择状态" style="width: 100%">
          <el-option label="有效" :value="1" />
          <el-option label="过期" :value="0" />
          <el-option label="取消" :value="2" />
          <el-option label="试用" :value="3" />
        </el-select>
      </el-form-item>
      <el-form-item label="开始时间" prop="start_time">
        <el-date-picker
          v-model="form.start_time"
          type="datetime"
          placeholder="选择开始时间"
          style="width: 100%"
          value-format="YYYY-MM-DD HH:mm:ss"
        />
      </el-form-item>
      <el-form-item label="结束时间" prop="end_time">
        <el-date-picker
          v-model="form.end_time"
          type="datetime"
          placeholder="选择结束时间"
          style="width: 100%"
          value-format="YYYY-MM-DD HH:mm:ss"
        />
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
const planList = ref<any[]>([])

const dialogVisible = computed({
  get: () => props.visible,
  set: (value) => emit('update:visible', value)
})

const userName = computed(() => props.user?.username || '')
const currentPlan = computed(() => props.user?.subscription || null)

const form = reactive({
  plan_id: null as number | null,
  status: 1,
  start_time: '',
  end_time: ''
})

const rules: FormRules = {
  plan_id: [{ required: true, message: '请选择套餐', trigger: 'change' }],
  status: [{ required: true, message: '请选择状态', trigger: 'change' }],
  start_time: [{ required: true, message: '请选择开始时间', trigger: 'change' }],
  end_time: [{ required: true, message: '请选择结束时间', trigger: 'change' }]
}

// 获取套餐列表
const fetchPlans = async () => {
  try {
    const res: any = await adminApi.getPlans()
    planList.value = res || []
  } catch (error) {
    console.error('获取套餐列表失败:', error)
  }
}

watch(() => props.visible, (visible) => {
  if (visible) {
    fetchPlans()
    if (props.user?.subscription) {
      const sub = props.user.subscription
      form.plan_id = sub.plan_id
      form.status = sub.status
      form.start_time = formatDateTime(sub.start_time)
      form.end_time = formatDateTime(sub.end_time)
    } else {
      // 默认新套餐：试用状态，30天有效期
      form.plan_id = 1
      form.status = 3
      const now = new Date()
      form.start_time = formatDateTime(now.toISOString())
      const endDate = new Date(now.getTime() + 30 * 24 * 60 * 60 * 1000)
      form.end_time = formatDateTime(endDate.toISOString())
    }
  }
})

const formatDateTime = (dateStr: string) => {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  const year = date.getFullYear()
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')
  const hours = String(date.getHours()).padStart(2, '0')
  const minutes = String(date.getMinutes()).padStart(2, '0')
  const seconds = String(date.getSeconds()).padStart(2, '0')
  return `${year}-${month}-${day} ${hours}:${minutes}:${seconds}`
}

const getPlanTagType = (planCode: string) => {
  const types: Record<string, any> = {
    'free': 'info',
    'pro': 'success',
    'month': 'warning',
    'enterprise': 'danger'
  }
  return types[planCode] || 'info'
}

const getPlanName = (planCode: string) => {
  const names: Record<string, string> = {
    'free': '体验版',
    'pro': '专业版',
    'month': '包月版',
    'enterprise': '企业版'
  }
  return names[planCode] || planCode
}

const handleCancel = () => {
  emit('update:visible', false)
}

const handleSubmit = async () => {
  if (!formRef.value || !props.user) return

  await formRef.value.validate(async (valid) => {
    if (!valid) return

    submitting.value = true
    try {
      await adminApi.updateUserSubscription(props.user.id, {
        plan_id: form.plan_id,
        status: form.status,
        start_time: form.start_time,
        end_time: form.end_time
      })

      ElMessage.success('套餐更新成功')
      emit('update:visible', false)
      emit('success')
    } catch (error: any) {
      ElMessage.error(error?.message || '套餐更新失败')
    } finally {
      submitting.value = false
    }
  })
}
</script>
