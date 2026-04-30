from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import or_, func
from typing import List, Optional
from datetime import datetime
from app.auth import verify_password, get_password_hash, create_access_token
import jwt
from app.database import get_db
from app.models import Admin, AdminRole, AdminPermission, RolePermission, SystemDict, SystemMessage, AdminOperationLog, User, SubscriptionPlan, Subscription, CostMain, CostGrade, CostExpense, WeightCollection, CollectVarietyDict, CollectGradeDict, CollectLicensePlateDict, SortingBatch, Durian, PackingGroup
from app.config import settings
from pydantic import BaseModel
from enum import Enum

router = APIRouter(prefix="/admin", tags=["admin"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/admin/login")

# ==================== Schemas ====================

from typing import Generic, TypeVar

T = TypeVar('T')

class PageResponse(BaseModel, Generic[T]):
    total: int
    list: list[T]


class AdminLogin(BaseModel):
    username: str
    password: str


class AdminCreate(BaseModel):
    username: str
    password: str
    real_name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    role_id: int = 1


class AdminUpdate(BaseModel):
    real_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    role_id: Optional[int] = None
    is_active: Optional[bool] = None


class AdminResponse(BaseModel):
    id: int
    username: str
    real_name: str
    email: Optional[str]
    phone: Optional[str]
    role_id: int
    is_active: bool
    last_login_at: Optional[datetime]
    created_at: datetime

    class Config:
        from_attributes = True


class RoleResponse(BaseModel):
    id: int
    name: str
    code: str
    description: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class PermissionResponse(BaseModel):
    id: int
    name: str
    code: str
    category: str
    created_at: datetime

    class Config:
        from_attributes = True


class DictCreate(BaseModel):
    type: str
    code: str
    name: str
    sort_order: int = 0


class DictUpdate(BaseModel):
    name: Optional[str] = None
    sort_order: Optional[int] = None
    is_active: Optional[bool] = None


class DictResponse(BaseModel):
    id: int
    type: str
    code: str
    name: str
    sort_order: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


# ==================== 套餐管理 Schemas ====================

class PlanCreate(BaseModel):
    plan_code: str
    name: str
    description: Optional[str] = None
    max_batches_per_month: int = 0
    max_durians_per_batch: int = 0
    features: Optional[dict] = None
    price: float = 0.0
    is_active: bool = True
    sort_order: int = 0


class PlanUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    max_batches_per_month: Optional[int] = None
    max_durians_per_batch: Optional[int] = None
    features: Optional[dict] = None
    price: Optional[float] = None
    is_active: Optional[bool] = None
    sort_order: Optional[int] = None


class PlanResponse(BaseModel):
    id: int
    plan_code: str
    name: str
    description: Optional[str]
    max_batches_per_month: int
    max_durians_per_batch: int
    features: Optional[dict]
    price: float
    is_active: bool
    sort_order: int
    created_at: datetime

    class Config:
        from_attributes = True


class MessageCreate(BaseModel):
    title: str
    content: str
    target_type: int = 0
    target_user_ids: Optional[List[int]] = None


class MessageResponse(BaseModel):
    id: int
    title: str
    content: str
    target_type: int
    target_user_ids: Optional[List[int]]
    is_read_by_all: bool
    created_by: int
    created_at: datetime

    class Config:
        from_attributes = True


class LogResponse(BaseModel):
    id: int
    admin_id: int
    admin_name: str
    action: str
    target_type: Optional[str]
    target_id: Optional[str]
    details: Optional[dict]
    ip_address: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class UserStatusUpdate(BaseModel):
    account_status: int


class UserUpdate(BaseModel):
    company_name: Optional[str] = None
    contact_name: Optional[str] = None
    contact_phone: Optional[str] = None
    company_address: Optional[str] = None
    password: Optional[str] = None


class UserSubscriptionUpdate(BaseModel):
    plan_id: int
    status: int = 1  # 1=有效, 0=过期, 2=取消, 3=试用
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None


# ==================== Dependencies ====================

def get_current_admin(db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)) -> Admin:
    """获取当前登录的管理员"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="无效的认证凭据",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # 解码 JWT token
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        admin_id = payload.get("sub")
        if admin_id is None:
            raise credentials_exception
        # sub 是字符串，转为整数
        admin_id = int(admin_id)
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token已过期")
    except jwt.InvalidTokenError as e:
        raise HTTPException(status_code=401, detail=f"无效的Token: {str(e)}")
    except ValueError:
        raise HTTPException(status_code=401, detail="用户ID格式错误")

    # 查询管理员
    admin = db.query(Admin).filter(Admin.id == admin_id).first()
    if admin is None:
        raise HTTPException(status_code=401, detail="管理员不存在")
    if not admin.is_active:
        raise HTTPException(status_code=403, detail="管理员账号已被禁用")
    return admin
        
    print(f"[DEBUG] Admin found: {admin.username}", file=sys.stderr)
    return admin


def check_permission(db: Session, admin: Admin, permission_code: str) -> bool:
    """检查管理员是否有指定权限"""
    if admin.role_id == 1:  # 超级管理员拥有所有权限
        return True

    # 查询角色权限
    perms = db.query(AdminPermission).join(
        RolePermission, RolePermission.permission_id == AdminPermission.id
    ).filter(RolePermission.role_id == admin.role_id).all()

    return any(p.code == permission_code for p in perms)


def log_operation(db: Session, admin: Admin, action: str, target_type: str = None, target_id: str = None, details: dict = None, ip_address: str = None):
    """记录管理员操作日志"""
    log = AdminOperationLog(
        admin_id=admin.id,
        admin_name=admin.real_name,
        action=action,
        target_type=target_type,
        target_id=target_id,
        details=details,
        ip_address=ip_address
    )
    db.add(log)
    db.commit()


# ==================== 登录接口 ====================

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    admin = db.query(Admin).filter(Admin.username == form_data.username).first()
    if not admin or not verify_password(form_data.password, admin.password_hash):
        raise HTTPException(status_code=401, detail="用户名或密码错误")

    if not admin.is_active:
        raise HTTPException(status_code=403, detail="账号已被禁用")

    # 更新最后登录时间
    admin.last_login_at = datetime.now()
    db.commit()

    # 生成 JWT token（使用统一的 create_access_token，包含过期时间）
    token = create_access_token(data={"sub": str(admin.id), "username": admin.username})

    return {
        "access_token": token,
        "token_type": "bearer",
        "admin": {
            "id": admin.id,
            "username": admin.username,
            "real_name": admin.real_name,
            "role_id": admin.role_id
        }
    }


@router.get("/me")
def get_current_admin_info(current_admin: Admin = Depends(get_current_admin)):
    return {
        "id": current_admin.id,
        "username": current_admin.username,
        "real_name": current_admin.real_name,
        "email": current_admin.email,
        "phone": current_admin.phone,
        "role_id": current_admin.role_id,
        "is_active": current_admin.is_active
    }


# ==================== 管理员管理 ====================

@router.get("/admins", response_model=List[AdminResponse])
def get_admins(db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "admin:manage"):
        raise HTTPException(status_code=403, detail="没有权限")
    return db.query(Admin).all()


@router.post("/admins", response_model=AdminResponse)
def create_admin(admin_data: AdminCreate, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "admin:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    # 检查用户名是否已存在
    if db.query(Admin).filter(Admin.username == admin_data.username).first():
        raise HTTPException(status_code=400, detail="用户名已存在")

    # 加密密码
    hashed_password = get_password_hash(admin_data.password)

    admin = Admin(
        username=admin_data.username,
        password_hash=hashed_password,
        real_name=admin_data.real_name,
        email=admin_data.email,
        phone=admin_data.phone,
        role_id=admin_data.role_id
    )
    db.add(admin)
    db.commit()
    db.refresh(admin)

    log_operation(db, current_admin, "创建管理员", "admin", str(admin.id), {"username": admin.username})
    return admin


@router.put("/admins/{admin_id}", response_model=AdminResponse)
def update_admin(admin_id: int, admin_data: AdminUpdate, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "admin:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    admin = db.query(Admin).filter(Admin.id == admin_id).first()
    if not admin:
        raise HTTPException(status_code=404, detail="管理员不存在")

    if admin_data.real_name is not None:
        admin.real_name = admin_data.real_name
    if admin_data.email is not None:
        admin.email = admin_data.email
    if admin_data.phone is not None:
        admin.phone = admin_data.phone
    if admin_data.role_id is not None:
        admin.role_id = admin_data.role_id
    if admin_data.is_active is not None:
        admin.is_active = admin_data.is_active

    db.commit()
    db.refresh(admin)

    log_operation(db, current_admin, "更新管理员", "admin", str(admin.id))
    return admin


@router.delete("/admins/{admin_id}")
def delete_admin(admin_id: int, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "admin:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    if admin_id == current_admin.id:
        raise HTTPException(status_code=400, detail="不能删除自己的账号")

    admin = db.query(Admin).filter(Admin.id == admin_id).first()
    if not admin:
        raise HTTPException(status_code=404, detail="管理员不存在")

    db.delete(admin)
    db.commit()

    log_operation(db, current_admin, "删除管理员", "admin", str(admin_id))
    return {"message": "删除成功"}


# ==================== 角色管理 ====================

@router.get("/roles", response_model=List[RoleResponse])
def get_roles(db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "admin:manage"):
        raise HTTPException(status_code=403, detail="没有权限")
    return db.query(AdminRole).all()


@router.get("/roles/{role_id}/permissions", response_model=List[PermissionResponse])
def get_role_permissions(role_id: int, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "admin:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    role = db.query(AdminRole).filter(AdminRole.id == role_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="角色不存在")

    return role.permissions


@router.put("/roles/{role_id}/permissions")
def update_role_permissions(role_id: int, permission_ids: List[int], db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "admin:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    role = db.query(AdminRole).filter(AdminRole.id == role_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="角色不存在")

    # 删除旧权限
    db.query(RolePermission).filter(RolePermission.role_id == role_id).delete()

    # 添加新权限
    for perm_id in permission_ids:
        rp = RolePermission(role_id=role_id, permission_id=perm_id)
        db.add(rp)

    db.commit()

    log_operation(db, current_admin, "更新角色权限", "role", str(role_id), {"permission_ids": permission_ids})
    return {"message": "权限更新成功"}


# ==================== 权限管理 ====================

@router.get("/permissions", response_model=List[PermissionResponse])
def get_permissions(db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "admin:manage"):
        raise HTTPException(status_code=403, detail="没有权限")
    return db.query(AdminPermission).all()


@router.get("/permissions/categories")
def get_permission_categories(db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "admin:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    perms = db.query(AdminPermission).all()
    categories = {}
    for p in perms:
        if p.category not in categories:
            categories[p.category] = []
        categories[p.category].append({"id": p.id, "name": p.name, "code": p.code})

    return categories


# ==================== 字典管理 ====================

@router.get("/dicts", response_model=List[DictResponse])
def get_dicts(type: Optional[str] = None, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "dict:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    query = db.query(SystemDict)
    if type:
        query = query.filter(SystemDict.type == type)
    return query.order_by(SystemDict.type, SystemDict.sort_order).all()


@router.get("/dicts/types")
def get_dict_types(db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "dict:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    dicts = db.query(SystemDict).all()
    types = list(set(d.type for d in dicts))
    return types


@router.post("/dicts", response_model=DictResponse)
def create_dict(dict_data: DictCreate, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "dict:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    # 检查类型和代码是否已存在
    existing = db.query(SystemDict).filter(
        SystemDict.type == dict_data.type,
        SystemDict.code == dict_data.code
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="字典类型和代码组合已存在")

    new_dict = SystemDict(
        type=dict_data.type,
        code=dict_data.code,
        name=dict_data.name,
        sort_order=dict_data.sort_order
    )
    db.add(new_dict)
    db.commit()
    db.refresh(new_dict)

    log_operation(db, current_admin, "创建字典", "dict", f"{dict_data.type}:{dict_data.code}")
    return new_dict


@router.put("/dicts/{dict_id}", response_model=DictResponse)
def update_dict(dict_id: int, dict_data: DictUpdate, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "dict:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    dict_obj = db.query(SystemDict).filter(SystemDict.id == dict_id).first()
    if not dict_obj:
        raise HTTPException(status_code=404, detail="字典不存在")

    if dict_data.name is not None:
        dict_obj.name = dict_data.name
    if dict_data.sort_order is not None:
        dict_obj.sort_order = dict_data.sort_order
    if dict_data.is_active is not None:
        dict_obj.is_active = dict_data.is_active

    db.commit()
    db.refresh(dict_obj)

    log_operation(db, current_admin, "更新字典", "dict", str(dict_id))
    return dict_obj


@router.delete("/dicts/{dict_id}")
def delete_dict(dict_id: int, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "dict:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    dict_obj = db.query(SystemDict).filter(SystemDict.id == dict_id).first()
    if not dict_obj:
        raise HTTPException(status_code=404, detail="字典不存在")

    db.delete(dict_obj)
    db.commit()

    log_operation(db, current_admin, "删除字典", "dict", str(dict_id))
    return {"message": "删除成功"}


# ==================== 套餐管理 ====================

@router.get("/plans", response_model=List[PlanResponse])
def get_plans(is_active: Optional[bool] = None, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "plan:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    query = db.query(SubscriptionPlan)
    if is_active is not None:
        query = query.filter(SubscriptionPlan.is_active == is_active)
    return query.order_by(SubscriptionPlan.sort_order, SubscriptionPlan.id).all()


@router.post("/plans", response_model=PlanResponse)
def create_plan(plan_data: PlanCreate, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "plan:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    # 检查 plan_code 是否已存在
    existing = db.query(SubscriptionPlan).filter(SubscriptionPlan.plan_code == plan_data.plan_code).first()
    if existing:
        raise HTTPException(status_code=400, detail="套餐代码已存在")

    new_plan = SubscriptionPlan(
        plan_code=plan_data.plan_code,
        name=plan_data.name,
        description=plan_data.description,
        max_batches_per_month=plan_data.max_batches_per_month,
        max_durians_per_batch=plan_data.max_durians_per_batch,
        features=plan_data.features,
        price=plan_data.price,
        is_active=plan_data.is_active,
        sort_order=plan_data.sort_order
    )
    db.add(new_plan)
    db.commit()
    db.refresh(new_plan)

    log_operation(db, current_admin, "创建套餐", "plan", plan_data.plan_code)
    return new_plan


@router.put("/plans/{plan_id}", response_model=PlanResponse)
def update_plan(plan_id: int, plan_data: PlanUpdate, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "plan:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    plan = db.query(SubscriptionPlan).filter(SubscriptionPlan.id == plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="套餐不存在")

    if plan_data.name is not None:
        plan.name = plan_data.name
    if plan_data.description is not None:
        plan.description = plan_data.description
    if plan_data.max_batches_per_month is not None:
        plan.max_batches_per_month = plan_data.max_batches_per_month
    if plan_data.max_durians_per_batch is not None:
        plan.max_durians_per_batch = plan_data.max_durians_per_batch
    if plan_data.features is not None:
        plan.features = plan_data.features
    if plan_data.price is not None:
        plan.price = plan_data.price
    if plan_data.is_active is not None:
        plan.is_active = plan_data.is_active
    if plan_data.sort_order is not None:
        plan.sort_order = plan_data.sort_order

    db.commit()
    db.refresh(plan)

    log_operation(db, current_admin, "更新套餐", "plan", str(plan_id))
    return plan


@router.delete("/plans/{plan_id}")
def delete_plan(plan_id: int, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "plan:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    plan = db.query(SubscriptionPlan).filter(SubscriptionPlan.id == plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="套餐不存在")

    db.delete(plan)
    db.commit()

    log_operation(db, current_admin, "删除套餐", "plan", str(plan_id))
    return {"message": "删除成功"}


# ==================== 用户管理 ====================

@router.get("/users")
def get_users(page: int = 1, size: int = 10, username: Optional[str] = None, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "user:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    query = db.query(User)
    if username:
        query = query.filter(User.username.contains(username))

    total = query.count()
    users = query.offset((page - 1) * size).limit(size).all()

    result = []
    for u in users:
        # 获取用户当前的套餐订阅
        subscription = db.query(Subscription).filter(
            Subscription.user_id == u.id
        ).order_by(Subscription.created_at.desc()).first()
        
        user_data = {
            "id": u.id,
            "username": u.username,
            "company_name": u.company_name,
            "contact_name": u.contact_name,
            "contact_phone": u.contact_phone,
            "company_address": u.company_address,
            "account_status": u.account_status,
            "created_at": u.created_at,
            "subscription": {
                "id": subscription.id,
                "plan_id": subscription.plan_id,
                "plan_code": subscription.plan_code,
                "start_time": subscription.start_time,
                "end_time": subscription.end_time,
                "status": subscription.status
            } if subscription else None
        }
        result.append(user_data)

    return {
        "total": total,
        "list": result
    }


@router.put("/users/{user_id}/status")
def update_user_status(user_id: int, status_data: UserStatusUpdate, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "user:toggle_status"):
        raise HTTPException(status_code=403, detail="没有权限")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")

    old_status = user.account_status
    user.account_status = status_data.account_status
    db.commit()

    log_operation(db, current_admin, "更新用户状态", "user", str(user_id), {"old_status": old_status, "new_status": status_data.account_status})
    return {"message": "状态更新成功"}


@router.put("/users/{user_id}")
def update_user(user_id: int, user_data: UserUpdate, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    """更新用户信息"""
    if not check_permission(db, current_admin, "user:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")

    # 更新用户信息
    if user_data.company_name is not None:
        user.company_name = user_data.company_name
    if user_data.contact_name is not None:
        user.contact_name = user_data.contact_name
    if user_data.contact_phone is not None:
        user.contact_phone = user_data.contact_phone
    if user_data.company_address is not None:
        user.company_address = user_data.company_address
    if user_data.password:
        user.password_hash = get_password_hash(user_data.password)

    db.commit()

    log_operation(db, current_admin, "更新用户信息", "user", str(user_id), user_data.dict(exclude_unset=True))
    return {"message": "用户信息更新成功"}


@router.put("/users/{user_id}/subscription")
def update_user_subscription(user_id: int, sub_data: UserSubscriptionUpdate, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    """更新用户套餐订阅"""
    if not check_permission(db, current_admin, "user:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")

    # 验证套餐是否存在
    plan = db.query(SubscriptionPlan).filter(SubscriptionPlan.id == sub_data.plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="套餐不存在")

    # 查找用户当前的订阅
    subscription = db.query(Subscription).filter(
        Subscription.user_id == user_id
    ).order_by(Subscription.created_at.desc()).first()

    now = datetime.now()
    start_time = sub_data.start_time or now
    end_time = sub_data.end_time or (now + timedelta(days=30))

    if subscription:
        # 更新现有订阅
        subscription.plan_id = sub_data.plan_id
        subscription.plan_code = plan.plan_code
        subscription.start_time = start_time
        subscription.end_time = end_time
        subscription.status = sub_data.status
    else:
        # 创建新订阅
        subscription = Subscription(
            user_id=user_id,
            plan_id=sub_data.plan_id,
            plan_code=plan.plan_code,
            start_time=start_time,
            end_time=end_time,
            status=sub_data.status
        )
        db.add(subscription)

    db.commit()

    log_operation(db, current_admin, "更新用户套餐", "user_subscription", str(user_id), {
        "plan_id": sub_data.plan_id,
        "plan_code": plan.plan_code,
        "status": sub_data.status,
        "start_time": start_time.isoformat(),
        "end_time": end_time.isoformat()
    })
    return {"message": "用户套餐更新成功"}


# ==================== 系统消息 ====================

@router.get("/messages")
def get_messages(page: int = 1, size: int = 10, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "message:send"):
        raise HTTPException(status_code=403, detail="没有权限")

    query = db.query(SystemMessage).order_by(SystemMessage.created_at.desc())
    total = query.count()
    messages = query.offset((page - 1) * size).limit(size).all()

    return {
        "total": total,
        "list": messages
    }


@router.post("/messages", response_model=MessageResponse)
def create_message(msg_data: MessageCreate, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "message:send"):
        raise HTTPException(status_code=403, detail="没有权限")

    message = SystemMessage(
        title=msg_data.title,
        content=msg_data.content,
        target_type=msg_data.target_type,
        target_user_ids=msg_data.target_user_ids,
        created_by=current_admin.id
    )
    db.add(message)
    db.commit()
    db.refresh(message)

    log_operation(db, current_admin, "发送系统消息", "message", str(message.id))
    return message


@router.delete("/messages/{message_id}")
def delete_message(message_id: int, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "message:send"):
        raise HTTPException(status_code=403, detail="没有权限")

    message = db.query(SystemMessage).filter(SystemMessage.id == message_id).first()
    if not message:
        raise HTTPException(status_code=404, detail="消息不存在")

    db.delete(message)
    db.commit()

    log_operation(db, current_admin, "删除系统消息", "message", str(message_id))
    return {"message": "删除成功"}


# ==================== 操作日志 ====================

@router.get("/logs")
def get_logs(page: int = 1, size: int = 20, action: Optional[str] = None, admin_id: Optional[int] = None, db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    if not check_permission(db, current_admin, "log:view"):
        raise HTTPException(status_code=403, detail="没有权限")

    query = db.query(AdminOperationLog)
    if action:
        query = query.filter(AdminOperationLog.action.contains(action))
    if admin_id:
        query = query.filter(AdminOperationLog.admin_id == admin_id)

    total = query.count()
    logs = query.order_by(AdminOperationLog.created_at.desc()).offset((page - 1) * size).limit(size).all()

    return {
        "total": total,
        "list": logs
    }


# ==================== 统计接口 ====================

@router.get("/stats")
def get_stats(db: Session = Depends(get_db), current_admin: Admin = Depends(get_current_admin)):
    """获取仪表盘统计数据"""
    if not check_permission(db, current_admin, "dashboard:view"):
        raise HTTPException(status_code=403, detail="没有权限")

    user_count = db.query(User).count()
    batch_count = db.query(User).count()  # 这里可以用实际的批次表
    active_users = db.query(User).filter(User.account_status == 1).count()
    today_users = db.query(User).filter(
        User.created_at >= datetime.now().replace(hour=0, minute=0, second=0)
    ).count()

    return {
        "user_count": user_count,
        "batch_count": batch_count,
        "active_users": active_users,
        "today_users": today_users
    }


# ==================== 成本核算管理接口 ====================

class CostGradeAdminResponse(BaseModel):
    id: int
    main_id: int
    grade_name: str
    pieces: int
    single_weight_kg: float
    buy_price_thb: float
    total_weight_kg: float
    total_buy_price_thb: float
    factory_unit_cost_cny: float
    factory_unit_price_cny: float
    domestic_actual_weight_kg: float
    actual_unit_price_cny: float

    class Config:
        from_attributes = True


class CostExpenseAdminResponse(BaseModel):
    id: int
    main_id: int
    expense_type: int
    expense_name: str
    unit_price_thb: float
    quantity: int
    amount_thb: float
    amount_cny: float
    remark: Optional[str]

    class Config:
        from_attributes = True


class CostMainAdminResponse(BaseModel):
    id: int
    user_id: int
    cost_name: Optional[str]
    exchange_rate: float
    total_pieces: int
    total_weight_kg: float
    thai_expense_total_thb: float
    thai_expense_total_cny: float
    china_expense_total_cny: float
    total_cost_cny: float
    cost_per_kg_cny: float
    status: int
    create_at: Optional[str]
    user: Optional[dict] = None
    grades: List[CostGradeAdminResponse] = []
    expenses: List[CostExpenseAdminResponse] = []

    class Config:
        from_attributes = True


@router.get("/cost-accounting")
def get_cost_accounting_list(
    page: int = 1,
    size: int = 20,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    keyword: Optional[str] = None,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """获取所有用户的成本核算列表（管理员接口）"""
    if not check_permission(db, current_admin, "user:view"):
        raise HTTPException(status_code=403, detail="没有权限")

    query = db.query(CostMain)

    # 如果有关键词筛选，先获取匹配的用户ID列表
    user_ids = None
    if keyword:
        user_ids = [u.id for u in db.query(User).filter(
            or_(
                User.username.ilike(f"%{keyword}%"),
                User.company_name.ilike(f"%{keyword}%")
            )
        ).all()]
        if not user_ids:
            # 没有匹配的用户，直接返回空
            return {"code": 200, "data": [], "total": 0}
        query = query.filter(CostMain.user_id.in_(user_ids))

    if start_date:
        query = query.filter(CostMain.create_at >= start_date)
    if end_date:
        query = query.filter(CostMain.create_at <= f"{end_date} 23:59:59")

    total = query.count()
    cost_list = query.order_by(CostMain.create_at.desc()).offset((page - 1) * size).limit(size).all()

    result = []
    for cost in cost_list:
        # 获取关联的用户信息
        user = db.query(User).filter(User.id == cost.user_id).first()
        user_data = None
        if user:
            user_data = {
                "id": user.id,
                "username": user.username,
                "company_name": user.company_name
            }

        result.append(CostMainAdminResponse(
            id=cost.id,
            user_id=cost.user_id,
            cost_name=cost.cost_name,
            exchange_rate=float(cost.exchange_rate) if cost.exchange_rate else 4.48,
            total_pieces=cost.total_pieces or 0,
            total_weight_kg=float(cost.total_weight_kg) if cost.total_weight_kg else 0,
            thai_expense_total_thb=float(cost.thai_expense_total_thb) if cost.thai_expense_total_thb else 0,
            thai_expense_total_cny=float(cost.thai_expense_total_cny) if cost.thai_expense_total_cny else 0,
            china_expense_total_cny=float(cost.china_expense_total_cny) if cost.china_expense_total_cny else 0,
            total_cost_cny=float(cost.total_cost_cny) if cost.total_cost_cny else 0,
            cost_per_kg_cny=float(cost.cost_per_kg_cny) if cost.cost_per_kg_cny else 0,
            status=cost.status or 0,
            create_at=cost.create_at.strftime("%Y-%m-%d %H:%M:%S") if cost.create_at else None,
            user=user_data,
            grades=[CostGradeAdminResponse(
                id=g.id,
                main_id=g.main_id,
                grade_name=g.grade_name,
                pieces=g.pieces or 0,
                single_weight_kg=float(g.single_weight_kg) if g.single_weight_kg else 0,
                buy_price_thb=float(g.buy_price_thb) if g.buy_price_thb else 0,
                total_weight_kg=float(g.total_weight_kg) if g.total_weight_kg else 0,
                total_buy_price_thb=float(g.total_buy_price_thb) if g.total_buy_price_thb else 0,
                factory_unit_cost_cny=float(g.factory_unit_cost_cny) if g.factory_unit_cost_cny else 0,
                factory_unit_price_cny=float(g.factory_unit_price_cny) if g.factory_unit_price_cny else 0,
                domestic_actual_weight_kg=float(g.domestic_actual_weight_kg) if g.domestic_actual_weight_kg else 0,
                actual_unit_price_cny=float(g.actual_unit_price_cny) if g.actual_unit_price_cny else 0
            ) for g in cost.grades],
            expenses=[CostExpenseAdminResponse(
                id=e.id,
                main_id=e.main_id,
                expense_type=e.expense_type,
                expense_name=e.expense_name,
                unit_price_thb=float(e.unit_price_thb) if e.unit_price_thb else 0,
                quantity=e.quantity or 0,
                amount_thb=float(e.amount_thb) if e.amount_thb else 0,
                amount_cny=float(e.amount_cny) if e.amount_cny else 0,
                remark=e.remark
            ) for e in cost.expenses]
        ))

    return {
        "code": 200,
        "data": result,
        "total": total,
        "message": "success"
    }


@router.get("/cost-accounting/{cost_id}")
def get_cost_accounting_detail(
    cost_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """获取成本核算详情（管理员接口）"""
    if not check_permission(db, current_admin, "user:view"):
        raise HTTPException(status_code=403, detail="没有权限")

    cost = db.query(CostMain).filter(CostMain.id == cost_id).first()
    if not cost:
        raise HTTPException(status_code=404, detail="成本核算记录不存在")

    # 获取关联的用户信息
    user = db.query(User).filter(User.id == cost.user_id).first()
    user_data = None
    if user:
        user_data = {
            "id": user.id,
            "username": user.username,
            "company_name": user.company_name
        }

    return {
        "code": 200,
        "data": CostMainAdminResponse(
            id=cost.id,
            user_id=cost.user_id,
            cost_name=cost.cost_name,
            exchange_rate=float(cost.exchange_rate) if cost.exchange_rate else 4.48,
            total_pieces=cost.total_pieces or 0,
            total_weight_kg=float(cost.total_weight_kg) if cost.total_weight_kg else 0,
            thai_expense_total_thb=float(cost.thai_expense_total_thb) if cost.thai_expense_total_thb else 0,
            thai_expense_total_cny=float(cost.thai_expense_total_cny) if cost.thai_expense_total_cny else 0,
            china_expense_total_cny=float(cost.china_expense_total_cny) if cost.china_expense_total_cny else 0,
            total_cost_cny=float(cost.total_cost_cny) if cost.total_cost_cny else 0,
            cost_per_kg_cny=float(cost.cost_per_kg_cny) if cost.cost_per_kg_cny else 0,
            status=cost.status or 0,
            create_at=cost.create_at.strftime("%Y-%m-%d %H:%M:%S") if cost.create_at else None,
            user=user_data,
            grades=[CostGradeAdminResponse(
                id=g.id,
                main_id=g.main_id,
                grade_name=g.grade_name,
                pieces=g.pieces or 0,
                single_weight_kg=float(g.single_weight_kg) if g.single_weight_kg else 0,
                buy_price_thb=float(g.buy_price_thb) if g.buy_price_thb else 0,
                total_weight_kg=float(g.total_weight_kg) if g.total_weight_kg else 0,
                total_buy_price_thb=float(g.total_buy_price_thb) if g.total_buy_price_thb else 0,
                factory_unit_cost_cny=float(g.factory_unit_cost_cny) if g.factory_unit_cost_cny else 0,
                factory_unit_price_cny=float(g.factory_unit_price_cny) if g.factory_unit_price_cny else 0,
                domestic_actual_weight_kg=float(g.domestic_actual_weight_kg) if g.domestic_actual_weight_kg else 0,
                actual_unit_price_cny=float(g.actual_unit_price_cny) if g.actual_unit_price_cny else 0
            ) for g in cost.grades],
            expenses=[CostExpenseAdminResponse(
                id=e.id,
                main_id=e.main_id,
                expense_type=e.expense_type,
                expense_name=e.expense_name,
                unit_price_thb=float(e.unit_price_thb) if e.unit_price_thb else 0,
                quantity=e.quantity or 0,
                amount_thb=float(e.amount_thb) if e.amount_thb else 0,
                amount_cny=float(e.amount_cny) if e.amount_cny else 0,
                remark=e.remark
            ) for e in cost.expenses]
        ),
        "message": "success"
    }


@router.delete("/cost-accounting/{cost_id}")
def delete_cost_accounting(
    cost_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """删除成本核算记录（管理员接口）"""
    if not check_permission(db, current_admin, "user:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    cost = db.query(CostMain).filter(CostMain.id == cost_id).first()
    if not cost:
        raise HTTPException(status_code=404, detail="成本核算记录不存在")

    db.delete(cost)
    db.commit()

    log_operation(db, current_admin, "删除成本核算", "cost_accounting", str(cost_id))

    return {
        "code": 200,
        "message": "删除成功"
    }


# ==================== 榴莲重量采集管理接口 ====================

class WeightRecordAdminResponse(BaseModel):
    id: int
    user_id: int
    receive_date: Optional[str]
    license_plate: str
    variety_id: int
    variety_name: Optional[str] = None
    grade_id: int
    grade_name: Optional[str] = None
    total_weight: float
    photo_url: Optional[str]
    create_time: Optional[str]
    user: Optional[dict] = None

    class Config:
        from_attributes = True


@router.get("/weight-collection")
def get_weight_collection_list(
    page: int = 1,
    size: int = 20,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    user_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """获取所有用户的重量采集记录（管理员接口）"""
    if not check_permission(db, current_admin, "user:view"):
        raise HTTPException(status_code=403, detail="没有权限")

    query = db.query(WeightCollection)

    if start_date:
        query = query.filter(WeightCollection.receive_date >= start_date)
    if end_date:
        query = query.filter(WeightCollection.receive_date <= f"{end_date} 23:59:59")
    if user_id:
        query = query.filter(WeightCollection.user_id == user_id)

    total = query.count()
    records = query.order_by(WeightCollection.receive_date.desc()).offset((page - 1) * size).limit(size).all()

    # 获取品种和等级名称映射
    variety_map = {v.id: v.variety_name for v in db.query(CollectVarietyDict).all()}
    grade_map = {g.id: g.grade_name for g in db.query(CollectGradeDict).all()}

    # 获取用户信息
    user_ids = set(r.user_id for r in records)
    users = {u.id: {"id": u.id, "username": u.username, "company_name": u.company_name}
             for u in db.query(User).filter(User.id.in_(user_ids)).all()}

    result = []
    for r in records:
        user_info = users.get(r.user_id)
        result.append({
            "id": r.id,
            "user_id": r.user_id,
            "receive_date": r.receive_date.strftime("%Y-%m-%d") if r.receive_date else None,
            "license_plate": r.license_plate,
            "variety_id": r.variety_id,
            "variety_name": variety_map.get(r.variety_id),
            "grade_id": r.grade_id,
            "grade_name": grade_map.get(r.grade_id),
            "total_weight": float(r.total_weight) if r.total_weight else 0,
            "photo_url": r.photo_url,
            "create_time": r.create_time.strftime("%Y-%m-%d %H:%M:%S") if r.create_time else None,
            "user": user_info
        })

    return {
        "code": 200,
        "data": result,
        "total": total,
        "page": page,
        "size": size
    }


@router.get("/weight-collection/{record_id}")
def get_weight_collection_detail(
    record_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """获取重量采集详情（管理员接口）"""
    if not check_permission(db, current_admin, "user:view"):
        raise HTTPException(status_code=403, detail="没有权限")

    record = db.query(WeightCollection).filter(WeightCollection.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")

    variety_map = {v.id: v.variety_name for v in db.query(CollectVarietyDict).all()}
    grade_map = {g.id: g.grade_name for g in db.query(CollectGradeDict).all()}
    user = db.query(User).filter(User.id == record.user_id).first()

    return {
        "code": 200,
        "data": {
            "id": record.id,
            "user_id": record.user_id,
            "receive_date": record.receive_date.strftime("%Y-%m-%d") if record.receive_date else None,
            "license_plate": record.license_plate,
            "variety_id": record.variety_id,
            "variety_name": variety_map.get(record.variety_id),
            "grade_id": record.grade_id,
            "grade_name": grade_map.get(record.grade_id),
            "total_weight": float(record.total_weight) if record.total_weight else 0,
            "photo_url": record.photo_url,
            "create_time": record.create_time.strftime("%Y-%m-%d %H:%M:%S") if record.create_time else None,
            "user": {"id": user.id, "username": user.username, "company_name": user.company_name} if user else None
        },
        "message": "success"
    }


@router.delete("/weight-collection/{record_id}")
def delete_weight_collection(
    record_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """删除重量采集记录（管理员接口）"""
    if not check_permission(db, current_admin, "user:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    record = db.query(WeightCollection).filter(WeightCollection.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")

    db.delete(record)
    db.commit()

    log_operation(db, current_admin, "删除重量采集", "weight_collection", str(record_id))

    return {
        "code": 200,
        "message": "删除成功"
    }
