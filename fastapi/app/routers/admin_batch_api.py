from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Optional
from app.database import get_db
from app.models import Admin, SortingBatch, Durian, PackingGroup, User, AdminOperationLog
from app.config import settings
import jwt

router = APIRouter(prefix="/admin", tags=["榴莲批次管理"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/admin/login")


def get_current_admin(db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)) -> Admin:
    """获取当前登录的管理员"""
    from app.auth import verify_password
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="无效的认证凭据",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        admin_id = payload.get("sub")
        if admin_id is None:
            raise credentials_exception
        admin_id = int(admin_id)
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token已过期")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="无效的Token")
    except ValueError:
        raise HTTPException(status_code=401, detail="用户ID格式错误")

    admin = db.query(Admin).filter(Admin.id == admin_id).first()
    if admin is None:
        raise HTTPException(status_code=401, detail="管理员不存在")
    if not admin.is_active:
        raise HTTPException(status_code=403, detail="管理员账号已被禁用")
    return admin


def check_permission(db: Session, admin: Admin, permission_code: str) -> bool:
    """检查管理员是否有指定权限"""
    if admin.role_id == 1:
        return True
    from app.models import AdminPermission, RolePermission
    perms = db.query(AdminPermission).join(
        RolePermission, RolePermission.permission_id == AdminPermission.id
    ).filter(RolePermission.role_id == admin.role_id).all()
    return any(p.code == permission_code for p in perms)


def log_operation(db: Session, admin: Admin, action: str, target_type: str = None, target_id: str = None, details: dict = None):
    """记录管理员操作日志"""
    log = AdminOperationLog(
        admin_id=admin.id,
        admin_name=admin.real_name,
        action=action,
        target_type=target_type,
        target_id=target_id,
        details=details
    )
    db.add(log)
    db.commit()


# ==================== 榴莲批次管理接口 ====================

@router.get("/durian-batches")
def get_durian_batch_list(
    page: int = 1,
    size: int = 20,
    origin: Optional[str] = None,
    fruit_type: Optional[str] = None,
    status: Optional[int] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    user_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """获取所有榴莲批次列表（管理员接口）"""
    if not check_permission(db, current_admin, "user:view"):
        raise HTTPException(status_code=403, detail="没有权限")

    query = db.query(SortingBatch)

    if origin:
        query = query.filter(SortingBatch.origin == origin)
    if fruit_type:
        query = query.filter(SortingBatch.fruit_type == fruit_type)
    if status is not None:
        query = query.filter(SortingBatch.status == status)
    if start_date:
        query = query.filter(SortingBatch.created_at >= start_date)
    if end_date:
        query = query.filter(SortingBatch.created_at <= f"{end_date} 23:59:59")
    if user_id:
        query = query.filter(SortingBatch.user_id == user_id)

    total = query.count()
    batches = query.order_by(SortingBatch.created_at.desc()).offset((page - 1) * size).limit(size).all()

    # 批量获取用户信息
    user_ids = set(b.user_id for b in batches)
    users = {u.id: {"id": u.id, "username": u.username, "company_name": u.company_name}
             for u in db.query(User).filter(User.id.in_(user_ids)).all()} if user_ids else {}

    # 批量获取各批次的统计信息
    batch_ids = [b.id for b in batches]

    # 各批次榴莲总数
    durian_counts = {}
    if batch_ids:
        rows = db.query(Durian.batch_id, func.count(Durian.id)).filter(
            Durian.batch_id.in_(batch_ids)
        ).group_by(Durian.batch_id).all()
        durian_counts = {r[0]: r[1] for r in rows}

    # 各批次装箱组数（总箱数）
    box_counts = {}
    if batch_ids:
        rows = db.query(PackingGroup.batch_id, func.count(PackingGroup.id)).filter(
            PackingGroup.batch_id.in_(batch_ids)
        ).group_by(PackingGroup.batch_id).all()
        box_counts = {r[0]: r[1] for r in rows}

    # 各批次按装箱数分组统计（5头、6头、7头、8头）
    box_count_by_size = {}
    if batch_ids:
        rows = db.query(PackingGroup.batch_id, PackingGroup.count, func.count(PackingGroup.id)).filter(
            PackingGroup.batch_id.in_(batch_ids)
        ).group_by(PackingGroup.batch_id, PackingGroup.count).all()
        for r in rows:
            bid = r[0]
            if bid not in box_count_by_size:
                box_count_by_size[bid] = {}
            box_count_by_size[bid][r[1]] = r[2]

    # 各批次的装箱类型和重量误差（从PackingGroup推断）
    packing_info = {}
    if batch_ids:
        # 获取每个批次所有装箱组的 target_weight_min 和 actual_weight
        rows = db.query(
            PackingGroup.batch_id,
            PackingGroup.target_weight_min,
            PackingGroup.target_weight_max,
            PackingGroup.actual_weight
        ).filter(PackingGroup.batch_id.in_(batch_ids)).all()

        batch_groups = {}
        for r in rows:
            bid = r[0]
            if bid not in batch_groups:
                batch_groups[bid] = []
            batch_groups[bid].append({
                "target_min": float(r[1]) if r[1] else 0,
                "target_max": float(r[2]) if r[2] else 0,
                "actual_weight": float(r[3]) if r[3] else 0,
            })

        for bid, groups in batch_groups.items():
            # 推断装箱类型：根据 target_weight_min 判断
            # 大箱: target_min >= 18 (如18.9), 小箱: target_min < 18 (如10.9)
            packing_types = set()
            total_error = 0
            for g in groups:
                if g["target_min"] >= 18:
                    packing_types.add("large")
                elif g["target_min"] > 0:
                    packing_types.add("small")
                # 重量误差 = actual_weight 与目标中心值的偏差
                if g["target_min"] > 0 and g["target_max"] > 0:
                    target_center = (g["target_min"] + g["target_max"]) / 2
                    error = abs(g["actual_weight"] - target_center)
                    total_error += error

            # 装箱类型：如果混合则显示"混合"
            if not packing_types:
                packing_type = ""
            elif len(packing_types) > 1:
                packing_type = "mixed"
            else:
                packing_type = packing_types.pop()

            # 平均重量误差
            avg_error = round(total_error / len(groups), 3) if groups else 0

            packing_info[bid] = {
                "packing_type": packing_type,
                "weight_error": avg_error
            }

    result = []
    for b in batches:
        size_counts = box_count_by_size.get(b.id, {})
        info = packing_info.get(b.id, {"packing_type": "", "weight_error": 0})
        result.append({
            "id": b.id,
            "batch_no": b.batch_no,
            "fruit_type": b.fruit_type,
            "origin": b.origin,
            "total_count": durian_counts.get(b.id, 0),
            "total_boxes": box_counts.get(b.id, 0),
            "box_5": size_counts.get(5, 0),
            "box_6": size_counts.get(6, 0),
            "box_7": size_counts.get(7, 0),
            "box_8": size_counts.get(8, 0),
            "packing_type": info["packing_type"],
            "weight_error": info["weight_error"],
            "status": b.status,
            "user": users.get(b.user_id),
            "created_at": b.created_at.strftime("%Y-%m-%d %H:%M:%S") if b.created_at else None,
        })

    return {
        "code": 200,
        "data": result,
        "total": total,
        "page": page,
        "size": size
    }


@router.get("/durian-batches/origins")
def get_durian_batch_origins(
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """获取所有不重复的产地列表（用于下拉筛选）"""
    if not check_permission(db, current_admin, "user:view"):
        raise HTTPException(status_code=403, detail="没有权限")

    origins = db.query(SortingBatch.origin).filter(
        SortingBatch.origin.isnot(None),
        SortingBatch.origin != ""
    ).distinct().order_by(SortingBatch.origin).all()

    return {
        "code": 200,
        "data": [o[0] for o in origins if o[0]],
        "message": "success"
    }


@router.get("/durian-batches/{batch_id}")
def get_durian_batch_detail(
    batch_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """获取榴莲批次详情（管理员接口）"""
    if not check_permission(db, current_admin, "user:view"):
        raise HTTPException(status_code=403, detail="没有权限")

    batch = db.query(SortingBatch).filter(SortingBatch.id == batch_id).first()
    if not batch:
        raise HTTPException(status_code=404, detail="批次不存在")

    user = db.query(User).filter(User.id == batch.user_id).first()

    # 榴莲列表
    durians = db.query(Durian).filter(Durian.batch_id == batch_id).order_by(Durian.serial_no).all()
    durian_list = [{
        "id": d.id,
        "serial_no": d.serial_no,
        "weight": float(d.weight) if d.weight else 0,
        "status": d.status,
        "group_id": d.group_id,
        "created_at": d.created_at.strftime("%Y-%m-%d %H:%M:%S") if d.created_at else None,
    } for d in durians]

    # 装箱组列表
    groups = db.query(PackingGroup).filter(PackingGroup.batch_id == batch_id).order_by(PackingGroup.group_no).all()
    group_list = [{
        "id": g.id,
        "group_no": g.group_no,
        "count": g.count,
        "actual_weight": float(g.actual_weight) if g.actual_weight else 0,
        "priority_score": g.priority_score,
        "is_packed": g.is_packed,
        "created_at": g.created_at.strftime("%Y-%m-%d %H:%M:%S") if g.created_at else None,
    } for g in groups]

    # 装箱数统计
    size_counts = {}
    rows = db.query(PackingGroup.count, func.count(PackingGroup.id)).filter(
        PackingGroup.batch_id == batch_id
    ).group_by(PackingGroup.count).all()
    for r in rows:
        size_counts[r[0]] = r[1]

    return {
        "code": 200,
        "data": {
            "id": batch.id,
            "batch_no": batch.batch_no,
            "fruit_type": batch.fruit_type,
            "origin": batch.origin,
            "total_count": batch.total_count or len(durians),
            "status": batch.status,
            "created_at": batch.created_at.strftime("%Y-%m-%d %H:%M:%S") if batch.created_at else None,
            "user": {"id": user.id, "username": user.username, "company_name": user.company_name} if user else None,
            "durian_count": len(durians),
            "total_boxes": len(groups),
            "box_5": size_counts.get(5, 0),
            "box_6": size_counts.get(6, 0),
            "box_7": size_counts.get(7, 0),
            "box_8": size_counts.get(8, 0),
            "durians": durian_list,
            "packing_groups": group_list,
        },
        "message": "success"
    }


@router.delete("/durian-batches/{batch_id}")
def delete_durian_batch(
    batch_id: int,
    db: Session = Depends(get_db),
    current_admin: Admin = Depends(get_current_admin)
):
    """删除榴莲批次及其包含的榴莲数据（管理员接口）"""
    if not check_permission(db, current_admin, "user:manage"):
        raise HTTPException(status_code=403, detail="没有权限")

    batch = db.query(SortingBatch).filter(SortingBatch.id == batch_id).first()
    if not batch:
        raise HTTPException(status_code=404, detail="批次不存在")

    durian_count = db.query(Durian).filter(Durian.batch_id == batch_id).count()
    batch_no = batch.batch_no

    # 按顺序删除关联数据，避免外键约束错误
    # 1. 先解除榴莲与装箱组的关联
    db.query(Durian).filter(Durian.batch_id == batch_id, Durian.group_id.isnot(None)).update(
        {Durian.group_id: None}, synchronize_session=False
    )
    # 2. 删除装箱组
    db.query(PackingGroup).filter(PackingGroup.batch_id == batch_id).delete()
    # 3. 删除榴莲
    db.query(Durian).filter(Durian.batch_id == batch_id).delete()
    # 4. 删除批次
    db.delete(batch)
    db.commit()

    log_operation(db, current_admin, "删除榴莲批次", "durian_batch", str(batch_id), {
        "batch_no": batch_no,
        "deleted_durian_count": durian_count
    })

    return {
        "code": 200,
        "message": f"删除成功，共删除 {durian_count} 条榴莲数据"
    }
