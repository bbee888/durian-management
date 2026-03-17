from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Durian, HardwareLog, HardwareDevice
from app.schemas import HardwareControlRequest, ResponseModel
from app.dependencies import get_current_user
from datetime import datetime

router = APIRouter(prefix="/api/hardware", tags=["硬件控制"])

@router.post("/control-led", response_model=ResponseModel)
def control_led(
    request: HardwareControlRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    durian = db.query(Durian).filter(Durian.serial_no == request.durian_id).first()
    
    if not durian:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="榴莲不存在"
        )
    
    batch = db.query(Durian).join(SortingBatch).filter(
        Durian.id == durian.id
    ).first()
    
    if batch and batch.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权限操作"
        )
    
    device = db.query(HardwareDevice).filter(
        HardwareDevice.slot_range_start <= durian.current_slot_code,
        HardwareDevice.slot_range_end >= durian.current_slot_code
    ).first()
    
    led_ip = device.device_id if device else None
    led_port = durian.current_slot_code
    
    operation = "on" if request.status == 1 else "off"
    
    log = HardwareLog(
        durian_id=request.durian_id,
        led_ip=led_ip,
        led_port=led_port,
        operation=operation,
        status=1
    )
    db.add(log)
    db.commit()
    
    return ResponseModel(
        code=200,
        message="操作成功",
        data=None
    )

@router.get("/log", response_model=ResponseModel)
def get_hardware_log(
    page: int = 1,
    size: int = 20,
    durian_id: str = None,
    operation: str = None,
    status: int = None,
    start_time: str = None,
    end_time: str = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(HardwareLog)
    
    if durian_id:
        query = query.filter(HardwareLog.durian_id == durian_id)
    
    if operation:
        query = query.filter(HardwareLog.operation == operation)
    
    if status is not None:
        query = query.filter(HardwareLog.status == status)
    
    if start_time:
        start_datetime = datetime.strptime(start_time, "%Y-%m-%d")
        query = query.filter(HardwareLog.create_time >= start_datetime)
    
    if end_time:
        end_datetime = datetime.strptime(end_time, "%Y-%m-%d")
        query = query.filter(HardwareLog.create_time <= end_datetime)
    
    total = query.count()
    logs = query.order_by(HardwareLog.create_time.desc()).offset((page - 1) * size).limit(size).all()
    
    log_list = []
    for log in logs:
        log_list.append({
            "id": log.id,
            "durian_id": log.durian_id,
            "led_ip": log.led_ip,
            "led_port": log.led_port,
            "operation": log.operation,
            "status": log.status,
            "create_time": log.create_time.strftime("%Y-%m-%d %H:%M:%S")
        })
    
    return ResponseModel(
        code=200,
        message="查询成功",
        data={
            "total": total,
            "list": log_list
        }
    )
