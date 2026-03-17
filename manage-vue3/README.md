#榴分拣数据管理系统 (Durian Sort Data Management System)

一个基于Vue 3 + TypeScript + Vite的现代化数据管理平台，专门用于榴莲库存和分类管理。

## 项目特点

- **现代技术栈**: Vue 3 + TypeScript + Vite + TailwindCSS
- **组件库**: Element Plus UI组件
- **路由管理**: Vue Router 4
- **状态管理**: Pinia
- **HTTP客户端**: Axios (已配置拦截器)
- **开发工具**: Vue DevTools + Vue Inspector
- **进度条**: NProgress (路由切换进度显示)
- **实用工具**: @vueuse/core, lodash

##技术架构

```
src/
├── components/          #组件
│  └── layout/         #布局组件
├── views/              # 页面组件
├── router/             #路配置
├── stores/             # Pinia状态管理
├── services/           # API服务层
├── plugins/            #插配置配置
├── App.vue            #根
└── main.ts            #应用入口
```

##已安装的核心依赖

###运行时依赖

- `vue-router@4` -路管理
- `axios` - HTTP客户端
- `element-plus` - UI组件库
- `pinia` - 状态管理
- `nprogress` -进条
- `@vueuse/core` - Vue组合式API工具
- `lodash` -工具函数库

### 开发依赖

- `vite-plugin-vue-devtools` - Vue开发工具
- `vite-plugin-vue-inspector` -组件检查器
- `@types/nprogress` - NProgress类型定义

##功能特性

### 1.路由系统

-多页面路由管理 -路由守卫和懒加载

- 页面标题自动设置

### 2. 状态管理

- **App Store**:全局状态、加载状态、通知管理
- **Inventory Store**:库管理、搜索过滤
- **User Store**: 用户认证、权限管理

### 3. UI组件

- 响应式侧边栏导航
- Element Plus组件集成
- TailwindCSS样式系统
- 自定义绿色主题 (#49ec13)

### 4. HTTP服务

- Axios拦截器配置
- 请求/响应统一处理
- 自动加载状态管理 -错误处理和通知

### 5. 开发工具

- Vue DevTools集成 -组件检查器 -热载支持
- TypeScript类型支持

##快速开始

###安装依赖

```bash
npm install
```

###启动开发服务器

```bash
npm run dev
```

###构建生产版本

```bash
npm run build
```

###生产构建

```bash
npm run preview
```

##环境配置

创建 `.env.local` 文件:

```env
VITE_API_BASE_URL=http://localhost:3001/api
```

## 项目结构说明

###路由配置 (`src/router/index.ts`)

- 5个主要页面路由 -路由元信息配置 -导航守卫

### 状态管理 (`src/stores/`)

- `app.ts`:全局应用状态
- `inventory.ts`:库存管理状态
- `user.ts`: 用户认证状态

### API服务 (`src/services/`)

- `api.ts`: Axios基础配置和拦截器
- `index.ts`: 业务API封装

###组件 (`src/components/layout/MainLayout.vue`) -响应式侧边栏

- 顶部导航栏 -路由视图容器

## 开发工具

项目集成了以下开发工具:

1. **Vue DevTools**:调试Vue组件状态
2. **Vue Inspector**:检查组件结构
3. **TypeScript**:完整的类型支持
4. **ESLint**: 代码质量检查

##浏器览器支持

- Chrome 80+
- Firefox 74+
- Safari 13.1+
- Edge 80+

##许证

MIT License
