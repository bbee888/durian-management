from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Subscription
from app.schemas import UpdateMerchantRequest, ChangePasswordRequest, ResponseModel
from app.dependencies import get_current_user
from app.auth import verify_password, get_password_hash
from datetime import datetime

router = APIRouter(prefix="/api/merchant", tags=["商家管理"])

@router.get("/info", response_model=ResponseModel)
def get_merchant_info(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    subscription = db.query(Subscription).filter(
        Subscription.user_id == current_user.id,
        Subscription.status == 1,
        Subscription.end_time > datetime.now()
    ).order_by(Subscription.end_time.desc()).first()
    
    return ResponseModel(
        code=200,
        message="获取成功",
        data={
            "id": current_user.id,
            "merchant_name": current_user.company_name,
            "contact_name": current_user.contact_name,
            "phone": current_user.contact_phone,
            "address": current_user.company_address,
            "package_type": subscription.plan_code if subscription else None,
            "package_start": subscription.start_time.strftime("%Y-%m-%d %H:%M:%S") if subscription else None,
            "package_end": subscription.end_time.strftime("%Y-%m-%d %H:%M:%S") if subscription else None,
            "status": current_user.account_status
        }
    )

@router.post("/update", response_model=ResponseModel)
def update_merchant_info(
    request: UpdateMerchantRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if request.merchant_name:
        current_user.company_name = request.merchant_name
    if request.contact_name:
        current_user.contact_name = request.contact_name
    if request.address:
        current_user.company_address = request.address
    
    db.commit()
    
    return ResponseModel(
        code=200,
        message="修改成功",
        data=None
    )

@router.post("/change-pwd", response_model=ResponseModel)
def change_password(
    request: ChangePasswordRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if not verify_password(request.old_pwd, current_user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="旧密码错误"
        )
    
    current_user.password_hash = get_password_hash(request.new_pwd)
    db.commit()
    
    return ResponseModel(
        code=200,
        message="密码修改成功",
        data=None
    )
