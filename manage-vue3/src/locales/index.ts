import { createI18n } from 'vue-i18n'
import zhCN from './zh-CN'
import thTH from './th-TH'
import viVN from './vi-VN'

const messages = {
  'zh-CN': zhCN,
  'th-TH': thTH,
  'vi-VN': viVN
}

const validLangs = ['zh-CN', 'th-TH', 'vi-VN']
const savedLang = localStorage.getItem('language')
const initialLocale: string = validLangs.includes(savedLang || '') ? (savedLang as string) : 'zh-CN'

const i18n = createI18n({
  legacy: false,
  locale: initialLocale,
  fallbackLocale: 'zh-CN',
  messages
})

// 多标签页同步：监听 storage 变化
window.addEventListener('storage', (e) => {
  if (e.key === 'language' && e.newValue && validLangs.includes(e.newValue)) {
    ;(i18n.global.locale as any) = e.newValue
  }
})

export default i18n
