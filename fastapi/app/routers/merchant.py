from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, func
from app.database import get_db
from app.models import User, Subscription, SubscriptionPlan, SystemMessage, UserMessageRead, SortingBatch, Durian, PackingGroup
from app.schemas import UpdateMerchantRequest, ChangePasswordRequest, ResponseModel
from app.dependencies import get_current_user
from app.auth import verify_password, get_password_hash
from datetime import datetime, timedelta
from typing import Optional, List

router = APIRouter(prefix="/merchant", tags=["商家管理"])

@router.get("/dashboard", response_model=ResponseModel)
def get_dashboard_stats(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """获取仪表盘统计数据"""
    # 获取当前日期范围(今天)
    today_start = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    today_end = today_start + timedelta(days=1)

    # 获取本月批次使用情况
    month_start = today_start.replace(day=1)
    month_batches = db.query(SortingBatch).filter(
        SortingBatch.user_id == current_user.id,
        SortingBatch.created_at >= month_start
    ).count()

    # 获取订阅信息
    subscription = db.query(Subscription).filter(
        Subscription.user_id == current_user.id,
        Subscription.status.in_([1, 3]),
        Subscription.end_time > datetime.now()
    ).first()

    max_batches_per_month = 0
    if subscription:
        plan = db.query(SubscriptionPlan).filter(SubscriptionPlan.id == subscription.plan_id).first()
        if plan:
            max_batches_per_month = subscription.override_max_batches or plan.max_batches_per_month

    # 今日统计
    today_batches_query = db.query(SortingBatch).filter(
        SortingBatch.user_id == current_user.id,
        SortingBatch.created_at >= today_start,
        SortingBatch.created_at < today_end
    )

    today_stats = {
        "total_batches": today_batches_query.count(),
        "total_durians": db.query(Durian).join(SortingBatch).filter(
            SortingBatch.user_id == current_user.id,
            SortingBatch.created_at >= today_start,
            SortingBatch.created_at < today_end
        ).count(),
        "in_progress_batches": today_batches_query.filter(SortingBatch.status == 1).count(),
        "completed_batches": today_batches_query.filter(SortingBatch.status == 2).count()
    }

    # 总体统计
    all_batches = db.query(SortingBatch).filter(SortingBatch.user_id == current_user.id)
    overall_stats = {
        "total_batches": all_batches.count(),
        "total_durians": db.query(Durian).join(SortingBatch).filter(
            SortingBatch.user_id == current_user.id
        ).count(),
        "total_boxes": db.query(PackingGroup).join(SortingBatch).filter(
            SortingBatch.user_id == current_user.id
        ).count()
    }

    # 最近批次(最近5个)
    recent_batches = db.query(SortingBatch).filter(
        SortingBatch.user_id == current_user.id
    ).order_by(SortingBatch.created_at.desc()).limit(5).all()

    recent_batches_list = [
        {
            "id": batch.id,
            "batch_no": batch.batch_no,
            "fruit_type": batch.fruit_type,
            "origin": batch.origin,
            "total_count": batch.total_count,
            "status": batch.status,
            "created_at": batch.created_at.strftime("%Y-%m-%d %H:%M:%S") if batch.created_at else None
        }
        for batch in recent_batches
    ]

    return ResponseModel(
        code=200,
        message="获取成功",
        data={
            "today_stats": today_stats,
            "overall_stats": overall_stats,
            "recent_batches": recent_batches_list,
            "subscription_usage": {
                "used_batches": month_batches,
                "max_batches": max_batches_per_month
            }
        }
    )

@router.get("/info", response_model=ResponseModel)
def get_merchant_info(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    subscription = db.query(Subscription).filter(
        Subscription.user_id == current_user.id,
        Subscription.status.in_([1, 3]),  # 1=有效, 3=试用
        Subscription.end_time > datetime.now()
    ).order_by(Subscription.end_time.desc()).first()
    
    max_batches_per_month = 0
    max_durians_per_batch = 0
    plan_name = "免费版"
    package_type = None
    package_start = None
    package_end = None
    
    if subscription:
        # 获取套餐详情
        plan = db.query(SubscriptionPlan).filter(SubscriptionPlan.id == subscription.plan_id).first()
        if plan:
            max_batches_per_month = subscription.override_max_batches or plan.max_batches_per_month
            max_durians_per_batch = plan.max_durians_per_batch
            plan_name = plan.name
        
        package_type = subscription.plan_code
        package_start = subscription.start_time.strftime("%Y-%m-%d %H:%M:%S")
        package_end = subscription.end_time.strftime("%Y-%m-%d %H:%M:%S")
    
    return ResponseModel(
        code=200,
        message="获取成功",
        data={
            "id": current_user.id,
            "username": current_user.username,
            "company_name": current_user.company_name,
            "contact_name": current_user.contact_name,
            "contact_phone": current_user.contact_phone,
            "company_address": current_user.company_address,
            "package_type": package_type,
            "package_name": plan_name,
            "package_start": package_start,
            "package_end": package_end,
            "max_batches_per_month": max_batches_per_month,
            "max_durians_per_batch": max_durians_per_batch,
            "status": current_user.account_status,
            "created_at": current_user.created_at.strftime("%Y-%m-%d %H:%M:%S") if current_user.created_at else None
        }
    )

@router.post("/update", response_model=ResponseModel)
def update_merchant_info(
    request: UpdateMerchantRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if request.company_name:
        current_user.company_name = request.company_name
    if request.contact_name:
        current_user.contact_name = request.contact_name
    if request.contact_phone:
        current_user.contact_phone = request.contact_phone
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


# ==================== 消息相关 ====================

@router.get("/messages")
def get_merchant_messages(
    page: int = 1,
    size: int = 10,
    only_unread: Optional[bool] = False,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取商户收到的系统消息列表"""
    # 筛选条件：全体用户 OR 指定用户包含当前用户
    condition = or_(
        SystemMessage.target_type == 0,  # 全体用户
        SystemMessage.target_user_ids.contains(current_user.id)  # 指定用户
    )

    # 查询该用户可见的消息
    query = db.query(SystemMessage).filter(condition)

    # 如果只查看未读消息
    if only_unread:
        # 获取用户已读的消息ID
        read_message_ids = db.query(UserMessageRead.message_id).filter(
            and_(
                UserMessageRead.user_id == current_user.id,
                UserMessageRead.is_read == True
            )
        ).all()
        read_message_ids = [msg_id[0] for msg_id in read_message_ids]

        # 只返回未读的消息(可见但未读的)
        if read_message_ids:
            query = query.filter(~SystemMessage.id.in_(read_message_ids))

    # 按创建时间倒序
    query = query.order_by(SystemMessage.created_at.desc())

    # 分页
    total = query.count()
    messages = query.offset((page - 1) * size).limit(size).all()

    # 获取消息列表及其阅读状态
    result = []
    for msg in messages:
        # 查询该消息的阅读记录
        read_record = db.query(UserMessageRead).filter(
            and_(
                UserMessageRead.user_id == current_user.id,
                UserMessageRead.message_id == msg.id
            )
        ).first()

        result.append({
            "id": msg.id,
            "title": msg.title,
            "content": msg.content,
            "target_type": msg.target_type,
            "created_at": msg.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "is_read": read_record.is_read if read_record else False,
            "read_at": read_record.read_at.strftime("%Y-%m-%d %H:%M:%S") if read_record and read_record.read_at else None
        })

    # 获取未读消息总数
    # 1. 获取用户可见的所有消息
    visible_messages = db.query(SystemMessage.id).filter(condition).all()
    visible_message_ids = [msg_id[0] for msg_id in visible_messages]

    # 2. 获取用户已读的消息ID
    read_message_ids = db.query(UserMessageRead.message_id).filter(
        and_(
            UserMessageRead.user_id == current_user.id,
            UserMessageRead.is_read == True
        )
    ).all()
    read_message_ids = [msg_id[0] for msg_id in read_message_ids]

    # 3. 未读消息 = 可见消息 - 已读消息
    unread_message_ids = set(visible_message_ids) - set(read_message_ids)
    unread_count = len(unread_message_ids)

    return {
        "total": total,
        "unread_count": unread_count,
        "list": result
    }


@router.get("/messages/{message_id}")
def get_merchant_message_detail(
    message_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取消息详情并标记为已读"""
    # 查询消息
    message = db.query(SystemMessage).filter(SystemMessage.id == message_id).first()
    if not message:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="消息不存在"
        )

    # 检查用户是否有权查看该消息
    if message.target_type == 1 and current_user.id not in (message.target_user_ids or []):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权查看该消息"
        )

    # 查询或创建阅读记录
    read_record = db.query(UserMessageRead).filter(
        and_(
            UserMessageRead.user_id == current_user.id,
            UserMessageRead.message_id == message_id
        )
    ).first()

    if not read_record:
        # 创建阅读记录
        read_record = UserMessageRead(
            user_id=current_user.id,
            message_id=message_id,
            is_read=True,
            read_at=datetime.now()
        )
        db.add(read_record)
        db.commit()
    elif not read_record.is_read:
        # 更新为已读
        read_record.is_read = True
        read_record.read_at = datetime.now()
        db.commit()

    return {
        "id": message.id,
        "title": message.title,
        "content": message.content,
        "target_type": message.target_type,
        "created_at": message.created_at.strftime("%Y-%m-%d %H:%M:%S"),
        "is_read": True,
        "read_at": read_record.read_at.strftime("%Y-%m-%d %H:%M:%S")
    }


@router.post("/messages/{message_id}/read")
def mark_message_as_read(
    message_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """标记消息为已读"""
    # 查询消息
    message = db.query(SystemMessage).filter(SystemMessage.id == message_id).first()
    if not message:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="消息不存在"
        )

    # 查询或创建阅读记录
    read_record = db.query(UserMessageRead).filter(
        and_(
            UserMessageRead.user_id == current_user.id,
            UserMessageRead.message_id == message_id
        )
    ).first()

    if not read_record:
        # 创建阅读记录
        read_record = UserMessageRead(
            user_id=current_user.id,
            message_id=message_id,
            is_read=True,
            read_at=datetime.now()
        )
        db.add(read_record)
        db.commit()
    elif not read_record.is_read:
        # 更新为已读
        read_record.is_read = True
        read_record.read_at = datetime.now()
        db.commit()

    return {"message": "已标记为已读"}


@router.post("/messages/mark-all-read")
def mark_all_messages_as_read(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """标记所有消息为已读"""
    # 获取该用户所有未读的阅读记录
    unread_records = db.query(UserMessageRead).filter(
        and_(
            UserMessageRead.user_id == current_user.id,
            UserMessageRead.is_read == False
        )
    ).all()

    for record in unread_records:
        record.is_read = True
        record.read_at = datetime.now()

    db.commit()

    return {"message": f"已标记 {len(unread_records)} 条消息为已读"}
