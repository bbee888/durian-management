import { createApp } from 'vue';
import { createPinia } from 'pinia';
import App from './App.vue';
import router from './router';
import elementPlus from './plugins/element-plus';
import nprogress from './plugins/nprogress';
import i18n from './locales';
import './index.css';
import 'remixicon/fonts/remixicon.css';

// 创建Vue应用
const app = createApp(App);

//安装Pinia状态管理
const pinia = createPinia();
app.use(pinia);

//安装路由
app.use(router);

//安装i18n
app.use(i18n);

//安装Element Plus
app.use(elementPlus);

//配置路由进度条
router.beforeEach(() => {
  nprogress.start();
});

router.afterEach(() => {
  nprogress.done();
});

//挂应用
app.mount('#root');

//全局错误处理
app.config.errorHandler = (err, instance, info) => {
  console.error('Global error:', err);
  console.error('Component:', instance);
  console.error('Error info:', info);
};
