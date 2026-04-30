# 商户信息显示更新总结

## 更新内容

### 1. MainLayout.vue - 显示商户信息

#### 添加的功能：
- **加载用户信息**：从localStorage读取登录时保存的用户信息
- **显示商户名称**：在顶部导航栏显示联系人姓名和公司名称
- **动态头像**：使用手机号作为seed生成唯一的头像
- **退出登录功能**：清除localStorage中的token和用户信息

#### 实现细节：
```javascript
// 从localStorage读取用户信息
const userInfo = ref({
  merchant_name: '',  // 公司名称
  contact_name: '',   // 联系人姓名
  phone: ''           // 手机号
})

const loadUserInfo = () => {
  const userStr = localStorage.getItem('user-info')
  if (userStr) {
    try {
      userInfo.value = JSON.parse(userStr)
    } catch (e) {
      console.error('解析用户信息失败:', e)
    }
  }
}
```

#### 退出登录：
```javascript
const handleLogoutClick = async () => {
  localStorage.removeItem('auth-token')
  localStorage.removeItem('user-info')
  router.push('/login')
}
```

### 2. Profile.vue - 个人中心页面

#### 更新的功能：
- **API调用优化**：正确调用后端 `/merchant/info` 接口
- **数据映射**：将后端返回的数据映射到前端显示格式
- **localStorage同步**：加载用户信息后同步更新localStorage
- **表单字段调整**：调整编辑表单字段以匹配API参数

#### 数据映射关系：
| 后端字段 | 前端字段 | 说明 |
|---------|---------|------|
| merchant_name | company_name | 公司名称 |
| contact_name | contact_name | 联系人姓名 |
| phone | phone/username | 手机号 |
| address | company_address | 公司地址 |
| package_type | plan_name | 套餐类型 |
| package_end | end_time | 套餐到期时间 |

#### 编辑表单字段：
```javascript
const editForm = {
  merchant_name: '',  // 公司名称
  contact_name: '',   // 联系人姓名
  address: ''         // 公司地址
}
```

**注意**：手机号（contact_phone）不可修改

## 后端API

### GET /merchant/info
获取当前商户信息

**返回数据**：
```json
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "id": 1,
    "merchant_name": "测试公司",
    "contact_name": "张三",
    "phone": "13800138000",
    "address": "测试地址",
    "package_type": "basic",
    "package_start": "2026-01-01 00:00:00",
    "package_end": "2026-12-31 23:59:59",
    "status": 1
  }
}
```

### POST /merchant/update
更新商户信息

**请求参数**：
```json
{
  "merchant_name": "新公司名称",
  "contact_name": "新联系人",
  "address": "新地址"
}
```

## 数据流程

### 登录流程
1. 用户提交登录表单
2. 后端验证密码并返回token和用户信息
3. 前端保存到localStorage：
   - `auth-token`: JWT token
   - `user-info`: 用户基本信息（公司名称、联系人、手机号）

### 显示信息流程
1. MainLayout组件挂载时调用 `loadUserInfo()`
2. 从localStorage读取用户信息
3. 在顶部导航栏显示：
   - 联系人姓名
   - 公司名称
   - 动态头像（基于手机号生成）

### 个人中心流程
1. 页面加载时调用 `/merchant/info` API
2. 获取完整的用户信息（包括订阅信息）
3. 更新页面显示
4. 同步更新localStorage中的基本信息
5. 编辑保存时调用 `/merchant/update` API

## 测试账号
- 手机号: `13800138000`
- 密码: `123456`

## 注意事项
1. localStorage中的用户信息只包含基本信息，完整信息需要通过API获取
2. 手机号不可修改，必须通过其他方式（如联系管理员）更换
3. 退出登录时需要清除所有localStorage数据
4. 头像使用picsum.photos根据手机号生成，确保同一用户头像一致
