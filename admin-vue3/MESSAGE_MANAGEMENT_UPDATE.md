# 消息管理模块更新总结

## 修复的问题

### 1. 缺少指定用户选择框 ✅

**问题描述**：
- 当选择"指定用户"时，页面没有显示用户选择输入框
- 无法选择要发送消息的特定用户

**解决方案**：
- 添加了多选下拉框组件 `el-select`，支持多选和搜索
- 当 `target_type === 1` 时显示用户选择器
- 显示格式：`联系人姓名 (手机号)`
- 实时显示已选用户数量

### 2. 消息发送逻辑优化 ✅

**优化内容**：
- 添加表单验证：选择指定用户时必须至少选择一个用户
- 提交数据时根据目标类型正确设置 `target_user_ids`
- 发送成功后显示友好的提示信息（指定用户显示发送数量）
- 目标类型切换时自动清空已选用户

### 3. 用户体验优化 ✅

**新增功能**：
- 用户列表支持搜索过滤（`filterable`）
- 按钮文本动态显示：根据选择的目标类型和用户数变化
- 加载状态提示：加载用户列表时显示加载状态
- 表单验证错误提示

## 代码实现

### 前端组件更新

#### 1. 添加用户选择器
```vue
<el-form-item
  v-if="form.target_type === 1"
  label="选择用户"
  prop="target_user_ids"
>
  <el-select
    v-model="form.target_user_ids"
    multiple
    filterable
    placeholder="请选择接收消息的用户"
    style="width: 100%"
  >
    <el-option
      v-for="user in userList"
      :key="user.id"
      :label="`${user.contact_name} (${user.contact_phone})`"
      :value="user.id"
    />
  </el-select>
  <div class="text-xs text-gray-400 mt-1">
    已选择 {{ form.target_user_ids.length }} 个用户
  </div>
</el-form-item>
```

#### 2. 表单验证规则
```typescript
const rules: FormRules = {
  title: [{ required: true, message: '请输入标题', trigger: 'blur' }],
  content: [{ required: true, message: '请输入内容', trigger: 'blur' }],
  target_user_ids: [
    {
      validator: (rule: any, value: any, callback: any) => {
        if (form.target_type === 1 && (!value || value.length === 0)) {
          callback(new Error('请至少选择一个用户'))
        } else {
          callback()
        }
      },
      trigger: 'change'
    }
  ]
}
```

#### 3. 数据提交逻辑
```typescript
const handleSubmit = async () => {
  // 验证：如果选择指定用户，必须至少选择一个用户
  if (form.target_type === 1 && form.target_user_ids.length === 0) {
    ElMessage.warning('请至少选择一个用户')
    return
  }

  await formRef.value.validate()

  submitLoading.value = true
  try {
    const submitData = {
      title: form.title,
      content: form.content,
      target_type: form.target_type,
      // 只有选择指定用户时才提交target_user_ids
      target_user_ids: form.target_type === 1 ? form.target_user_ids : []
    }

    await adminApi.createMessage(submitData)
    ElMessage.success(
      form.target_type === 1
        ? `成功发送给 ${form.target_user_ids.length} 位用户`
        : '成功发送给全体用户'
    )
    dialogVisible.value = false
    fetchData()
  } catch (error: any) {
    console.error('发送消息失败:', error)
    ElMessage.error(error?.message || '发送失败')
  } finally {
    submitLoading.value = false
  }
}
```

#### 4. 加载用户列表
```typescript
const loadUserList = async () => {
  loadingUsers.value = true
  try {
    const res: any = await adminApi.getUsers({
      page: 1,
      size: 1000 // 获取所有用户用于选择
    })
    userList.value = res.list || []
  } catch (error) {
    console.error('加载用户列表失败:', error)
    ElMessage.error('加载用户列表失败')
  } finally {
    loadingUsers.value = false
  }
}
```

## 数据流程

### 1. 发送全体用户消息
1. 打开发送消息弹窗，默认选择"全体用户"
2. 填写标题和内容
3. 点击发送
4. 后端接收：`{ title, content, target_type: 0, target_user_ids: [] }`
5. 所有用户都能看到该消息

### 2. 发送给指定用户消息
1. 打开发送消息弹窗，选择"指定用户"
2. 显示用户选择器，加载用户列表
3. 搜索并选择一个或多个用户
4. 填写标题和内容
5. 点击发送
6. 后端接收：`{ title, content, target_type: 1, target_user_ids: [1, 2, 3] }`
7. 只有选中的用户能看到该消息

## 后端API

### GET /admin/users
获取用户列表（用于选择接收消息的用户）

**请求参数**：
- `page`: 页码（默认1）
- `size`: 每页数量（默认10）
- `username`: 用户名（可选，用于搜索）

**返回数据**：
```json
{
  "total": 100,
  "list": [
    {
      "id": 1,
      "username": "13800138000",
      "company_name": "测试公司",
      "contact_name": "张三",
      "contact_phone": "13800138000",
      "account_status": 1
    }
  ]
}
```

### POST /admin/messages
创建系统消息

**请求参数**：
```json
{
  "title": "消息标题",
  "content": "消息内容",
  "target_type": 0,  // 0: 全体用户, 1: 指定用户
  "target_user_ids": []  // 指定用户时为用户ID数组，否则为空数组
}
```

**返回数据**：
```json
{
  "id": 1,
  "title": "消息标题",
  "content": "消息内容",
  "target_type": 0,
  "target_user_ids": [],
  "created_by": 1,
  "created_at": "2026-03-19T10:00:00"
}
```

## 数据库结构

### system_messages 表
| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| title | String(100) | 消息标题 |
| content | Text | 消息内容 |
| target_type | Integer | 目标类型：0=全体用户，1=指定用户 |
| target_user_ids | JSON | 指定用户的ID数组 |
| is_read_by_all | Boolean | 是否全员已读 |
| created_by | Integer | 创建人ID（admins表） |
| created_at | DateTime | 创建时间 |

## 使用说明

1. **发送给全体用户**：
   - 选择"全体用户"
   - 填写标题和内容
   - 点击发送

2. **发送给指定用户**：
   - 选择"指定用户"
   - 从下拉框中选择一个或多个用户（支持搜索）
   - 填写标题和内容
   - 点击发送

3. **查看历史消息**：
   - 消息列表显示所有已发送的消息
   - 可以查看消息标题、内容、目标类型、发送时间
   - 支持删除消息

## 注意事项

1. 指定用户时必须至少选择一个用户
2. 用户选择器支持搜索，方便快速找到目标用户
3. 目标类型切换时会自动清空已选用户
4. 消息发送后不可编辑，只能删除重新发送
5. 用户列表数据缓存：每次打开弹窗时重新加载
