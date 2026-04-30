from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, func
from app.database import get_db
from app.models import Durian, SortingBatch, User
from app.schemas import DurianAddRequest, DurianUpdateRequest, DurianDeleteRequest, ResponseModel, DurianListResponse, BatchUploadResponse
from app.dependencies import get_current_user
from datetime import datetime
from typing import Optional
from decimal import Decimal
import pandas as pd
from io import BytesIO
import uuid

router = APIRouter(prefix="/durian", tags=["榴莲数据"])

@router.post("/add", response_model=ResponseModel)
def add_durian(
    request: DurianAddRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    existing_durian = db.query(Durian).filter(Durian.serial_no == request.id).first()
    if existing_durian:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="榴莲编号已存在"
        )
    
    batch = db.query(SortingBatch).filter(
        SortingBatch.user_id == 1,
        SortingBatch.status == 1
    ).first()
    
    if not batch:
        batch_no = f"BAT-{datetime.now().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8].upper()}"
        batch = SortingBatch(
            user_id=1,
            batch_no=batch_no,
            status=1
        )
        db.add(batch)
        db.commit()
        db.refresh(batch)
    
    new_durian = Durian(
        batch_id=batch.id,
        user_id=current_user.id,
        serial_no=request.id,
        weight=request.weight,
        current_slot_code=f"{request.led_port}" if request.led_port else None,
        status=1,
        is_locked=False
    )
    
    db.add(new_durian)
    batch.total_count += 1
    db.commit()
    
    return ResponseModel(
        code=200,
        message="录入成功",
        data=None
    )

@router.post("/batch-upload", response_model=ResponseModel)
async def batch_upload(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        contents = await file.read()
        df = pd.read_excel(BytesIO(contents))
        
        required_columns = ['榴莲编号', '重量', '等级', '产地']
        for col in required_columns:
            if col not in df.columns:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Excel文件缺少必要列: {col}"
                )
        
        batch = db.query(SortingBatch).filter(
            SortingBatch.user_id == 1,
            SortingBatch.status == 1
        ).first()
        
        if not batch:
            batch_no = f"BAT-{datetime.now().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8].upper()}"
            batch = SortingBatch(
                user_id=1,
                batch_no=batch_no,
                status=1
            )
            db.add(batch)
            db.commit()
            db.refresh(batch)
        
        total = len(df)
        success = 0
        fail = 0
        fail_msg = []
        
        for _, row in df.iterrows():
            try:
                durian_id = str(row['榴莲编号']).strip()
                weight = float(row['重量'])
                grade = str(row['等级']).strip()
                origin = str(row['产地']).strip()
                led_ip = str(row.get('指示灯IP', '')).strip() if '指示灯IP' in df.columns else None
                led_port = str(row.get('指示灯端口', '')).strip() if '指示灯端口' in df.columns else None
                
                existing = db.query(Durian).filter(Durian.serial_no == durian_id).first()
                if existing:
                    fail += 1
                    fail_msg.append(f"{durian_id}：编号重复")
                    continue
                
                new_durian = Durian(
                    batch_id=batch.id,
                    user_id=current_user.id,
                    serial_no=durian_id,
                    weight=weight,
                    current_slot_code=led_port if led_port else None,
                    status=1,
                    is_locked=False
                )
                db.add(new_durian)
                success += 1
            except Exception as e:
                fail += 1
                fail_msg.append(f"{row.get('榴莲编号', '未知')}：{str(e)}")
        
        batch.total_count += success
        db.commit()
        
        return ResponseModel(
            code=200,
            message="上传成功",
            data={
                "total": total,
                "success": success,
                "fail": fail,
                "fail_msg": fail_msg
            }
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"文件处理失败: {str(e)}"
        )

@router.get("/download-template")
def download_template():
    template_data = {
        '榴莲编号': ['LN202603070001', 'LN202603070002', 'LN202603070003'],
        '重量': [3.50, 3.20, 3.80],
        '等级': ['A级', 'A级', 'B级'],
        '产地': ['泰国金枕', '泰国金枕', '马来西亚猫山王'],
        '指示灯IP': ['192.168.1.100', '192.168.1.100', '192.168.1.101'],
        '指示灯端口': ['001', '002', '001']
    }
    
    df = pd.DataFrame(template_data)
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='榴莲数据模板')
    output.seek(0)
    
    return StreamingResponse(
        output,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=durian_template.xlsx"}
    )

