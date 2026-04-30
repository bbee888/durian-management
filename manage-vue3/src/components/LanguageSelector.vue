<template>
  <el-dropdown trigger="click" @command="handleLanguageChange">
    <span class="language-selector cursor-pointer flex items-center gap-2">
      <span>{{ currentLanguageLabel }}</span>
      <el-icon class="el-icon--right"><ArrowDown /></el-icon>
    </span>
    <template #dropdown>
      <el-dropdown-menu>
        <el-dropdown-item command="zh-CN">
          <span class="flex items-center gap-2">
            <span>🇨🇳</span>
            <span>中文</span>
          </span>
        </el-dropdown-item>
        <el-dropdown-item command="th-TH">
          <span class="flex items-center gap-2">
            <span>🇹🇭</span>
            <span>ไทย</span>
          </span>
        </el-dropdown-item>
        <el-dropdown-item command="vi-VN">
          <span class="flex items-center gap-2">
            <span>🇻🇳</span>
            <span>Tiếng Việt</span>
          </span>
        </el-dropdown-item>
      </el-dropdown-menu>
    </template>
  </el-dropdown>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { ElMessage } from 'element-plus'
import { ArrowDown } from '@element-plus/icons-vue'

const { locale } = useI18n()

const languages = {
  'zh-CN': { label: '中文', flag: '🇨🇳' },
  'th-TH': { label: 'ไทย', flag: '🇹🇭' },
  'vi-VN': { label: 'Tiếng Việt', flag: '🇻🇳' }
}

const currentLanguageLabel = computed(() => {
  return languages[locale.value as keyof typeof languages]?.label || '中文'
})

const handleLanguageChange = (lang: string) => {
  locale.value = lang
  localStorage.setItem('language', lang)
  localStorage.setItem('language_updated', Date.now().toString())
  ElMessage.success(`已切换到${languages[lang as keyof typeof languages].label}`)
}
</script>

<style scoped>
.language-selector {
  padding: 8px 12px;
  border-radius: 6px;
  transition: background-color 0.3s;
}

.language-selector:hover {
  background-color: rgba(0, 0, 0, 0.05);
}

.dark .language-selector:hover {
  background-color: rgba(255, 255, 255, 0.1);
}
</style>
