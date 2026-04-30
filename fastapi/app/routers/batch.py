from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models import SortingBatch, Durian, PackingGroup, User
from app.schemas import ResponseModel
from app.dependencies import get_current_user
from datetime import datetime
from typing import Optional
import uuid
import pandas as pd
from io import BytesIO

router = APIRouter(prefix="/batch", tags=["批次管理"])


class BatchCreateRequest:
    """批次创建请求"""
    pass


class BatchUpdateRequest:
    """批次更新请求"""
    pass


class BatchDeleteRequest:
    """批次删除请求"""
    pass


from pydantic import BaseModel, Field


class BatchCreateRequest(BaseModel):
    batch_no: Optional[str] = Field(None, description="批次编号，不传则自动生成")
    fruit_type: Optional[str] = Field("A", description="果型")
    origin: Optional[str] = Field(None, description="产地")
    note: Optional[str] = Field(None, description="备注")


class BatchUpdateRequest(BaseModel):
    batch_no: Optional[str] = Field(None, description="批次编号")
    fruit_type: Optional[str] = Field(None, description="果型")
    origin: Optional[str] = Field(None, description="产地")
    status: Optional[int] = Field(None, description="状态：1-进行中，2-已完成，3-已归档")
    note: Optional[str] = Field(None, description="备注")


class BatchDeleteRequest(BaseModel):
    ids: list[int] = Field(..., description="批次ID列表")


