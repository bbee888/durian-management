from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Subscription
from app.schemas import LoginRequest, RegisterRequest, ForgetPasswordRequest, ResponseModel
from app.auth import verify_password, get_password_hash, create_access_token
from app.redis_client import redis_client
from datetime import datetime, timedelta
import random

router = APIRouter(prefix="/api/public", tags=["公共模块"])

def generate_verification_code():
    return str(random.randint(100000, 999999))

@router.post("/login", response_model=ResponseModel)
def login(request: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.contact_phone == request.phone).first()
    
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
            "merchant_name": user.company_name,
            "contact_name": user.contact_name,
            "phone": user.contact_phone,
            "address": user.company_address,
            "package_type": subscription.plan_code if subscription else None,
            "package_start": subscription.start_time.strftime("%Y-%m-%d %H:%M:%S") if subscription else None,
            "package_end": subscription.end_time.strftime("%Y-%m-%d %H:%M:%S") if subscription else None,
            "status": user.account_status
        }
    )

@router.post("/register", response_model=ResponseModel)
def register(request: RegisterRequest, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.contact_phone == request.phone).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="该手机号已注册"
        )
    
    new_user = User(
        username=request.phone,
        password_hash=get_password_hash(request.password),
        company_name=request.merchant_name,
        contact_name=request.contact_name,
        contact_phone=request.phone,
        company_address=request.address,
        account_status=1
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return ResponseModel(
        code=200,
        message="注册成功，请登录",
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
