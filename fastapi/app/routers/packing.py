from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Durian, PackingGroup, SortingBatch
from app.schemas import PackingMatchRequest, PackingAdjustRequest, PackingCompleteRequest, ResponseModel
from app.dependencies import get_current_user
from datetime import datetime
from decimal import Decimal
from typing import Optional
import uuid

router = APIRouter(prefix="/api/packing", tags=["装箱匹配"])

def calculate_packing_groups(durians, box_count, target_min=17.80, target_max=18.20):
    groups = []
    available_durians = durians.copy()
    
    round_num = 1
    while len(available_durians) >= box_count:
        best_group = None
        best_score = -1
        
        for i in range(len(available_durians)):
            for j in range(i + 1, len(available_durians)):
                for k in range(j + 1, len(available_durians)):
                    for l in range(k + 1, len(available_durians)):
                        for m in range(l + 1, len(available_durians)):
                            for n in range(m + 1, len(available_durians)):
                                group_durians = [
                                    available_durians[i],
                                    available_durians[j],
                                    available_durians[k],
                                    available_durians[l],
                                    available_durians[m],
                                    available_durians[n]
                                ]
                                
                                total_weight = sum(float(d.weight) for d in group_durians)
                                
                                if target_min <= total_weight <= target_max:
                                    score = 100
                                elif total_weight < target_min:
                                    score = 50 + (total_weight / target_min) * 50
                                else:
                                    score = 50 + (target_max / total_weight) * 50
                                
                                if score > best_score:
                                    best_score = score
                                    best_group = group_durians
        
        if best_group:
            groups.append(best_group)
            for d in best_group:
                available_durians.remove(d)
        else:
            target_min -= 0.5
            target_max += 0.5
            round_num += 1
            if round_num > 5:
                break
    
    return groups, round_num

@router.post("/match", response_model=ResponseModel)
def packing_match(
    request: PackingMatchRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    batch = db.query(SortingBatch).filter(
        SortingBatch.user_id == current_user.id,
        SortingBatch.status == 1
    ).first()
    
    if not batch:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="没有进行中的批次"
        )
    
    durians = db.query(Durian).filter(
        Durian.batch_id == batch.id,
        Durian.status == 1,
        Durian.is_locked == False
    ).all()
    
    if len(durians) < request.box_count:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"可用榴莲数量不足，至少需要 {request.box_count} 个"
        )
    
    packing_id = f"PK{datetime.now().strftime('%Y%m%d%H%M%S')}"
    
    groups, round_num = calculate_packing_groups(durians, request.box_count)
    
    box_list = []
    for idx, group in enumerate(groups):
        group_no = idx + 1
        total_weight = sum(float(d.weight) for d in group)
        
        packing_group = PackingGroup(
            batch_id=batch.id,
            group_no=group_no,
            actual_weight=Decimal(str(total_weight)),
            count=len(group),
            priority_score=100 if round_num == 1 else 80,
            light_color='green' if round_num == 1 else 'red',
            calculation_round=round_num
        )
        db.add(packing_group)
        db.commit()
        db.refresh(packing_group)
        
        for durian in group:
            durian.group_id = packing_group.id
            durian.status = 2
            durian.is_locked = True
        
        box_id = f"BOX{packing_id}{str(group_no).zfill(2)}"
        durian_ids = [d.serial_no for d in group]
        
        box_list.append({
            "box_id": box_id,
            "durian_ids": durian_ids,
            "box_weight": total_weight,
            "success_led": len(group),
            "fail_led": 0
        })
    
    db.commit()
    
    return ResponseModel(
        code=200,
        message="匹配成功，指示灯已点亮",
        data={
            "packing_id": packing_id,
            "box_list": box_list
        }
    )

