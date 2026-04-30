<template>
  <!-- 上传Excel对话框 -->
  <el-dialog
    v-model="dialogVisible"
    title="批量上传榴莲数据"
    width="600px"
    :close-on-click-modal="false"
    @close="handleClose"
  >
    <el-form ref="uploadFormRef" :model="uploadForm" :rules="uploadRules" label-width="80px">
      <el-form-item label="果型" prop="fruit_type">
        <el-select v-model="uploadForm.fruit_type" placeholder="请选择果型" :loading="!fruitTypes.length">
          <el-option
            v-for="item in fruitTypes"
            :key="item.code"
            :label="item.name"
            :value="item.code"
          />
        </el-select>
      </el-form-item>
      <el-form-item label="产地" prop="origin">
        <el-select v-model="uploadForm.origin" placeholder="请选择产地" :loading="!origins.length">
          <el-option
            v-for="item in origins"
            :key="item.code"
            :label="item.name"
            :value="item.code"
          />
        </el-select>
      </el-form-item>
      <el-form-item label="Excel" prop="file">
        <el-upload
          ref="uploadRef"
          class="upload-demo w-full"
          drag
          :auto-upload="false"
          :limit="1"
          :on-change="handleFileChange"
          :on-exceed="handleExceed"
          accept=".xlsx,.xls"
        >
          <el-icon class="el-icon--upload"><Upload /></el-icon>
          <div class="el-upload__text">
            拖拽文件到此处或 <em>点击上传</em>
          </div>
          <template #tip>
            <div class="el-upload__tip text-slate-400">
              支持 .xlsx, .xls 格式
            </div>
          </template>
        </el-upload>
      </el-form-item>
    </el-form>
    <template #footer>
      <el-button @click="handleClose">取消</el-button>
      <el-button type="primary" @click="submitUpload" :loading="uploadLoading">
        提交上传
      </el-button>
    </template>
  </el-dialog>
</template>

<script setup lang="ts">
import { ref, reactive, watch, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import type { FormInstance } from 'element-plus'
import { Upload } from '@element-plus/icons-vue'
import { batchApi, userApi } from '@/api'

// Props
const props = defineProps<{
  modelValue: boolean
}>()

// Emits
const emit = defineEmits<{
  (e: 'update:modelValue', value: boolean): void
  (e: 'success'): void
}>()

// Dialog visibility
const dialogVisible = ref(false)

// Watch for v-model changes
watch(() => props.modelValue, (val) => {
  dialogVisible.value = val
  if (val) {
    loadDicts()
  }
})

watch(dialogVisible, (val) => {
  emit('update:modelValue', val)
})

// Refs
const uploadFormRef = ref<FormInstance>()
const uploadRef = ref()
const uploadLoading = ref(false)

// 数据字典
const fruitTypes = ref<any[]>([])
const origins = ref<any[]>([])

// 加载数据字典
const loadDicts = async () => {
  try {
    console.log('开始加载字典数据...')

    // 获取果型字典
    const fruitTypeRes = await userApi.getDicts('fruit_type')
    console.log('果型字典响应:', fruitTypeRes)
    if (fruitTypeRes.code === 200) {
      fruitTypes.value = fruitTypeRes.data || []
      console.log('果型列表:', fruitTypes.value)
      if (fruitTypes.value.length > 0 && !uploadForm.fruit_type) {
        uploadForm.fruit_type = fruitTypes.value[0].code
      }
    } else {
      console.error('果型字典获取失败:', fruitTypeRes)
    }

    // 获取产地质典
    const originRes = await userApi.getDicts('origin')
    console.log('产地质典响应:', originRes)
    if (originRes.code === 200) {
      origins.value = originRes.data || []
      console.log('产地列表:', origins.value)
      if (origins.value.length > 0 && !uploadForm.origin) {
        uploadForm.origin = origins.value[0].code
      }
    } else {
      console.error('产地质典获取失败:', originRes)
    }
  } catch (error) {
    console.error('加载字典数据失败:', error)
    ElMessage.error('加载字典数据失败')
  }
}

// Upload form data
const uploadForm = reactive({
  fruit_type: '',
  origin: '',
  file: null as File | null
})

const uploadRules = {
  fruit_type: [{ required: true, message: '请选择果型', trigger: 'change' }],
  origin: [{ required: true, message: '请选择产地', trigger: 'change' }]
}

// Handle file change
const handleFileChange = (uploadFile: any) => {
  uploadForm.file = uploadFile.raw
}

// Handle file exceed limit
const handleExceed = () => {
  ElMessage.warning('只能上传一个文件')
}

// Submit upload
const submitUpload = async () => {
  if (!uploadForm.file) {
    ElMessage.warning('请上传Excel文件')
    return
  }

  await uploadFormRef.value?.validate()

  uploadLoading.value = true
  try {
    const res = await batchApi.createBatchWithExcel(
      {
        fruit_type: uploadForm.fruit_type,
        origin: uploadForm.origin
      },
      uploadForm.file
    )

    if (res.code === 200) {
      ElMessage.success(`上传成功！批次编号: ${res.data.batch_no}，共 ${res.data.success} 条数据`)
      emit('success')
      handleClose()
    }
  } catch (error: any) {
    console.error('上传失败详细错误:', error)
    const responseData = error?.response?.data
    console.error('错误响应数据:', responseData)

    let errorMsg = '上传失败'
    if (responseData?.detail) {
      if (Array.isArray(responseData.detail)) {
        // 422错误,detail是数组
        errorMsg = responseData.detail.map((d: any) => `${d.loc?.join('.')}: ${d.msg}`).join('; ')
      } else if (typeof responseData.detail === 'string') {
        errorMsg = responseData.detail
      }
    } else if (error?.message) {
      errorMsg = error.message
    }

    ElMessage.error(errorMsg)
  } finally {
    uploadLoading.value = false
  }
}

// Handle close
const handleClose = () => {
  dialogVisible.value = false
  uploadForm.fruit_type = fruitTypes.value.length > 0 ? fruitTypes.value[0].code : ''
  uploadForm.origin = origins.value.length > 0 ? origins.value[0].code : ''
  uploadForm.file = null
  uploadFormRef.value?.resetFields()
}

// 组件挂载时加载字典数据
onMounted(() => {
  loadDicts()
})
</script>