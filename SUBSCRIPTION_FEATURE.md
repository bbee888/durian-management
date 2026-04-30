# 用户订阅到期功能实现

## 功能说明
为商户账号添加使用期限控制，管理员可以设置用户的订阅到期时间，到期后用户将无法登录系统。

## 已完成的修改

### 1. 数据库层面
- ✅ 在 `users` 表中添加了 `subscription_end_date` 字段（DATETIME 类型）
- ✅ 运行迁移脚本：`python add_subscription_field.py`

### 2. 后端 API 修改

#### models.py
- ✅ User 模型添加 `subscription_end_date` 字段

#### routers/admin.py
- ✅ 添加 `UserCreate` schema，包含 `subscription_end_date` 字段
- ✅ 更新 `create_user` 接口，支持设置订阅到期时间
- ✅ 更新 `get_users` 接口，返回 `subscription_end_date` 和 `is_expired` 字段
- ✅ 在登录接口中添加订阅过期检查

#### routers/public.py
- ✅ 在 `login` 接口中添加订阅到期验证
- ✅ 如果订阅过期，返回 403 错误，并显示具体的到期时间

### 3. 前端管理界面修改

#### views/UserManagement.vue
- ✅ 添加用户表单中增加"使用期限"日期选择器
- ✅ 表格列表中添加"使用期限"列
- ✅ 状态列中增加"已过期"标签显示
- ✅ 提交数据时包含 `subscription_end_date`

#### services/index.ts
- ✅ `createUser` 方法已存在，支持传递 `subscription_end_date`

## 使用流程

### 管理员操作
1. 登录后台管理系统
2. 进入"用户管理"页面
3. 点击"添加用户"按钮
4. 填写用户信息，包括：
   - 用户名
   - 密码
   - 公司名称
   - 联系人
   - 联系电话
   - **使用期限**（可选，不设置则永久有效）
5. 点击"确定"创建用户

### 用户登录
- **未过期**：正常登录
- **已过期**：登录失败，提示"使用期限已到期，到期时间：YYYY-MM-DD"
- **已禁用**：登录失败，提示"账号已被禁用"

## 数据库迁移

运行以下命令添加新字段：
```bash
cd fastapi
python add_subscription_field.py
```

## API 变更

### POST /admin/users
请求体新增字段：
```json
{
  "username": "user1",
  "password": "password123",
  "company_name": "公司 A",
  "contact_name": "张三",
  "contact_phone": "13800138000",
  "subscription_end_date": "2026-12-31"  // 新增，格式 YYYY-MM-DD
}
```

### GET /admin/users
响应新增字段：
```json
{
  "total": 1,
  "list": [{
    "id": 1,
    "username": "user1",
    "subscription_end_date": "2026-12-31",  // 新增
    "is_expired": false,  // 新增，表示是否已过期
    ...
  }]
}
```

### POST /public/login
响应变更：
- 如果订阅过期，返回 403 错误
- error detail: "使用期限已到期，到期时间：2026-03-19"

## 注意事项

1. **使用期限是可选的**：如果不设置，用户账号永久有效
2. **自动禁用**：系统会在登录时自动检查，不需要定时任务
3. **精确到天**：日期格式为 YYYY-MM-DD，到期当天的 23:59:59 之前都可以登录
4. **管理员不受影响**：此功能只影响商户/用户端登录，不影响后台管理员

## 后续可扩展功能

1. **批量修改**：支持批量设置多个用户的到期时间
2. **到期提醒**：提前 N 天发送消息提醒
3. **续费功能**：管理员可以延长用户的订阅时间
4. **套餐关联**：不同的套餐对应不同的默认订阅时长