@router.post("/adjust", response_model=ResponseModel)
def packing_adjust(
    request: PackingAdjustRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    durian = db.query(Durian).filter(Durian.serial_no == request.durian_id).first()
    if not durian:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="榴莲不存在"
        )
    
    batch = db.query(SortingBatch).filter(SortingBatch.id == durian.batch_id).first()
    if not batch or batch.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权限操作"
        )
    
    if request.operation == "add":
        target_group = db.query(PackingGroup).filter(
            PackingGroup.batch_id == batch.id,
            PackingGroup.group_no == int(request.box_id[-2:])
        ).first()
        
        if not target_group:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="目标箱子不存在"
            )
        
        if target_group.is_packed:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="箱子已装箱，无法添加"
            )
        
        durian.group_id = target_group.id
        durian.status = 2
        target_group.count += 1
        target_group.actual_weight += durian.weight
        
    elif request.operation == "remove":
        if not durian.group_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="榴莲未分组"
            )
        
        group = db.query(PackingGroup).filter(PackingGroup.id == durian.group_id).first()
        if group and group.is_packed:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="箱子已装箱，无法移除"
            )
        
        if group:
            group.count -= 1
            group.actual_weight -= durian.weight
        
        durian.group_id = None
        durian.status = 1
        durian.is_locked = False
        
    elif request.operation == "move":
        if not durian.group_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="榴莲未分组"
            )
        
        old_group = db.query(PackingGroup).filter(PackingGroup.id == durian.group_id).first()
        if old_group and old_group.is_packed:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="原箱子已装箱，无法移动"
            )
        
        target_group = db.query(PackingGroup).filter(
            PackingGroup.batch_id == batch.id,
            PackingGroup.group_no == int(request.target_box[-2:])
        ).first()
        
        if not target_group:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="目标箱子不存在"
            )
        
        if target_group.is_packed:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="目标箱子已装箱，无法移动"
            )
        
        if old_group:
            old_group.count -= 1
            old_group.actual_weight -= durian.weight
        
        durian.group_id = target_group.id
        target_group.count += 1
        target_group.actual_weight += durian.weight
    
    db.commit()
    
    return ResponseModel(
        code=200,
        message="调整成功",
        data=None
    )

@router.post("/complete", response_model=ResponseModel)
def packing_complete(
    request: PackingCompleteRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    batch = db.query(SortingBatch).filter(
        SortingBatch.user_id == current_user.id,
        SortingBatch.status == 1
    ).first()
    
    if not batch:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="没有进行中的批次"
        )
    
    if request.box_id:
        group_no = int(request.box_id[-2:])
        groups = db.query(PackingGroup).filter(
            PackingGroup.batch_id == batch.id,
            PackingGroup.group_no == group_no
        ).all()
    else:
        groups = db.query(PackingGroup).filter(
            PackingGroup.batch_id == batch.id,
            PackingGroup.is_packed == False
        ).all()
    
    for group in groups:
        group.is_packed = True
        group.packed_at = datetime.now()
        group.light_color = 'red'
        
        durians = db.query(Durian).filter(Durian.group_id == group.id).all()
        for durian in durians:
            durian.status = 3
            durian.is_locked = False
    
    db.commit()
    
    return ResponseModel(
        code=200,
        message="装箱完成，指示灯已熄灭",
        data=None
    )

