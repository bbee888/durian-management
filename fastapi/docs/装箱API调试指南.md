# 装箱API调试指南

## 问题描述
前端调用 `/api/packing/match` 接口后，后端没有回应。

## 已修复的问题

### 1. 文档字符串位置错误
**问题**: `packing_match` 方法中的 docstring 放在了参数提取之后，导致参数赋值被打断。

**修复前**:
```python
def packing_match(
    request: PackingMatchRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    batch_id = request.batch_id  # 赋值
    size_type = request.size_type  # 赋值
    """
    装箱匹配接口  # 文档字符串打断了执行流程
    ...
    """
```

**修复后**:
```python
def packing_match(
    request: PackingMatchRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    装箱匹配接口  # 文档字符串放在函数开头
    ...
    """
    batch_id = request.batch_id  # 赋值正常执行
    size_type = request.size_type
```

### 2. 添加日志记录
在关键步骤添加了详细的日志输出:
- 请求参数日志
- 批次查询结果日志
- 榴莲数量统计日志
- 算法计算过程日志
- 最终结果日志

### 3. 配置日志系统
在 `main.py` 中添加了全局日志配置:
```python
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
```

## 测试步骤

### 1. 确认FastAPI服务运行
```bash
cd d:/vue-project/durian/durian-management/fastapi
python -m uvicorn main:app --reload
```

### 2. 运行测试脚本
```bash
cd d:/vue-project/durian/durian-management/fastapi
python test_packing_api.py
```

### 3. 检查日志输出
FastAPI控制台应该显示类似以下日志:
```
2026-03-20 10:30:00 - uvicorn - INFO - Application startup complete.
2026-03-20 10:30:05 - app.routers.packing - INFO - 装箱匹配请求 - 用户ID: 1, 批次ID: 1, 果型: large
2026-03-20 10:30:05 - app.routers.packing - INFO - 找到可用榴莲数量: 20
2026-03-20 10:30:05 - app.routers.packing - INFO - 开始计算装箱组合 - 装箱ID: PK20260320103005
2026-03-20 10:30:05 - app.routers.packing - INFO - 计算完成 - 生成 3 箱，使用了 2 轮算法
2026-03-20 10:30:05 - app.routers.packing - INFO - 装箱匹配成功 - 总箱数: 3, 总榴莲数: 18
```

### 4. 前端调用
在浏览器控制台应该看到:
```
点击开始装箱按钮
选中的批次: 1
大小果类型: large
请求 URL: http://localhost:8000/api/packing/match
请求数据: {batch_id: 1, size_type: 'large'}
响应状态: 200
响应数据: {code: 200, message: '匹配成功，共生成 3 箱', data: {...}}
```

## 常见问题排查

### 1. 如果仍然没有响应
检查FastAPI是否还在运行，尝试重启服务。

### 2. 如果前端报404
确认:
- FastAPI正在 `http://localhost:8000` 运行
- 前端 `VITE_API_BASE_URL` 环境变量配置正确

### 3. 如果前端报401未授权
确认:
- 用户已登录
- `localStorage` 中有 `auth-token`
- Token没有过期

### 4. 如果报400 Bad Request
检查日志中的具体错误信息，可能的原因:
- 批次不存在或状态不是进行中
- 榴莲数量不足
- 果型参数错误

### 5. OPTIONS请求405错误
这是正常的CORS预检请求，可以忽略。

## API接口说明

### POST /api/packing/match

**请求头**:
```
Content-Type: application/json
Authorization: Bearer <token>
```

**请求体**:
```json
{
  "batch_id": 1,
  "size_type": "large"
}
```

**响应示例**:
```json
{
  "code": 200,
  "message": "匹配成功，共生成 3 箱",
  "data": {
    "packing_id": "PK20260320103005",
    "batch_no": "BATCH001",
    "size_type": "large",
    "box_count": 3,
    "total_durians": 18,
    "box_list": [
      {
        "box_id": "BOXPK2026032010300501",
        "durian_ids": ["D001", "D002", "D003", "D004", "D005", "D006"],
        "box_weight": 18.00,
        "success_led": 6,
        "fail_led": 0
      }
    ]
  }
}
```

## 相关文件
- `fastapi/main.py` - FastAPI主应用，包含路由配置和日志配置
- `fastapi/app/routers/packing.py` - 装箱相关API路由
- `fastapi/app/schemas.py` - 请求和响应的数据模型
- `fastapi/test_packing_api.py` - API测试脚本
- `manage-vue3/src/views/StartSorting.vue` - 前端装箱页面
