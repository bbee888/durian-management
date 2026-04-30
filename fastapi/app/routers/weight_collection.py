from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, date
import os
import uuid
import shutil

from app.database import get_db
from app.models import User, WeightCollection, CollectVarietyDict, CollectGradeDict, CollectLicensePlateDict
from app.auth import get_current_user
from app.config import settings

router = APIRouter(prefix="/weight-collection", tags=["榴莲重量采集"])


# ==================== Schema 定义 ====================

class VarietyCreate(BaseModel):
    variety_name: str

class GradeCreate(BaseModel):
    grade_name: str

class LicensePlateCreate(BaseModel):
    license_plate: str


class WeightCollectionCreate(BaseModel):
    receive_date: str  # YYYY-MM-DD
    license_plate: str
    variety_id: int
    grade_id: int
    total_weight: float
    photo_url: Optional[str] = None


class WeightCollectionResponse(BaseModel):
    id: int
    user_id: int
    receive_date: str
    license_plate: str
    variety_id: int
    variety_name: Optional[str] = None
    grade_id: int
    grade_name: Optional[str] = None
    total_weight: float
    photo_url: Optional[str]
    create_time: Optional[str]

    class Config:
        from_attributes = True


class VarietyResponse(BaseModel):
    id: int
    user_id: int
    variety_name: str
    create_time: Optional[str]

    class Config:
        from_attributes = True


class GradeResponse(BaseModel):
    id: int
    user_id: int
    grade_name: str
    create_time: Optional[str]

    class Config:
        from_attributes = True


class LicensePlateResponse(BaseModel):
    id: int
    user_id: int
    license_plate: str
    create_time: Optional[str]

    class Config:
        from_attributes = True


# ==================== 品种字典接口 ====================

