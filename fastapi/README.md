# 榴莲分拣系统后端 API

## 项目简介

榴莲分拣系统后端 API，基于 FastAPI 框架开发，提供用户管理、榴莲管理、装箱管理等功能。

## 目录结构

```
fastapi/
├── app/                 # 应用主目录
│   ├── routers/         # API 路由
│   ├── __init__.py
│   ├── auth.py          # 认证相关
│   ├── config.py        # 配置文件
│   ├── database.py      # 数据库连接
│   ├── dependencies.py  # 依赖注入
│   ├── models.py        # 数据库模型
│   ├── schemas.py       # 数据验证
│   └── redis_client.py  # Redis 客户端
├── docs/                # 文档目录
├── .env                 # 环境变量配置
├── durian_sorting_db.sql  # 数据库初始化脚本
├── main.py              # 应用入口
├── requirements.txt     # 依赖文件
└── start_server.py      # 启动脚本
```

## 环境要求

- Python 3.10+
- MySQL 5.7+
- Redis (可选，用于缓存)

## 安装步骤

1. 克隆项目到本地

2. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

3. 配置环境变量：
   - 复制 `.env.example` 文件为 `.env`
   - 修改 `.env` 文件中的配置项

4. 初始化数据库：
   - 执行 `durian_sorting_db.sql` 脚本创建数据库结构

## 启动命令

### 开发模式

```bash
python start_server.py
```

默认启动地址：`http://127.0.0.1:8000`

### 生产模式

```bash
# 设置环境变量
set DEBUG=False
set HOST=0.0.0.0
set PORT=8000

# 启动服务器
python start_server.py
```

## API 文档

启动服务器后，可以通过以下地址访问 API 文档：

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 主要功能

- **用户管理**：注册、登录、个人信息管理
- **榴莲管理**：添加、修改、删除、查询榴莲信息
- **批次管理**：创建批次、上传榴莲数据
- **装箱管理**：自动匹配装箱、手动调整、生成装箱单
- **硬件控制**：控制指示灯等硬件设备
- **订单管理**：订阅套餐、支付
- **系统管理**：消息通知、日志管理

## 数据库配置

在 `.env` 文件中配置数据库连接信息：

```
# 数据库连接信息
DATABASE_URL="mysql+pymysql://username:password@localhost:3306/durian_sorting_db"

# Redis 连接信息（可选）
REDIS_URL="redis://localhost:6379/0"

# JWT 密钥
SECRET_KEY="your-secret-key-here"
```

## 注意事项

1. 首次启动时，系统会自动创建默认管理员账户：
   - 用户名：admin
   - 密码：admin123

2. 开发模式下，服务器会自动热重载，方便开发调试

3. 生产环境部署时，建议设置 `DEBUG=False` 以提高性能和安全性

4. 定期备份数据库，防止数据丢失

## 故障排查

- **数据库连接失败**：检查 `.env` 文件中的数据库配置是否正确
- **启动失败**：检查端口是否被占用，尝试修改 `PORT` 环境变量
- **API 调用失败**：查看服务器日志，检查错误信息

## 联系方式

如有问题或建议，请联系系统管理员。