@router.get("/list", response_model=ResponseModel)
def get_batch_list(
    page: int = 1,
    size: int = 10,
    status: Optional[int] = None,
    start_time: Optional[str] = None,
    end_time: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取批次列表"""
    query = db.query(SortingBatch).filter(SortingBatch.user_id == current_user.id)

    if status is not None:
        query = query.filter(SortingBatch.status == status)

    if start_time:
        start_datetime = datetime.strptime(start_time, "%Y-%m-%d")
        query = query.filter(SortingBatch.created_at >= start_datetime)

    if end_time:
        end_datetime = datetime.strptime(end_time, "%Y-%m-%d")
        query = query.filter(SortingBatch.created_at <= end_datetime)

    # 按创建时间倒序
    query = query.order_by(SortingBatch.created_at.desc())

    total = query.count()
    batches = query.offset((page - 1) * size).limit(size).all()

    batch_list = []
    for batch in batches:
        # 统计该批次的榴莲数量和状态
        durian_count = db.query(func.count(Durian.id)).filter(
            Durian.batch_id == batch.id
        ).scalar() or 0

        packed_count = db.query(func.count(Durian.id)).filter(
            Durian.batch_id == batch.id,
            Durian.status == 3
        ).scalar() or 0

        # 统计装箱组数量
        group_count = db.query(func.count(PackingGroup.id)).filter(
            PackingGroup.batch_id == batch.id
        ).scalar() or 0

        # 计算平均重量
        avg_weight = db.query(func.avg(Durian.weight)).filter(
            Durian.batch_id == batch.id
        ).scalar()
        avg_weight = float(avg_weight) if avg_weight else 0

        batch_list.append({
            "id": batch.id,
            "batch_no": batch.batch_no,
            "fruit_type": batch.fruit_type,
            "origin": batch.origin,
            "total_count": batch.total_count or durian_count,
            "packed_count": packed_count,
            "group_count": group_count,
            "avg_weight": round(avg_weight, 2),
            "status": batch.status,
            "created_at": batch.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "note": batch.note if hasattr(batch, 'note') else None
        })

    return ResponseModel(
        code=200,
        message="查询成功",
        data={
            "total": total,
            "list": batch_list
        }
    )


@router.get("/all", response_model=ResponseModel)
def get_all_batches(
    status: Optional[int] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取所有批次（不分页，用于下拉选择）"""
    query = db.query(SortingBatch).filter(SortingBatch.user_id == current_user.id)

    if status is not None:
        query = query.filter(SortingBatch.status == status)

    batches = query.order_by(SortingBatch.created_at.desc()).all()

    batch_list = [{"id": b.id, "batch_no": b.batch_no, "fruit_type": b.fruit_type} for b in batches]

    return ResponseModel(
        code=200,
        message="查询成功",
        data=batch_list
    )


@router.get("/detail/{batch_id}", response_model=ResponseModel)
def get_batch_detail(
    batch_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取批次详情"""
    batch = db.query(SortingBatch).filter(
        SortingBatch.id == batch_id,
        SortingBatch.user_id == current_user.id
    ).first()

    if not batch:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="批次不存在或无权限访问"
        )

    # 统计榴莲数量
    durian_count = db.query(func.count(Durian.id)).filter(
        Durian.batch_id == batch.id
    ).scalar() or 0

    packed_count = db.query(func.count(Durian.id)).filter(
        Durian.batch_id == batch.id,
        Durian.status == 3
    ).scalar() or 0

    unassigned_count = db.query(func.count(Durian.id)).filter(
        Durian.batch_id == batch.id,
        Durian.status.in_([1, 2])
    ).scalar() or 0

    # 统计装箱组
    group_count = db.query(func.count(PackingGroup.id)).filter(
        PackingGroup.batch_id == batch.id
    ).scalar() or 0

    # 计算平均重量和总重量
    avg_weight = db.query(func.avg(Durian.weight)).filter(
        Durian.batch_id == batch.id
    ).scalar()
    total_weight = db.query(func.sum(Durian.weight)).filter(
        Durian.batch_id == batch.id
    ).scalar()

    # 按状态分组统计
    status_stats = {}
    for s in [1, 2, 3, 4]:
        count = db.query(func.count(Durian.id)).filter(
            Durian.batch_id == batch.id,
            Durian.status == s
        ).scalar() or 0
        status_stats[f"status_{s}"] = count

    batch_detail = {
        "id": batch.id,
        "batch_no": batch.batch_no,
        "fruit_type": batch.fruit_type,
        "origin": batch.origin,
        "total_count": batch.total_count or durian_count,
        "packed_count": packed_count,
        "unassigned_count": unassigned_count,
        "group_count": group_count,
        "avg_weight": round(float(avg_weight), 2) if avg_weight else 0,
        "total_weight": round(float(total_weight), 2) if total_weight else 0,
        "status": batch.status,
        "status_stats": status_stats,
        "created_at": batch.created_at.strftime("%Y-%m-%d %H:%M:%S"),
        "note": batch.note if hasattr(batch, 'note') else None
    }

    return ResponseModel(
        code=200,
        message="查询成功",
        data=batch_detail
    )


@router.post("/create", response_model=ResponseModel)
def create_batch(
    request: BatchCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """创建新批次"""
    # 检查批次编号是否已存在
    if request.batch_no:
        existing = db.query(SortingBatch).filter(
            SortingBatch.batch_no == request.batch_no,
            SortingBatch.user_id == current_user.id
        ).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="批次编号已存在"
            )
        batch_no = request.batch_no
    else:
        batch_no = f"BAT-{datetime.now().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8].upper()}"

    batch = SortingBatch(
        user_id=current_user.id,
        batch_no=batch_no,
        fruit_type=request.fruit_type or "A",
        origin=request.origin,
        status=1,
        total_count=0
    )

    db.add(batch)
    db.commit()
    db.refresh(batch)

    return ResponseModel(
        code=200,
        message="创建成功",
        data={
            "id": batch.id,
            "batch_no": batch.batch_no
        }
    )


@router.put("/update/{batch_id}", response_model=ResponseModel)
def update_batch(
    batch_id: int,
    request: BatchUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """更新批次信息"""
    batch = db.query(SortingBatch).filter(
        SortingBatch.id == batch_id,
        SortingBatch.user_id == current_user.id
    ).first()

    if not batch:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="批次不存在或无权限访问"
        )

    # 检查批次编号是否与其他冲突
    if request.batch_no and request.batch_no != batch.batch_no:
        existing = db.query(SortingBatch).filter(
            SortingBatch.batch_no == request.batch_no,
            SortingBatch.id != batch_id,
            SortingBatch.user_id == current_user.id
        ).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="批次编号已存在"
            )
        batch.batch_no = request.batch_no

    if request.fruit_type is not None:
        batch.fruit_type = request.fruit_type

    if request.origin is not None:
        batch.origin = request.origin

    if request.status is not None:
        batch.status = request.status

    db.commit()

    return ResponseModel(
        code=200,
        message="更新成功",
        data=None
    )


@router.post("/delete", response_model=ResponseModel)
def delete_batch(
    request: BatchDeleteRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """删除批次"""
    deleted_count = 0
    for batch_id in request.ids:
        batch = db.query(SortingBatch).filter(
            SortingBatch.id == batch_id,
            SortingBatch.user_id == current_user.id
        ).first()

        if batch:
            # 检查是否有榴莲数据
            durian_count = db.query(func.count(Durian.id)).filter(
                Durian.batch_id == batch_id
            ).scalar() or 0

            if durian_count > 0:
                # 有数据的批次只允许归档，不允许删除
                continue

            db.delete(batch)
            deleted_count += 1

    db.commit()

    return ResponseModel(
        code=200,
        message=f"成功删除 {deleted_count} 个批次",
        data=None
    )


@router.post("/archive/{batch_id}", response_model=ResponseModel)
def archive_batch(
    batch_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """归档批次"""
    batch = db.query(SortingBatch).filter(
        SortingBatch.id == batch_id,
        SortingBatch.user_id == current_user.id
    ).first()

    if not batch:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="批次不存在或无权限访问"
        )

    batch.status = 3  # 已归档
    db.commit()

    return ResponseModel(
        code=200,
        message="归档成功",
        data=None
    )


@router.post("/complete/{batch_id}", response_model=ResponseModel)
def complete_batch(
    batch_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """完成批次"""
    batch = db.query(SortingBatch).filter(
        SortingBatch.id == batch_id,
        SortingBatch.user_id == current_user.id
    ).first()

    if not batch:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="批次不存在或无权限访问"
        )

    batch.status = 2  # 已完成
    db.commit()

    return ResponseModel(
        code=200,
        message="批次已完成",
        data=None
    )


@router.post("/create-with-excel", response_model=ResponseModel)
async def create_batch_with_excel(
    fruit_type: str = Form("A"),
    origin: str = Form("泰国"),
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """创建批次并上传Excel文件"""
    import logging
    logger = logging.getLogger(__name__)

    logger.info(f"接收到上传请求: fruit_type={fruit_type}, origin={origin}, filename={file.filename}, user_id={current_user.id}")
    try:
        # 读取Excel文件
        contents = await file.read()
        logger.info(f"文件大小: {len(contents)} bytes")
        df = pd.read_excel(BytesIO(contents))
        logger.info(f"Excel列名: {list(df.columns)}")
        logger.info(f"Excel行数: {len(df)}")

        # 检查必要列
        required_columns = ['榴莲编号', '重量']
        for col in required_columns:
            if col not in df.columns:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Excel文件缺少必要列: {col}"
                )

        # 生成批次编号: BAT-20260307181520
        batch_no = f"BAT-{datetime.now().strftime('%Y%m%d%H%M%S')}"

        # 创建批次
        batch = SortingBatch(
            user_id=current_user.id,
            batch_no=batch_no,
            fruit_type=fruit_type,
            origin=origin,
            status=1,
            total_count=0
        )
        db.add(batch)
        db.commit()
        db.refresh(batch)

        # 处理榴莲数据
        total = len(df)
        success = 0
        fail = 0
        fail_msg = []

        for _, row in df.iterrows():
            try:
                durian_id = str(row['榴莲编号']).strip()
                weight = float(row['重量'])

                # 等级和产地可以从Excel读取，也可以使用表单提交的
                grade = str(row.get('等级', fruit_type)).strip() if '等级' in df.columns else fruit_type
                origin_val = str(row.get('产地', origin)).strip() if '产地' in df.columns else origin
                led_port = str(row.get('指示灯端口', '')).strip() if '指示灯端口' in df.columns else None

                new_durian = Durian(
                    batch_id=batch.id,
                    user_id=current_user.id,
                    serial_no=durian_id,
                    weight=weight,
                    current_slot_code=led_port,
                    status=1,  # 待分拣
                    is_locked=False
                )
                db.add(new_durian)
                success += 1
            except Exception as e:
                fail += 1
                fail_msg.append(f"{row.get('榴莲编号', '未知')}：{str(e)}")

        # 更新批次总数
        batch.total_count = success
        db.commit()

        return ResponseModel(
            code=200,
            message="上传成功",
            data={
                "batch_id": batch.id,
                "batch_no": batch.batch_no,
                "total": total,
                "success": success,
                "fail": fail,
                "fail_msg": fail_msg
            }
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"处理失败: {str(e)}"
        )