@router.get("/list", response_model=ResponseModel)
def get_durian_list(
    page: int = 1,
    size: int = 20,
    is_packed: Optional[int] = None,
    grade: Optional[str] = None,
    origin: Optional[str] = None,
    batch_no: Optional[str] = None,
    status: Optional[int] = None,
    start_time: Optional[str] = None,
    end_time: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(Durian).filter(Durian.user_id == current_user.id)

    if is_packed is not None:
        query = query.filter(Durian.status == (3 if is_packed == 1 else 1))

    if grade or origin or batch_no:
        # 需要关联批次表查询
        query = query.join(SortingBatch)

    if grade:
        query = query.filter(SortingBatch.fruit_type == grade)

    if origin:
        query = query.filter(SortingBatch.origin == origin)

    if batch_no:
        query = query.filter(SortingBatch.batch_no == batch_no)

    if status is not None:
        query = query.filter(Durian.status == status)

    if start_time:
        query = query.filter(func.date(Durian.created_at) >= start_time)

    if end_time:
        query = query.filter(func.date(Durian.created_at) <= end_time)

    total = query.count()
    durians = query.offset((page - 1) * size).limit(size).all()
    
    durian_list = []
    for durian in durians:
        status_map = {1: "待分拣", 2: "分拣中", 3: "已装箱", 4: "异常"}
        durian_list.append({
            "id": durian.id,
            "batch_no": durian.batch.batch_no if durian.batch else "",
            "serial_no": durian.serial_no,
            "weight": float(durian.weight),
            "fruit_type": durian.batch.fruit_type if durian.batch else "",
            "origin": durian.batch.origin if durian.batch else "",
            "status": status_map.get(durian.status, "未知"),
            "group_id": durian.group_id,
            "is_locked": "是" if durian.is_locked else "否",
            "created_at": durian.created_at.strftime("%Y-%m-%d %H:%M:%S") if durian.created_at else ""
        })
    
    return ResponseModel(
        code=200,
        message="查询成功",
        data={
            "total": total,
            "list": durian_list
        }
    )

@router.post("/update", response_model=ResponseModel)
def update_durian(
    request: DurianUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    durian = db.query(Durian).filter(Durian.serial_no == request.id).first()
    if not durian:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="榴莲不存在"
        )
    
    # 验证权限
    batch = db.query(SortingBatch).filter(SortingBatch.id == durian.batch_id).first()
    if not batch or batch.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权限操作"
        )
    
    if request.weight is not None:
        durian.weight = request.weight
    if request.led_port is not None:
        durian.current_slot_code = request.led_port
    
    if request.grade or request.origin:
        if batch:
            if request.grade:
                batch.fruit_type = request.grade
            if request.origin:
                batch.origin = request.origin
    
    db.commit()
    
    return ResponseModel(
        code=200,
        message="修改成功",
        data=None
    )

@router.post("/delete", response_model=ResponseModel)
def delete_durian(
    request: DurianDeleteRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    durians = db.query(Durian).filter(Durian.serial_no.in_(request.ids)).all()
    
    for durian in durians:
        batch = db.query(SortingBatch).filter(SortingBatch.id == durian.batch_id).first()
        if batch:
            # 验证权限
            if batch.user_id != current_user.id:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="无权限删除"
                )
            batch.total_count -= 1
            db.delete(durian)
    
    db.commit()
    
    return ResponseModel(
        code=200,
        message="删除成功",
        data=None
    )

@router.get("/export")
def export_durian(
    is_packed: Optional[int] = None,
    grade: Optional[str] = None,
    origin: Optional[str] = None,
    start_time: Optional[str] = None,
    end_time: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(Durian).filter(Durian.user_id == current_user.id)

    if is_packed is not None:
        query = query.filter(Durian.status == (3 if is_packed == 1 else 1))

    if grade or origin:
        # 需要关联批次表查询
        query = query.join(SortingBatch)

    if grade:
        query = query.filter(SortingBatch.fruit_type == grade)

    if origin:
        query = query.filter(SortingBatch.origin == origin)
    
    if start_time:
        start_datetime = datetime.strptime(start_time, "%Y-%m-%d")
        query = query.filter(Durian.created_at >= start_datetime)
    
    if end_time:
        end_datetime = datetime.strptime(end_time, "%Y-%m-%d")
        query = query.filter(Durian.created_at <= end_datetime)
    
    durians = query.all()
    
    export_data = []
    for durian in durians:
        export_data.append({
            '榴莲编号': durian.serial_no,
            '重量': float(durian.weight),
            '等级': durian.batch.fruit_type if durian.batch else "",
            '产地': durian.batch.origin if durian.batch else "",
            '指示灯端口': durian.current_slot_code,
            '状态': '已装箱' if durian.status == 3 else '未装箱',
            '上传时间': durian.created_at.strftime("%Y-%m-%d %H:%M:%S")
        })
    
    df = pd.DataFrame(export_data)
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='榴莲数据')
    output.seek(0)
    
    return StreamingResponse(
        output,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=durian_export.xlsx"}
    )
