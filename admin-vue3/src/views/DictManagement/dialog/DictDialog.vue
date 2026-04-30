<template>
  <el-dialog v-model="dialogVisible" :title="dialogTitle" width="500px">
    <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
      <el-form-item label="类型" prop="type">
        <el-select v-model="form.type" :disabled="!!form.id" allow-create filterable>
          <el-option v-for="t in dictTypes" :key="t" :label="t" :value="t" />
        </el-select>
      </el-form-item>
      <el-form-item label="编码" prop="code">
        <el-input v-model="form.code" :disabled="!!form.id" />
      </el-form-item>
      <el-form-item label="名称" prop="name">
        <el-input v-model="form.name" />
      </el-form-item>
      <el-form-item label="排序" prop="sort_order">
        <el-input-number v-model="form.sort_order" :min="0" />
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
  dict: {
    type: Object,
    default: null
  },
  dictTypes: {
    type: Array,
    default: () => []
  },
  defaultType: {
    type: String,
    default: ''
  }
})

const emit = defineEmits(['update:visible', 'success'])

const formRef = ref<FormInstance>()
const submitLoading = ref(false)
const dialogTitle = ref('新增字典')

const dialogVisible = computed({
  get: () => props.visible,
  set: (value) => emit('update:visible', value)
})

const form = reactive({
  id: null as number | null,
  type: '',
  code: '',
  name: '',
  sort_order: 0,
  is_active: true
})

const rules: FormRules = {
  type: [{ required: true, message: '请输入类型', trigger: 'blur' }],
  code: [{ required: true, message: '请输入编码', trigger: 'blur' }],
  name: [{ required: true, message: '请输入名称', trigger: 'blur' }]
}
const resetForm = () => {
  Object.assign(form, {
    id: null,
    type: props.defaultType || '',
    code: '',
    name: '',
    sort_order: 0,
    is_active: true
  })
  formRef.value?.resetFields()
}

// 监听dict变化，更新表单数据
watch(() => props.dict, (newDict) => {
  if (newDict) {
    dialogTitle.value = '编辑字典'
    Object.assign(form, { ...newDict })
  } else {
    dialogTitle.value = '新增字典'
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
      await adminApi.updateDict(form.id, form)
      ElMessage.success('更新成功')
    } else {
      await adminApi.createDict(form)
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