@router.get("/varieties", response_model=List[VarietyResponse])
def get_varieties(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """获取用户的所有品种"""
    varieties = db.query(CollectVarietyDict).filter(
        CollectVarietyDict.user_id == current_user.id
    ).order_by(CollectVarietyDict.id.asc()).all()

    return [{
        "id": v.id,
        "user_id": v.user_id,
        "variety_name": v.variety_name,
        "create_time": v.create_time.strftime("%Y-%m-%d %H:%M:%S") if v.create_time else None
    } for v in varieties]


@router.post("/varieties", response_model=VarietyResponse)
def create_variety(
    data: VarietyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """创建品种"""
    # 检查是否已存在
    existing = db.query(CollectVarietyDict).filter(
        CollectVarietyDict.user_id == current_user.id,
        CollectVarietyDict.variety_name == data.variety_name
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="该品种已存在")

    variety = CollectVarietyDict(
        user_id=current_user.id,
        variety_name=data.variety_name
    )
    db.add(variety)
    db.commit()
    db.refresh(variety)

    return {
        "id": variety.id,
        "user_id": variety.user_id,
        "variety_name": variety.variety_name,
        "create_time": variety.create_time.strftime("%Y-%m-%d %H:%M:%S") if variety.create_time else None
    }


@router.delete("/varieties/{variety_id}")
def delete_variety(
    variety_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """删除品种"""
    variety = db.query(CollectVarietyDict).filter(
        CollectVarietyDict.id == variety_id,
        CollectVarietyDict.user_id == current_user.id
    ).first()

    if not variety:
        raise HTTPException(status_code=404, detail="品种不存在")

    db.delete(variety)
    db.commit()

    return {"code": 200, "message": "删除成功"}


# ==================== 等级字典接口 ====================

@router.get("/grades", response_model=List[GradeResponse])
def get_grades(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """获取用户的所有等级"""
    grades = db.query(CollectGradeDict).filter(
        CollectGradeDict.user_id == current_user.id
    ).order_by(CollectGradeDict.id.asc()).all()

    return [{
        "id": g.id,
        "user_id": g.user_id,
        "grade_name": g.grade_name,
        "create_time": g.create_time.strftime("%Y-%m-%d %H:%M:%S") if g.create_time else None
    } for g in grades]


@router.post("/grades", response_model=GradeResponse)
def create_grade(
    data: GradeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """创建等级"""
    existing = db.query(CollectGradeDict).filter(
        CollectGradeDict.user_id == current_user.id,
        CollectGradeDict.grade_name == data.grade_name
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="该等级已存在")

    grade = CollectGradeDict(
        user_id=current_user.id,
        grade_name=data.grade_name
    )
    db.add(grade)
    db.commit()
    db.refresh(grade)

    return {
        "id": grade.id,
        "user_id": grade.user_id,
        "grade_name": grade.grade_name,
        "create_time": grade.create_time.strftime("%Y-%m-%d %H:%M:%S") if grade.create_time else None
    }


@router.delete("/grades/{grade_id}")
def delete_grade(
    grade_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """删除等级"""
    grade = db.query(CollectGradeDict).filter(
        CollectGradeDict.id == grade_id,
        CollectGradeDict.user_id == current_user.id
    ).first()

    if not grade:
        raise HTTPException(status_code=404, detail="等级不存在")

    db.delete(grade)
    db.commit()

    return {"code": 200, "message": "删除成功"}


# ==================== 车牌字典接口 ====================

@router.get("/license-plates", response_model=List[LicensePlateResponse])
def get_license_plates(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """获取用户的所有车牌"""
    plates = db.query(CollectLicensePlateDict).filter(
        CollectLicensePlateDict.user_id == current_user.id
    ).order_by(CollectLicensePlateDict.id.asc()).all()

    return [{
        "id": p.id,
        "user_id": p.user_id,
        "license_plate": p.license_plate,
        "create_time": p.create_time.strftime("%Y-%m-%d %H:%M:%S") if p.create_time else None
    } for p in plates]


@router.post("/license-plates", response_model=LicensePlateResponse)
def create_license_plate(
    data: LicensePlateCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """创建车牌"""
    existing = db.query(CollectLicensePlateDict).filter(
        CollectLicensePlateDict.user_id == current_user.id,
        CollectLicensePlateDict.license_plate == data.license_plate
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="该车牌已存在")

    plate = CollectLicensePlateDict(
        user_id=current_user.id,
        license_plate=data.license_plate
    )
    db.add(plate)
    db.commit()
    db.refresh(plate)

    return {
        "id": plate.id,
        "user_id": plate.user_id,
        "license_plate": plate.license_plate,
        "create_time": plate.create_time.strftime("%Y-%m-%d %H:%M:%S") if plate.create_time else None
    }


@router.delete("/license-plates/{plate_id}")
def delete_license_plate(
    plate_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """删除车牌"""
    plate = db.query(CollectLicensePlateDict).filter(
        CollectLicensePlateDict.id == plate_id,
        CollectLicensePlateDict.user_id == current_user.id
    ).first()

    if not plate:
        raise HTTPException(status_code=404, detail="车牌不存在")

    db.delete(plate)
    db.commit()

    return {"code": 200, "message": "删除成功"}


# ==================== 重量采集记录接口 ====================

@router.get("/records")
def get_records(
    page: int = 1,
    size: int = 20,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    license_plate: Optional[str] = None,
    grade_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """获取重量采集记录列表"""
    query = db.query(WeightCollection).filter(WeightCollection.user_id == current_user.id)

    if start_date:
        query = query.filter(WeightCollection.receive_date >= start_date)
    if end_date:
        query = query.filter(WeightCollection.receive_date <= f"{end_date} 23:59:59")
    if license_plate:
        query = query.filter(WeightCollection.license_plate == license_plate)
    if grade_id:
        query = query.filter(WeightCollection.grade_id == grade_id)

    total = query.count()
    records = query.order_by(WeightCollection.receive_date.desc()).offset((page - 1) * size).limit(size).all()

    # 获取品种和等级名称
    varieties = {v.id: v.variety_name for v in db.query(CollectVarietyDict).filter(
        CollectVarietyDict.user_id == current_user.id).all()}
    grades = {g.id: g.grade_name for g in db.query(CollectGradeDict).filter(
        CollectGradeDict.user_id == current_user.id).all()}

    result = []
    for r in records:
        result.append({
            "id": r.id,
            "user_id": r.user_id,
            "receive_date": r.receive_date.strftime("%Y-%m-%d") if r.receive_date else None,
            "license_plate": r.license_plate,
            "variety_id": r.variety_id,
            "variety_name": varieties.get(r.variety_id),
            "grade_id": r.grade_id,
            "grade_name": grades.get(r.grade_id),
            "total_weight": float(r.total_weight) if r.total_weight else 0,
            "photo_url": r.photo_url,
            "create_time": r.create_time.strftime("%Y-%m-%d %H:%M:%S") if r.create_time else None
        })

    return {
        "code": 200,
        "data": result,
        "total": total,
        "page": page,
        "size": size
    }


@router.post("/records")
async def create_record(
    receive_date: str = Form(...),
    license_plate: str = Form(...),
    variety_id: int = Form(...),
    grade_id: int = Form(...),
    total_weight: float = Form(...),
    photo: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """创建重量采集记录（支持文件上传）"""
    try:
        # 验证品种和等级是否存在
        variety = db.query(CollectVarietyDict).filter(
            CollectVarietyDict.id == variety_id,
            CollectVarietyDict.user_id == current_user.id
        ).first()
        if not variety:
            raise HTTPException(status_code=400, detail="品种不存在")

        grade = db.query(CollectGradeDict).filter(
            CollectGradeDict.id == grade_id,
            CollectGradeDict.user_id == current_user.id
        ).first()
        if not grade:
            raise HTTPException(status_code=400, detail="等级不存在")

        # 保存上传的文件
        photo_url = None
        if photo and photo.filename:
            # 确保上传目录存在
            upload_dir = os.path.join(settings.UPLOAD_DIR, "weight_collection", str(current_user.id))
            try:
                os.makedirs(upload_dir, exist_ok=True)
            except OSError as e:
                raise HTTPException(status_code=500, detail=f"创建上传目录失败: {str(e)}")

            # 生成唯一文件名
            ext = os.path.splitext(photo.filename)[1] if photo.filename else '.jpg'
            filename = f"{uuid.uuid4()}{ext}"
            file_path = os.path.join(upload_dir, filename)

            # 保存文件
            try:
                with open(file_path, "wb") as f:
                    shutil.copyfileobj(photo.file, f)
            except Exception as e:
                raise HTTPException(status_code=500, detail=f"保存文件失败: {str(e)}")
            finally:
                await photo.close()

            # 生成访问URL（相对路径）
            photo_url = f"/uploads/weight_collection/{current_user.id}/{filename}"

        record = WeightCollection(
            user_id=current_user.id,
            receive_date=datetime.strptime(receive_date, "%Y-%m-%d"),
            license_plate=license_plate,
            variety_id=variety_id,
            grade_id=grade_id,
            total_weight=total_weight,
            photo_url=photo_url
        )
        db.add(record)
        db.commit()
        db.refresh(record)

        return {
            "id": record.id,
            "user_id": record.user_id,
            "receive_date": record.receive_date.strftime("%Y-%m-%d"),
            "license_plate": record.license_plate,
            "variety_id": record.variety_id,
            "variety_name": variety.variety_name,
            "grade_id": record.grade_id,
            "grade_name": grade.grade_name,
            "total_weight": float(record.total_weight),
            "photo_url": record.photo_url,
            "create_time": record.create_time.strftime("%Y-%m-%d %H:%M:%S") if record.create_time else None
        }
    except HTTPException:
        raise
    except Exception as e:
        import traceback
        print(f"[ERROR] create_record failed: {str(e)}")
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=f"服务器内部错误: {str(e)}")


@router.delete("/records/{record_id}")
def delete_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """删除采集记录"""
    record = db.query(WeightCollection).filter(
        WeightCollection.id == record_id,
        WeightCollection.user_id == current_user.id
    ).first()

    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")

    db.delete(record)
    db.commit()

    return {"code": 200, "message": "删除成功"}
