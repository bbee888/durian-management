from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import datetime
from app.database import get_db
from app.models import User, CostMain, CostGrade, CostExpense
from app.schemas import (
    ResponseModel, 
    CostMainCreate, 
    CostMainUpdate, 
    CostMainResponse,
    CostGradeCreate,
    CostGradeResponse,
    CostExpenseCreate,
    CostExpenseResponse
)
from app.dependencies import get_current_user

router = APIRouter(prefix="/cost-accounting", tags=["成本核算"])


# ==================== 成本核算主表接口 ====================

@router.get("/", response_model=ResponseModel)
def get_cost_list(
    page: int = 1,
    size: int = 20,
    status: Optional[int] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取成本核算列表"""
    query = db.query(CostMain).filter(CostMain.user_id == current_user.id)
    
    if status is not None:
        query = query.filter(CostMain.status == status)
    
    total = query.count()
    cost_list = query.order_by(CostMain.create_at.desc()).offset((page - 1) * size).limit(size).all()
    
    result = []
    for cost in cost_list:
        result.append(CostMainResponse(
            id=cost.id,
            user_id=cost.user_id,
            cost_name=cost.cost_name,
            exchange_rate=float(cost.exchange_rate) if cost.exchange_rate else 4.48,
            total_pieces=cost.total_pieces,
            total_weight_kg=float(cost.total_weight_kg) if cost.total_weight_kg else 0,
            thai_expense_total_thb=float(cost.thai_expense_total_thb) if cost.thai_expense_total_thb else 0,
            thai_expense_total_cny=float(cost.thai_expense_total_cny) if cost.thai_expense_total_cny else 0,
            china_expense_total_cny=float(cost.china_expense_total_cny) if cost.china_expense_total_cny else 0,
            total_cost_cny=float(cost.total_cost_cny) if cost.total_cost_cny else 0,
            cost_per_kg_cny=float(cost.cost_per_kg_cny) if cost.cost_per_kg_cny else 0,
            status=cost.status,
            grades=[CostGradeResponse(
                id=g.id,
                main_id=g.main_id,
                grade_name=g.grade_name,
                pieces=g.pieces,
                single_weight_kg=float(g.single_weight_kg) if g.single_weight_kg else 0,
                buy_price_thb=float(g.buy_price_thb) if g.buy_price_thb else 0,
                total_weight_kg=float(g.total_weight_kg) if g.total_weight_kg else 0,
                total_buy_price_thb=float(g.total_buy_price_thb) if g.total_buy_price_thb else 0,
                factory_unit_cost_cny=float(g.factory_unit_cost_cny) if g.factory_unit_cost_cny else 0,
                factory_unit_price_cny=float(g.factory_unit_price_cny) if g.factory_unit_price_cny else 0,
                domestic_actual_weight_kg=float(g.domestic_actual_weight_kg) if g.domestic_actual_weight_kg else 0,
                actual_unit_price_cny=float(g.actual_unit_price_cny) if g.actual_unit_price_cny else 0
            ) for g in cost.grades],
            expenses=[CostExpenseResponse(
                id=e.id,
                main_id=e.main_id,
                expense_type=e.expense_type,
                expense_name=e.expense_name,
                unit_price_thb=float(e.unit_price_thb) if e.unit_price_thb else 0,
                quantity=e.quantity or 0,
                amount_thb=float(e.amount_thb) if e.amount_thb else 0,
                amount_cny=float(e.amount_cny) if e.amount_cny else 0,
                remark=e.remark
            ) for e in cost.expenses],
            created_at=cost.create_at.strftime("%Y-%m-%d %H:%M:%S") if cost.create_at else None
        ))
    
    return ResponseModel(
        code=200,
        message="查询成功",
        data={"total": total, "list": result}
    )


@router.get("/{cost_id}", response_model=ResponseModel)
def get_cost_by_id(
    cost_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """获取成本核算详情"""
    cost = db.query(CostMain).filter(
        CostMain.id == cost_id,
        CostMain.user_id == current_user.id
    ).first()
    
    if not cost:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="成本核算不存在"
        )
    
    return ResponseModel(
        code=200,
        message="查询成功",
        data=CostMainResponse(
            id=cost.id,
            user_id=cost.user_id,
            cost_name=cost.cost_name,
            exchange_rate=float(cost.exchange_rate) if cost.exchange_rate else 4.48,
            total_pieces=cost.total_pieces,
            total_weight_kg=float(cost.total_weight_kg) if cost.total_weight_kg else 0,
            thai_expense_total_thb=float(cost.thai_expense_total_thb) if cost.thai_expense_total_thb else 0,
            thai_expense_total_cny=float(cost.thai_expense_total_cny) if cost.thai_expense_total_cny else 0,
            china_expense_total_cny=float(cost.china_expense_total_cny) if cost.china_expense_total_cny else 0,
            total_cost_cny=float(cost.total_cost_cny) if cost.total_cost_cny else 0,
            cost_per_kg_cny=float(cost.cost_per_kg_cny) if cost.cost_per_kg_cny else 0,
            status=cost.status,
            grades=[CostGradeResponse(
                id=g.id,
                main_id=g.main_id,
                grade_name=g.grade_name,
                pieces=g.pieces,
                single_weight_kg=float(g.single_weight_kg) if g.single_weight_kg else 0,
                buy_price_thb=float(g.buy_price_thb) if g.buy_price_thb else 0,
                total_weight_kg=float(g.total_weight_kg) if g.total_weight_kg else 0,
                total_buy_price_thb=float(g.total_buy_price_thb) if g.total_buy_price_thb else 0,
                factory_unit_cost_cny=float(g.factory_unit_cost_cny) if g.factory_unit_cost_cny else 0,
                factory_unit_price_cny=float(g.factory_unit_price_cny) if g.factory_unit_price_cny else 0,
                domestic_actual_weight_kg=float(g.domestic_actual_weight_kg) if g.domestic_actual_weight_kg else 0,
                actual_unit_price_cny=float(g.actual_unit_price_cny) if g.actual_unit_price_cny else 0
            ) for g in cost.grades],
            expenses=[CostExpenseResponse(
                id=e.id,
                main_id=e.main_id,
                expense_type=e.expense_type,
                expense_name=e.expense_name,
                unit_price_thb=float(e.unit_price_thb) if e.unit_price_thb else 0,
                quantity=e.quantity or 0,
                amount_thb=float(e.amount_thb) if e.amount_thb else 0,
                amount_cny=float(e.amount_cny) if e.amount_cny else 0,
                remark=e.remark
            ) for e in cost.expenses],
            created_at=cost.create_at.strftime("%Y-%m-%d %H:%M:%S") if cost.create_at else None
        )
    )


@router.post("/", response_model=ResponseModel)
def create_cost(
    data: CostMainCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """创建成本核算"""
    # 创建主表
    cost_main = CostMain(
        user_id=current_user.id,
        cost_name=data.cost_name or f"成本核算 {datetime.now().strftime('%Y-%m-%d')}",
        exchange_rate=data.exchange_rate or 4.48,
        total_pieces=data.total_pieces or 0,
        total_weight_kg=data.total_weight_kg or 0,
        thai_expense_total_thb=data.thai_expense_total_thb or 0,
        thai_expense_total_cny=data.thai_expense_total_cny or 0,
        china_expense_total_cny=data.china_expense_total_cny or 0,
        total_cost_cny=data.total_cost_cny or 0,
        cost_per_kg_cny=data.cost_per_kg_cny or 0,
        status=data.status or 0
    )
    db.add(cost_main)
    db.flush()
    
    # 添加级别数据
    if data.grades:
        for grade_data in data.grades:
            grade = CostGrade(
                main_id=cost_main.id,
                grade_name=grade_data.grade_name,
                pieces=grade_data.pieces or 0,
                single_weight_kg=grade_data.single_weight_kg or 0,
                buy_price_thb=grade_data.buy_price_thb or 0,
                total_weight_kg=grade_data.total_weight_kg or 0,
                total_buy_price_thb=grade_data.total_buy_price_thb or 0,
                factory_unit_cost_cny=grade_data.factory_unit_cost_cny or 0,
                factory_unit_price_cny=grade_data.factory_unit_price_cny or 0,
                domestic_actual_weight_kg=grade_data.domestic_actual_weight_kg or 0,
                actual_unit_price_cny=grade_data.actual_unit_price_cny or 0
            )
            db.add(grade)
    
    # 添加费用数据
    if data.expenses:
        for expense_data in data.expenses:
            expense = CostExpense(
                main_id=cost_main.id,
                expense_type=expense_data.expense_type,
                expense_name=expense_data.expense_name,
                unit_price_thb=expense_data.unit_price_thb or 0,
                quantity=expense_data.quantity or 0,
                amount_thb=expense_data.amount_thb or 0,
                amount_cny=expense_data.amount_cny or 0,
                remark=expense_data.remark
            )
            db.add(expense)
    
    db.commit()
    db.refresh(cost_main)
    
    return ResponseModel(
        code=200,
        message="创建成功",
        data=CostMainResponse(
            id=cost_main.id,
            user_id=cost_main.user_id,
            cost_name=cost_main.cost_name,
            exchange_rate=float(cost_main.exchange_rate) if cost_main.exchange_rate else 4.48,
            status=cost_main.status,
            created_at=cost_main.create_at.strftime("%Y-%m-%d %H:%M:%S") if cost_main.create_at else None
        )
    )


@router.put("/{cost_id}", response_model=ResponseModel)
def update_cost(
    cost_id: int,
    data: CostMainUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """更新成本核算"""
    cost = db.query(CostMain).filter(
        CostMain.id == cost_id,
        CostMain.user_id == current_user.id
    ).first()
    
    if not cost:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="成本核算不存在"
        )
    
    # 更新主表
    if data.cost_name is not None:
        cost.cost_name = data.cost_name
    if data.exchange_rate is not None:
        cost.exchange_rate = data.exchange_rate
    if data.total_pieces is not None:
        cost.total_pieces = data.total_pieces
    if data.total_weight_kg is not None:
        cost.total_weight_kg = data.total_weight_kg
    if data.thai_expense_total_thb is not None:
        cost.thai_expense_total_thb = data.thai_expense_total_thb
    if data.thai_expense_total_cny is not None:
        cost.thai_expense_total_cny = data.thai_expense_total_cny
    if data.china_expense_total_cny is not None:
        cost.china_expense_total_cny = data.china_expense_total_cny
    if data.total_cost_cny is not None:
        cost.total_cost_cny = data.total_cost_cny
    if data.cost_per_kg_cny is not None:
        cost.cost_per_kg_cny = data.cost_per_kg_cny
    if data.status is not None:
        cost.status = data.status
    
    # 更新级别数据（先删除旧的，再添加新的）
    if data.grades is not None:
        db.query(CostGrade).filter(CostGrade.main_id == cost_id).delete()
        for grade_data in data.grades:
            grade = CostGrade(
                main_id=cost_id,
                grade_name=grade_data.grade_name,
                pieces=grade_data.pieces or 0,
                single_weight_kg=grade_data.single_weight_kg or 0,
                buy_price_thb=grade_data.buy_price_thb or 0,
                total_weight_kg=grade_data.total_weight_kg or 0,
                total_buy_price_thb=grade_data.total_buy_price_thb or 0,
                factory_unit_cost_cny=grade_data.factory_unit_cost_cny or 0,
                factory_unit_price_cny=grade_data.factory_unit_price_cny or 0,
                domestic_actual_weight_kg=grade_data.domestic_actual_weight_kg or 0,
                actual_unit_price_cny=grade_data.actual_unit_price_cny or 0
            )
            db.add(grade)
    
    # 更新费用数据（先删除旧的，再添加新的）
    if data.expenses is not None:
        db.query(CostExpense).filter(CostExpense.main_id == cost_id).delete()
        for expense_data in data.expenses:
            expense = CostExpense(
                main_id=cost_id,
                expense_type=expense_data.expense_type,
                expense_name=expense_data.expense_name,
                unit_price_thb=expense_data.unit_price_thb or 0,
                quantity=expense_data.quantity or 0,
                amount_thb=expense_data.amount_thb or 0,
                amount_cny=expense_data.amount_cny or 0,
                remark=expense_data.remark
            )
            db.add(expense)
    
    db.commit()
    db.refresh(cost)
    
    return ResponseModel(
        code=200,
        message="更新成功",
        data=CostMainResponse(
            id=cost.id,
            user_id=cost.user_id,
            cost_name=cost.cost_name,
            exchange_rate=float(cost.exchange_rate) if cost.exchange_rate else 4.48,
            status=cost.status,
            created_at=cost.create_at.strftime("%Y-%m-%d %H:%M:%S") if cost.create_at else None
        )
    )


@router.delete("/{cost_id}", response_model=ResponseModel)
def delete_cost(
    cost_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """删除成本核算"""
    cost = db.query(CostMain).filter(
        CostMain.id == cost_id,
        CostMain.user_id == current_user.id
    ).first()
    
    if not cost:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="成本核算不存在"
        )
    
    # 删除时会级联删除关联的 grades 和 expenses
    db.delete(cost)
    db.commit()
    
    return ResponseModel(
        code=200,
        message="删除成功",
        data=None
    )


@router.post("/{cost_id}/submit", response_model=ResponseModel)
def submit_cost(
    cost_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """提交成本核算"""
    cost = db.query(CostMain).filter(
        CostMain.id == cost_id,
        CostMain.user_id == current_user.id
    ).first()
    
    if not cost:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="成本核算不存在"
        )
    
    cost.status = 1  # 已提交
    db.commit()
    
    return ResponseModel(
        code=200,
        message="提交成功",
        data=None
    )


# ==================== 级别管理接口 ====================

@router.post("/{cost_id}/grades", response_model=ResponseModel)
def add_grade(
    cost_id: int,
    data: CostGradeCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """添加级别"""
    cost = db.query(CostMain).filter(
        CostMain.id == cost_id,
        CostMain.user_id == current_user.id
    ).first()
    
    if not cost:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="成本核算不存在"
        )
    
    grade = CostGrade(
        main_id=cost_id,
        grade_name=data.grade_name,
        pieces=data.pieces or 0,
        single_weight_kg=data.single_weight_kg or 0,
        buy_price_thb=data.buy_price_thb or 0,
        total_weight_kg=data.total_weight_kg or 0,
        total_buy_price_thb=data.total_buy_price_thb or 0,
        factory_unit_cost_cny=data.factory_unit_cost_cny or 0,
        factory_unit_price_cny=data.factory_unit_price_cny or 0,
        domestic_actual_weight_kg=data.domestic_actual_weight_kg or 0,
        actual_unit_price_cny=data.actual_unit_price_cny or 0
    )
    db.add(grade)
    db.commit()
    db.refresh(grade)
    
    return ResponseModel(
        code=200,
        message="添加成功",
        data=CostGradeResponse(
            id=grade.id,
            main_id=grade.main_id,
            grade_name=grade.grade_name,
            pieces=grade.pieces,
            single_weight_kg=float(grade.single_weight_kg) if grade.single_weight_kg else 0,
            buy_price_thb=float(grade.buy_price_thb) if grade.buy_price_thb else 0,
            total_weight_kg=float(grade.total_weight_kg) if grade.total_weight_kg else 0,
            total_buy_price_thb=float(grade.total_buy_price_thb) if grade.total_buy_price_thb else 0,
            factory_unit_cost_cny=float(grade.factory_unit_cost_cny) if grade.factory_unit_cost_cny else 0,
            factory_unit_price_cny=float(grade.factory_unit_price_cny) if grade.factory_unit_price_cny else 0,
            domestic_actual_weight_kg=float(grade.domestic_actual_weight_kg) if grade.domestic_actual_weight_kg else 0,
            actual_unit_price_cny=float(grade.actual_unit_price_cny) if grade.actual_unit_price_cny else 0
        )
    )


@router.put("/{cost_id}/grades/{grade_id}", response_model=ResponseModel)
def update_grade(
    cost_id: int,
    grade_id: int,
    data: CostGradeCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """更新级别"""
    cost = db.query(CostMain).filter(
        CostMain.id == cost_id,
        CostMain.user_id == current_user.id
    ).first()
    
    if not cost:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="成本核算不存在"
        )
    
    grade = db.query(CostGrade).filter(
        CostGrade.id == grade_id,
        CostGrade.main_id == cost_id
    ).first()
    
    if not grade:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="级别不存在"
        )
    
    grade.grade_name = data.grade_name
    grade.pieces = data.pieces or 0
    grade.single_weight_kg = data.single_weight_kg or 0
    grade.buy_price_thb = data.buy_price_thb or 0
    grade.total_weight_kg = data.total_weight_kg or 0
    grade.total_buy_price_thb = data.total_buy_price_thb or 0
    grade.factory_unit_cost_cny = data.factory_unit_cost_cny or 0
    grade.factory_unit_price_cny = data.factory_unit_price_cny or 0
    grade.domestic_actual_weight_kg = data.domestic_actual_weight_kg or 0
    grade.actual_unit_price_cny = data.actual_unit_price_cny or 0
    
    db.commit()
    db.refresh(grade)
    
    return ResponseModel(
        code=200,
        message="更新成功",
        data=CostGradeResponse(
            id=grade.id,
            main_id=grade.main_id,
            grade_name=grade.grade_name,
            pieces=grade.pieces,
            single_weight_kg=float(grade.single_weight_kg) if grade.single_weight_kg else 0,
            buy_price_thb=float(grade.buy_price_thb) if grade.buy_price_thb else 0,
            total_weight_kg=float(grade.total_weight_kg) if grade.total_weight_kg else 0,
            total_buy_price_thb=float(grade.total_buy_price_thb) if grade.total_buy_price_thb else 0,
            factory_unit_cost_cny=float(grade.factory_unit_cost_cny) if grade.factory_unit_cost_cny else 0,
            factory_unit_price_cny=float(grade.factory_unit_price_cny) if grade.factory_unit_price_cny else 0,
            domestic_actual_weight_kg=float(grade.domestic_actual_weight_kg) if grade.domestic_actual_weight_kg else 0,
            actual_unit_price_cny=float(grade.actual_unit_price_cny) if grade.actual_unit_price_cny else 0
        )
    )


@router.delete("/{cost_id}/grades/{grade_id}", response_model=ResponseModel)
def delete_grade(
    cost_id: int,
    grade_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """删除级别"""
    cost = db.query(CostMain).filter(
        CostMain.id == cost_id,
        CostMain.user_id == current_user.id
    ).first()
    
    if not cost:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="成本核算不存在"
        )
    
    grade = db.query(CostGrade).filter(
        CostGrade.id == grade_id,
        CostGrade.main_id == cost_id
    ).first()
    
    if not grade:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="级别不存在"
        )
    
    db.delete(grade)
    db.commit()
    
    return ResponseModel(
        code=200,
        message="删除成功",
        data=None
    )


# ==================== 费用管理接口 ====================

@router.post("/{cost_id}/expenses", response_model=ResponseModel)
def add_expense(
    cost_id: int,
    data: CostExpenseCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """添加费用"""
    cost = db.query(CostMain).filter(
        CostMain.id == cost_id,
        CostMain.user_id == current_user.id
    ).first()
    
    if not cost:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="成本核算不存在"
        )
    
    expense = CostExpense(
        main_id=cost_id,
        expense_type=data.expense_type,
        expense_name=data.expense_name,
        unit_price_thb=data.unit_price_thb or 0,
        quantity=data.quantity or 0,
        amount_thb=data.amount_thb or 0,
        amount_cny=data.amount_cny or 0,
        remark=data.remark
    )
    db.add(expense)
    db.commit()
    db.refresh(expense)
    
    return ResponseModel(
        code=200,
        message="添加成功",
        data=CostExpenseResponse(
            id=expense.id,
            main_id=expense.main_id,
            expense_type=expense.expense_type,
            expense_name=expense.expense_name,
            unit_price_thb=float(expense.unit_price_thb) if expense.unit_price_thb else 0,
            quantity=expense.quantity or 0,
            amount_thb=float(expense.amount_thb) if expense.amount_thb else 0,
            amount_cny=float(expense.amount_cny) if expense.amount_cny else 0,
            remark=expense.remark
        )
    )


@router.put("/{cost_id}/expenses/{expense_id}", response_model=ResponseModel)
def update_expense(
    cost_id: int,
    expense_id: int,
    data: CostExpenseCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """更新费用"""
    cost = db.query(CostMain).filter(
        CostMain.id == cost_id,
        CostMain.user_id == current_user.id
    ).first()
    
    if not cost:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="成本核算不存在"
        )
    
    expense = db.query(CostExpense).filter(
        CostExpense.id == expense_id,
        CostExpense.main_id == cost_id
    ).first()
    
    if not expense:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="费用不存在"
        )
    
    expense.expense_type = data.expense_type
    expense.expense_name = data.expense_name
    expense.unit_price_thb = data.unit_price_thb or 0
    expense.quantity = data.quantity or 0
    expense.amount_thb = data.amount_thb or 0
    expense.amount_cny = data.amount_cny or 0
    expense.remark = data.remark
    
    db.commit()
    db.refresh(expense)
    
    return ResponseModel(
        code=200,
        message="更新成功",
        data=CostExpenseResponse(
            id=expense.id,
            main_id=expense.main_id,
            expense_type=expense.expense_type,
            expense_name=expense.expense_name,
            unit_price_thb=float(expense.unit_price_thb) if expense.unit_price_thb else 0,
            quantity=expense.quantity or 0,
            amount_thb=float(expense.amount_thb) if expense.amount_thb else 0,
            amount_cny=float(expense.amount_cny) if expense.amount_cny else 0,
            remark=expense.remark
        )
    )


@router.delete("/{cost_id}/expenses/{expense_id}", response_model=ResponseModel)
def delete_expense(
    cost_id: int,
    expense_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """删除费用"""
    cost = db.query(CostMain).filter(
        CostMain.id == cost_id,
        CostMain.user_id == current_user.id
    ).first()
    
    if not cost:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="成本核算不存在"
        )
    
    expense = db.query(CostExpense).filter(
        CostExpense.id == expense_id,
        CostExpense.main_id == cost_id
    ).first()
    
    if not expense:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="费用不存在"
        )
    
    db.delete(expense)
    db.commit()
    
    return ResponseModel(
        code=200,
        message="删除成功",
        data=None
    )
