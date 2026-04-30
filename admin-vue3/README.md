# 管理后台

## 项目结构

```
admin-vue3/
├── src/
│   ├── components/    # 公共组件
│   ├── router/        # 路由配置
│   ├── services/      # API 接口
│   ├── views/         # 页面视图
│   └── assets/        # 静态资源
├── package.json
└── vite.config.ts
```

## 功能模块

- **仪表盘**: 统计用户、批次等数据
- **用户管理**: 查看、启用/禁用商户用户
- **管理员管理**: 增删改管理员账号
- **角色权限**: 配置角色权限
- **字典管理**: 管理系统字典（果型、产地等）
- **消息管理**: 发送系统通知
- **操作日志**: 查看管理员操作记录

## 启动方式

```bash
# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

默认访问地址: http://localhost:3000

## API 接口

管理后台 API 位于 `/api/admin/*` 路径下：

- `POST /api/admin/login` - 登录
- `GET /api/admin/me` - 当前管理员信息
- `GET /api/admin/stats` - 统计接口
- `GET/POST/PUT/DELETE /api/admin/admins` - 管理员管理
- `GET /api/admin/roles` - 角色管理
- `GET /api/admin/permissions` - 权限管理
- `GET/POST/PUT/DELETE /api/admin/dicts` - 字典管理
- `GET /api/admin/users` - 用户管理
- `GET/POST/DELETE /api/admin/messages` - 消息管理
- `GET /api/admin/logs` - 操作日志

## 注意事项

1. 首次使用需要确保数据库中已创建管理员相关表（参考 `durian_sorting_db.sql`）
2. 超级管理员账号默认用户名: `admin`，密码需在数据库中设置 bcrypt 哈希值
3. 前端代理已配置，将 `/api` 请求转发到后端 `http://localhost:8000`
