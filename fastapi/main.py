from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from starlette.middleware.wsgi import WSGIMiddleware
import logging
import sys
import os
from app.routers import public, merchant, durian, packing, hardware, order, system, batch, admin, cost_accounting, weight_collection, admin_batch_api
from app.database import engine, Base, SessionLocal
from app.models import Admin, AdminRole
from app.auth import get_password_hash
from app.config import settings

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

def init_default_admin():
    """初始化默认管理员"""
    # 创建数据库表
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # 检查是否已有管理员
        admin_count = db.query(Admin).count()
        if admin_count == 0:
            # 创建默认角色
            default_role = AdminRole(
                name="超级管理员",
                code="super_admin",
                description="系统超级管理员，拥有所有权限",
                is_system=True
            )
            db.add(default_role)
            db.commit()
            db.refresh(default_role)
            
            # 创建默认管理员
            default_admin = Admin(
                username="admin",
                password_hash=get_password_hash("admin123"),
                real_name="系统管理员",
                email="admin@example.com",
                role_id=default_role.id,
                is_active=True
            )
            db.add(default_admin)
            db.commit()
            print("✅ 默认管理员已创建: admin / admin123")
        else:
            print(f"ℹ️ 已有 {admin_count} 个管理员，跳过创建")
    except Exception as e:
        print(f"⚠️ 初始化管理员时出错: {e}")
    finally:
        db.close()

app = FastAPI(
    title="榴莲分拣系统API",
    description="榴莲分拣管理系统后端接口",
    version="1.0.0"
)

# CORS中间件配置 - 必须在路由之前
app.add_middleware(    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000", "http://127.0.0.1:3000",
        "http://localhost:3001", "http://127.0.0.1:3001",
        "https://durian.nk36.com", "http://durian.nk36.com",
        "https://admin.nk36.com", "http://admin.nk36.com",
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["*"],
    max_age=600,
)

app.include_router(public.router, prefix="/api")
app.include_router(merchant.router, prefix="/api")
app.include_router(durian.router, prefix="/api")
app.include_router(packing.router, prefix="/api")
app.include_router(hardware.router, prefix="/api")
app.include_router(order.router, prefix="/api")
app.include_router(system.router, prefix="/api")
app.include_router(batch.router, prefix="/api")
app.include_router(admin.router, prefix="/api")
app.include_router(admin_batch_api.router, prefix="/api")
app.include_router(cost_accounting.router, prefix="/api")
app.include_router(weight_collection.router, prefix="/api")

# 确保上传目录存在
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

# 挂载静态文件目录用于访问上传的文件
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

@app.get("/")
def read_root():
    return {
        "message": "榴莲分拣系统API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

# 启动时初始化
# init_default_admin()
