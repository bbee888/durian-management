from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Subscription, SubscriptionPlan, SystemDict
from app.schemas import LoginRequest, RegisterRequest, ForgetPasswordRequest, ResponseModel
from app.auth import verify_password, get_password_hash, create_access_token
from app.redis_client import redis_client
from datetime import datetime, timedelta
from typing import Optional, List
import random

router = APIRouter(prefix="/public", tags=["公共模块"])

def generate_verification_code():
    return str(random.randint(100000, 999999))

@router.post("/login", response_model=ResponseModel)
def login(request: LoginRequest, db: Session = Depends(get_db)):
    if not request.phone and not request.username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="请输入手机号或用户名"
        )
    
    if request.phone:
        user = db.query(User).filter(User.contact_phone == request.phone).first()
    else:
        user = db.query(User).filter(User.username == request.username).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="账号或密码错误"
        )
    
    if not verify_password(request.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="账号或密码错误"
        )
    
    if user.account_status != 1:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="账号已被禁用"
        )
    
    access_token = create_access_token(data={"sub": user.id})
    
    subscription = db.query(Subscription).filter(
        Subscription.user_id == user.id,
        Subscription.status == 1,
        Subscription.end_time > datetime.now()
    ).order_by(Subscription.end_time.desc()).first()
    
    return ResponseModel(
        code=200,
        message="登录成功",
        data={
            "token": access_token,
            "user_id": user.id,
            "username": user.username,
            "company_name": user.company_name,
            "contact_name": user.contact_name,
            "contact_phone": user.contact_phone,
            "address": user.company_address,
            "package_type": subscription.plan_code if subscription else None,
            "package_start": subscription.start_time.strftime("%Y-%m-%d %H:%M:%S") if subscription else None,
            "package_end": subscription.end_time.strftime("%Y-%m-%d %H:%M:%S") if subscription else None,
            "status": user.account_status
        }
    )

@router.post("/register", response_model=ResponseModel)
def register(request: RegisterRequest, db: Session = Depends(get_db)):
    # 验证手机号格式
    phone_regex = r'^1[3-9]\d{9}$'
    import re
    if not re.match(phone_regex, request.phone):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="手机号格式不正确"
        )

    existing_user = db.query(User).filter(User.contact_phone == request.phone).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="该手机号已注册"
        )

    # 如果有验证码,验证验证码
    if request.verification_code:
        redis_key = f"verify_code:{request.phone}"
        stored_code = redis_client.get(redis_key)

        if not stored_code or stored_code != request.verification_code:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="验证码错误或已过期"
            )

        # 验证成功后删除验证码
        redis_client.delete(redis_key)

    new_user = User(
        username=request.username,
        password_hash=get_password_hash(request.password),
        company_name=request.company_name or request.username,  # 如果没有公司名,使用用户名
        contact_name=request.username,
        contact_phone=request.phone,
        account_status=1
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # 为新用户创建免费体验版订阅（plan_id=1）
    free_plan = db.query(SubscriptionPlan).filter(SubscriptionPlan.id == 1).first()
    if free_plan:
        # 体验版有效期为30天
        start_time = datetime.now()
        end_time = start_time + timedelta(days=30)
        
        subscription = Subscription(
            user_id=new_user.id,
            plan_id=free_plan.id,
            plan_code=free_plan.plan_code,
            start_time=start_time,
            end_time=end_time,
            status=3  # 3=试用
        )
        db.add(subscription)
        db.commit()

    return ResponseModel(
        code=200,
        message="注册成功,请登录",
        data=None
    )

@router.post("/forget-password", response_model=ResponseModel)
def forget_password(request: ForgetPasswordRequest, db: Session = Depends(get_db)):
    redis_key = f"verify_code:{request.phone}"
    stored_code = redis_client.get(redis_key)
    
    if not stored_code or stored_code != request.code:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="验证码错误或已过期"
        )
    
    user = db.query(User).filter(User.contact_phone == request.phone).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="用户不存在"
        )
    
    user.password_hash = get_password_hash(request.new_pwd)
    db.commit()
    
    redis_client.delete(redis_key)
    
    return ResponseModel(
        code=200,
        message="密码重置成功",
        data=None
    )

@router.get("/get-code", response_model=ResponseModel)
def get_code(phone: str):
    redis_key = f"verify_code:{phone}"

    if redis_client.exists(redis_key):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="验证码已发送，请稍后再试"
        )

    code = generate_verification_code()
    redis_client.set(redis_key, code, expire=300)

    print(f"验证码已发送至 {phone}: {code}")

    return ResponseModel(
        code=200,
        message="验证码已发送，有效期5分钟",
        data=None
    )


@router.get("/dicts", response_model=ResponseModel)
def get_dicts(type: Optional[str] = None, db: Session = Depends(get_db)):
    """获取数据字典(公开接口,无需认证)"""
    query = db.query(SystemDict).filter(SystemDict.is_active == True)
    if type:
        query = query.filter(SystemDict.type == type)

    dicts = query.order_by(SystemDict.type, SystemDict.sort_order).all()

    result = [
        {
            "id": d.id,
            "type": d.type,
            "code": d.code,
            "name": d.name,
            "sort_order": d.sort_order
        }
        for d in dicts
    ]

    return ResponseModel(
        code=200,
        message="获取成功",
        data=result
    )
