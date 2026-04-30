<template>
  <el-dialog
    v-model="dialogVisible"
    :title="t('messageCenter.messageDetail')"
    width="600px"
  >
    <div v-if="currentMessage">
      <div class="mb-6">
        <div class="flex items-center gap-2 mb-2">
          <h2 class="text-xl font-bold">{{ currentMessage.title }}</h2>
          <el-tag :type="currentMessage.target_type === 0 ? 'primary' : 'success'" size="small">
            {{ currentMessage.target_type === 0 ? t('messageCenter.allUsers') : t('messageCenter.specifiedUsers') }}
          </el-tag>
        </div>
        <div class="text-sm text-gray-500 flex items-center gap-4">
          <span>{{ t('messageCenter.sendTime') }}：{{ currentMessage.created_at }}</span>
          <el-tag v-if="currentMessage.is_read" type="success" size="small">
            {{ t('messageCenter.readAt') }} {{ currentMessage.read_at }}
          </el-tag>
        </div>
      </div>
      <div class="p-4 bg-gray-50 rounded-lg">
        <p class="text-gray-900 leading-relaxed whitespace-pre-wrap">{{ currentMessage.content }}</p>
      </div>
    </div>
    <template #footer>
      <el-button @click="dialogVisible = false">{{ t('common.close') }}</el-button>
      <el-button
        v-if="!currentMessage?.is_read"
        type="primary"
        @click="handleMarkAsRead"
      >
        {{ t('messageCenter.markAsRead') }}
      </el-button>
    </template>
  </el-dialog>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { ElMessage } from 'element-plus'
import { userApi } from '@/api'

const { t } = useI18n();

const props = defineProps({
  visible: {
    type: Boolean,
    default: false
  },
  currentMessage: {
    type: Object,
    default: null
  }
})

const emit = defineEmits(['update:visible', 'marked-read'])

const dialogVisible = ref(props.visible)

watch(() => props.visible, (newVal) => {
  dialogVisible.value = newVal
})

watch(dialogVisible, (newVal) => {
  emit('update:visible', newVal)
})

const handleMarkAsRead = async () => {
  if (!props.currentMessage?.id) return
  
  try {
    await userApi.markMessageAsRead(props.currentMessage.id)
    ElMessage.success('已标记为已读')
    emit('marked-read')
    dialogVisible.value = false
  } catch (error: any) {
    console.error('标记已读失败:', error)
    ElMessage.error(error?.message || '标记已读失败')
  }
}
</script>

<style scoped>
.whitespace-pre-wrap {
  white-space: pre-wrap;
  word-wrap: break-word;
}
</style>
