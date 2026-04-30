<template>
  <el-dialog
    v-model="dialogVisible"
    :title="isEdit ? t('batchManagement.editBatch') : t('batchManagement.addBatch')"
    width="500px"
    :close-on-click-modal="false"
  >
    <el-form ref="formRef" :model="formData" :rules="formRules" label-width="100px">
      <el-form-item :label="t('batchManagement.batchNo')" prop="batch_no">
        <el-input
          v-model="formData.batch_no"
          :placeholder="t('batchManagement.batchNoPlaceholder')"
          :disabled="isEdit"
        />
      </el-form-item>
      <el-form-item :label="t('batchManagement.fruitType')" prop="fruit_type">
        <el-select v-model="formData.fruit_type" :placeholder="t('batchManagement.fruitTypePlaceholder')" :loading="!fruitTypes.length">
          <el-option
            v-for="item in fruitTypes"
            :key="item.code"
            :label="item.name"
            :value="item.code"
          />
        </el-select>
      </el-form-item>
      <el-form-item :label="t('batchManagement.origin')" prop="origin">
        <el-select v-model="formData.origin" :placeholder="t('batchManagement.originPlaceholder')" :loading="!origins.length">
          <el-option
            v-for="item in origins"
            :key="item.code"
            :label="item.name"
            :value="item.code"
          />
        </el-select>
      </el-form-item>
    </el-form>
    <template #footer>
      <el-button @click="dialogVisible = false">{{ t('common.cancel') }}</el-button>
      <el-button type="primary" @click="submitForm" :loading="submitLoading">
        {{ isEdit ? t('common.save') : t('common.add') }}
      </el-button>
    </template>
  </el-dialog>
</template>

<script setup lang="ts">
import { ref, reactive, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { ElMessage, type FormInstance } from 'element-plus'
import { batchApi } from '@/api'

const { t } = useI18n();

const props = defineProps({
  visible: {
    type: Boolean,
    default: false
  },
  isEdit: {
    type: Boolean,
    default: false
  },
  formData: {
    type: Object,
    default: () => ({
      id: null,
      batch_no: '',
      fruit_type: '',
      origin: '',
      status: 1
    })
  },
  fruitTypes: {
    type: Array,
    default: () => []
  },
  origins: {
    type: Array,
    default: () => []
  }
})

const emit = defineEmits(['update:visible', 'success'])

const dialogVisible = ref(props.visible)
const submitLoading = ref(false)
const formRef = ref<FormInstance>()

const localFormData = reactive({
  id: props.formData.id,
  batch_no: props.formData.batch_no,
  fruit_type: props.formData.fruit_type,
  origin: props.formData.origin,
  status: props.formData.status
})

const formRules = {
  fruit_type: [{ required: true, message: '请选择果型', trigger: 'change' }]
}

watch(() => props.visible, (newVal) => {
  dialogVisible.value = newVal
})

watch(() => props.formData, (newVal) => {
  Object.assign(localFormData, newVal)
}, { deep: true })

watch(dialogVisible, (newVal) => {
  emit('update:visible', newVal)
})

const submitForm = async () => {
  if (!formRef.value) return
  await formRef.value.validate()

  submitLoading.value = true
  try {
    if (props.isEdit) {
      const res = await batchApi.updateBatch(localFormData.id!, {
        batch_no: localFormData.batch_no,
        fruit_type: localFormData.fruit_type,
        origin: localFormData.origin,
        status: localFormData.status
      })
      if (res.code === 200) {
        ElMessage.success('更新成功')
        dialogVisible.value = false
        emit('success')
      }
    } else {
      const res = await batchApi.createBatch({
        batch_no: localFormData.batch_no || undefined,
        fruit_type: localFormData.fruit_type,
        origin: localFormData.origin || undefined
      })
      if (res.code === 200) {
        ElMessage.success('创建成功')
        dialogVisible.value = false
        emit('success')
      }
    }
  } catch (error) {
    console.error('操作失败:', error)
  } finally {
    submitLoading.value = false
  }
}
</script>
