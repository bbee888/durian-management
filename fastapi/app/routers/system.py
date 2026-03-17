from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, OperationLog
from app.schemas import ResponseModel
from app.dependencies import get_current_user
from datetime import datetime

router = APIRouter(prefix="/api/system", tags=["系统日志"])

@router.get("/log", response_model=ResponseModel)
def get_system_log(
    page: int = 1,
    size: int = 20,
    operation: str = None,
    start_time: str = None,
    end_time: str = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(OperationLog).filter(OperationLog.user_id == current_user.id)
    
    if operation:
        query = query.filter(OperationLog.action == operation)
    
    if start_time:
        start_datetime = datetime.strptime(start_time, "%Y-%m-%d")
        query = query.filter(OperationLog.created_at >= start_datetime)
    
    if end_time:
        end_datetime = datetime.strptime(end_time, "%Y-%m-%d")
        query = query.filter(OperationLog.created_at <= end_datetime)
    
    total = query.count()
    logs = query.order_by(OperationLog.created_at.desc()).offset((page - 1) * size).limit(size).all()
    
    log_list = []
    for log in logs:
        log_list.append({
            "id": log.id,
            "operator": current_user.contact_name,
            "operation": log.action,
            "content": str(log.details) if log.details else "",
            "ip": "",
            "create_time": log.created_at.strftime("%Y-%m-%d %H:%M:%S")
        })
    
    return ResponseModel(
        code=200,
        message="查询成功",
        data={
            "total": total,
            "list": log_list
        }
    )
