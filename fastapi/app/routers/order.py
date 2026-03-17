from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Order, Subscription
from app.schemas import OrderCreateRequest, OrderCancelRequest, ResponseModel
from app.dependencies import get_current_user
from datetime import datetime, timedelta
from decimal import Decimal
import uuid

router = APIRouter(prefix="/api/order", tags=["订单续费"])

PACKAGE_PRICES = {
    "basic": 299.00,
    "standard": 999.00,
    "premium": 1999.00
}

PACKAGE_CONFIG = {
    "basic": {
        "name": "基础版",
        "months": 1,
        "max_batches": 10,
        "max_durians": 50
    },
    "standard": {
        "name": "标准版",
        "months": 3,
        "max_batches": 50,
        "max_durians": 200
    },
    "premium": {
        "name": "高级版",
        "months": 12,
        "max_batches": 0,
        "max_durians": 0
    }
}

@router.post("/create", response_model=ResponseModel)
def create_order(
    request: OrderCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if request.package_type not in PACKAGE_PRICES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="无效的套餐类型"
        )
    
    amount = Decimal(str(PACKAGE_PRICES[request.package_type]))
    order_id = f"OD{datetime.now().strftime('%Y%m%d%H%M%S')}{str(uuid.uuid4())[:4].upper()}"
    
    expire_time = datetime.now() + timedelta(minutes=30)
    
    order = Order(
        order_id=order_id,
        user_id=current_user.id,
        package_type=request.package_type,
        amount=amount,
        status=0,
        expire_time=expire_time
    )
    
    db.add(order)
    db.commit()
    db.refresh(order)
    
    return ResponseModel(
        code=200,
        message="订单创建成功",
        data={
            "order_id": order_id,
            "amount": float(amount),
            "expire_time": expire_time.strftime("%Y-%m-%d %H:%M:%S")
        }
    )

@router.post("/pay-callback", response_model=ResponseModel)
def pay_callback(
    order_id: str,
    pay_amount: float,
    pay_status: str,
    pay_type: str = None,
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(Order.order_id == order_id).first()
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="订单不存在"
        )
    
    if order.status == 1:
        return ResponseModel(
            code=200,
            message="success",
            data=None
        )
    
    if pay_status != "success":
        order.status = 2
        db.commit()
        return ResponseModel(
            code=200,
            message="success",
            data=None
        )
    
    order.status = 1
    order.pay_type = pay_type
    order.pay_time = datetime.now()
    
    package_config = PACKAGE_CONFIG[order.package_type]
    
    existing_subscription = db.query(Subscription).filter(
        Subscription.user_id == order.user_id,
        Subscription.status == 1,
        Subscription.end_time > datetime.now()
    ).order_by(Subscription.end_time.desc()).first()
    
    start_time = datetime.now()
    if existing_subscription:
        start_time = existing_subscription.end_time
    
    end_time = start_time + timedelta(days=30 * package_config["months"])
    
    new_subscription = Subscription(
        user_id=order.user_id,
        plan_name=package_config["name"],
        plan_code=order.package_type,
        start_time=start_time,
        end_time=end_time,
        max_batches_per_month=package_config["max_batches"],
        max_durians_per_batch=package_config["max_durians"],
        status=1
    )
    
    db.add(new_subscription)
    db.commit()
    
    return ResponseModel(
        code=200,
        message="success",
        data=None
    )

@router.get("/list", response_model=ResponseModel)
def get_order_list(
    page: int = 1,
    size: int = 20,
    status: int = None,
    start_time: str = None,
    end_time: str = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(Order).filter(Order.user_id == current_user.id)
    
    if status is not None:
        query = query.filter(Order.status == status)
    
    if start_time:
        start_datetime = datetime.strptime(start_time, "%Y-%m-%d")
        query = query.filter(Order.created_at >= start_datetime)
    
    if end_time:
        end_datetime = datetime.strptime(end_time, "%Y-%m-%d")
        query = query.filter(Order.created_at <= end_datetime)
    
    total = query.count()
    orders = query.order_by(Order.created_at.desc()).offset((page - 1) * size).limit(size).all()
    
    order_list = []
    for order in orders:
        order_list.append({
            "id": order.order_id,
            "package_type": order.package_type,
            "amount": float(order.amount),
            "pay_type": order.pay_type,
            "status": order.status,
            "pay_time": order.pay_time.strftime("%Y-%m-%d %H:%M:%S") if order.pay_time else None
        })
    
    return ResponseModel(
        code=200,
        message="查询成功",
        data={
            "total": total,
            "list": order_list
        }
    )

@router.post("/cancel", response_model=ResponseModel)
def cancel_order(
    request: OrderCancelRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(
        Order.order_id == request.order_id,
        Order.user_id == current_user.id
    ).first()
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="订单不存在"
        )
    
    if order.status != 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="订单状态不允许取消"
        )
    
    order.status = 2
    db.commit()
    
    return ResponseModel(
        code=200,
        message="订单已取消",
        data=None
    )
