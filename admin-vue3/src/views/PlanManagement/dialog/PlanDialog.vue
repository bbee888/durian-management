<template>
  <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px">
    <el-form ref="formRef" :model="form" :rules="rules" label-width="100px">
      <el-form-item label="套餐代码" prop="plan_code">
        <el-input v-model="form.plan_code" :disabled="!!form.id" placeholder="如: free, pro, enterprise" />
      </el-form-item>
      <el-form-item label="显示名称" prop="name">
        <el-input v-model="form.name" placeholder="如: 免费版、专业版" />
      </el-form-item>
      <el-form-item label="说明" prop="description">
        <el-input v-model="form.description" type="textarea" :rows="3" placeholder="套餐详细说明" />
      </el-form-item>
      <el-row :gutter="20">
        <el-col :span="12">
          <el-form-item label="月批次限制" prop="max_batches_per_month">
            <el-input-number v-model="form.max_batches_per_month" :min="0" :step="10" style="width: 100%" />
            <div class="text-xs text-gray-500 mt-1">0表示无限制</div>
          </el-form-item>
        </el-col>
        <el-col :span="12">
          <el-form-item label="每批数量" prop="max_durians_per_batch">
            <el-input-number v-model="form.max_durians_per_batch" :min="0" :step="100" style="width: 100%" />
            <div class="text-xs text-gray-500 mt-1">0表示无限制</div>
          </el-form-item>
        </el-col>
      </el-row>
      <el-form-item label="月费(元)" prop="price">
        <el-input-number v-model="form.price" :min="0" :precision="2" :step="10" style="width: 100%" />
      </el-form-item>
      <el-form-item label="排序" prop="sort_order">
        <el-input-number v-model="form.sort_order" :min="0" />
      </el-form-item>
      <el-form-item label="功能配置" prop="features">
        <div class="space-y-2">
          <el-checkbox v-model="form.features.mqtt">MQTT 消息推送</el-checkbox>
          <br />
          <el-checkbox v-model="form.features.custom_dict">自定义字典</el-checkbox>
          <br />
          <el-checkbox v-model="form.features.export_excel">导出Excel</el-checkbox>
        </div>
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
  plan: {
    type: Object,
    default: null
  }
})

const emit = defineEmits(['update:visible', 'success'])

const formRef = ref<FormInstance>()
const submitLoading = ref(false)
const dialogTitle = ref('新增套餐')

const dialogVisible = computed({
  get: () => props.visible,
  set: (value) => emit('update:visible', value)
})

const defaultFeatures = {
  mqtt: false,
  custom_dict: false,
  export_excel: false
}

const form = reactive({
  id: null as number | null,
  plan_code: '',
  name: '',
  description: '',
  max_batches_per_month: 0,
  max_durians_per_batch: 0,
  features: { ...defaultFeatures },
  price: 0,
  is_active: true,
  sort_order: 0
})

const rules: FormRules = {
  plan_code: [{ required: true, message: '请输入套餐代码', trigger: 'blur' }],
  name: [{ required: true, message: '请输入显示名称', trigger: 'blur' }]
}

const resetForm = () => {
  Object.assign(form, {
    id: null,
    plan_code: '',
    name: '',
    description: '',
    max_batches_per_month: 0,
    max_durians_per_batch: 0,
    features: { ...defaultFeatures },
    price: 0,
    is_active: true,
    sort_order: 0
  })
  formRef.value?.resetFields()
}

// 监听plan变化，更新表单数据
watch(() => props.plan, (newPlan) => {
  if (newPlan) {
    dialogTitle.value = '编辑套餐'
    Object.assign(form, {
      ...newPlan,
      features: newPlan.features || { ...defaultFeatures }
    })
  } else {
    dialogTitle.value = '新增套餐'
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
      await adminApi.updatePlan(form.id, form)
      ElMessage.success('更新成功')
    } else {
      await adminApi.createPlan(form)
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