@router.get("/list", response_model=ResponseModel)
def get_packing_list(
    page: int = 1,
    size: int = 20,
    status: Optional[int] = None,
    start_time: Optional[str] = None,
    end_time: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(PackingGroup).join(SortingBatch).filter(
        SortingBatch.user_id == current_user.id
    )
    
    if status is not None:
        query = query.filter(PackingGroup.is_packed == (status == 2))
    
    if start_time:
        start_datetime = datetime.strptime(start_time, "%Y-%m-%d")
        query = query.filter(PackingGroup.created_at >= start_datetime)
    
    if end_time:
        end_datetime = datetime.strptime(end_time, "%Y-%m-%d")
        query = query.filter(PackingGroup.created_at <= end_datetime)
    
    total = query.count()
    groups = query.order_by(PackingGroup.created_at.desc()).offset((page - 1) * size).limit(size).all()
    
    packing_list = []
    for group in groups:
        durians = db.query(Durian).filter(Durian.group_id == group.id).all()
        packing_list.append({
            "id": f"PK{group.batch.batch_no}",
            "box_count": group.count,
            "box_number": 1,
            "total_weight": float(group.actual_weight),
            "status": 2 if group.is_packed else 1,
            "create_time": group.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "complete_time": group.packed_at.strftime("%Y-%m-%d %H:%M:%S") if group.packed_at else None
        })
    
    return ResponseModel(
        code=200,
        message="查询成功",
        data={
            "total": total,
            "list": packing_list
        }
    )

@router.get("/detail", response_model=ResponseModel)
def get_packing_detail(
    packing_id: str,
    box_id: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    batch = db.query(SortingBatch).filter(
        SortingBatch.batch_no == packing_id.replace("PK", ""),
        SortingBatch.user_id == current_user.id
    ).first()
    
    if not batch:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="装箱单不存在"
        )
    
    query = db.query(PackingGroup).filter(PackingGroup.batch_id == batch.id)
    
    if box_id:
        group_no = int(box_id[-2:])
        query = query.filter(PackingGroup.group_no == group_no)
    
    groups = query.all()
    
    result = []
    for group in groups:
        durians = db.query(Durian).filter(Durian.group_id == group.id).all()
        durian_list = []
        for durian in durians:
            durian_list.append({
                "id": durian.serial_no,
                "weight": float(durian.weight),
                "grade": batch.fruit_type,
                "origin": batch.origin
            })
        
        result.append({
            "box_id": f"BOX{packing_id}{str(group.group_no).zfill(2)}",
            "durian_list": durian_list,
            "box_weight": float(group.actual_weight),
            "status": 2 if group.is_packed else 1,
            "complete_time": group.packed_at.strftime("%Y-%m-%d %H:%M:%S") if group.packed_at else None
        })
    
    return ResponseModel(
        code=200,
        message="查询成功",
        data=result
    )

@router.get("/print")
def print_packing(
    packing_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    batch = db.query(SortingBatch).filter(
        SortingBatch.batch_no == packing_id.replace("PK", ""),
        SortingBatch.user_id == current_user.id
    ).first()
    
    if not batch:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="装箱单不存在"
        )
    
    groups = db.query(PackingGroup).filter(PackingGroup.batch_id == batch.id).all()
    
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>装箱单 - {packing_id}</title>
        <style>
            body {{ font-family: Arial, sans-serif; padding: 20px; }}
            .header {{ text-align: center; margin-bottom: 30px; }}
            .header h1 {{ margin: 0; }}
            .info {{ margin-bottom: 20px; }}
            table {{ width: 100%; border-collapse: collapse; margin-bottom: 20px; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #f2f2f2; }}
            .box {{ margin-bottom: 30px; page-break-inside: avoid; }}
            .box-header {{ font-weight: bold; margin-bottom: 10px; }}
            .footer {{ text-align: center; margin-top: 30px; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>榴莲装箱单</h1>
            <p>装箱单号: {packing_id}</p>
        </div>
        
        <div class="info">
            <p>商家: {current_user.company_name}</p>
            <p>批次号: {batch.batch_no}</p>
            <p>产地: {batch.origin or '未指定'}</p>
            <p>果型: {batch.fruit_type}</p>
            <p>打印时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
    """
    
    for group in groups:
        durians = db.query(Durian).filter(Durian.group_id == group.id).all()
        
        html_content += f"""
        <div class="box">
            <div class="box-header">箱子 {group.group_no}</div>
            <table>
                <tr>
                    <th>序号</th>
                    <th>榴莲编号</th>
                    <th>重量(KG)</th>
                </tr>
        """
        
        for idx, durian in enumerate(durians, 1):
            html_content += f"""
                <tr>
                    <td>{idx}</td>
                    <td>{durian.serial_no}</td>
                    <td>{float(durian.weight):.2f}</td>
                </tr>
            """
        
        html_content += f"""
            </table>
            <p>小计: {group.count} 个，总重: {float(group.actual_weight):.2f} KG</p>
        </div>
        """
    
    html_content += """
        <div class="footer">
            <p>此装箱单共 {box_count} 箱</p>
        </div>
    </body>
    </html>
    """
    
    from fastapi.responses import HTMLResponse
    return HTMLResponse(content=html_content)
