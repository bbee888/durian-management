from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from decimal import Decimal

class ResponseModel(BaseModel):
    code: int = 200
    message: str = "操作成功"
    data: Optional[Any] = None

class LoginRequest(BaseModel):
    phone: Optional[str] = Field(None, description="商家联系电话")
    username: Optional[str] = Field(None, description="用户名")
    password: str = Field(..., description="密码")

class RegisterRequest(BaseModel):
    username: str = Field(..., description="用户名")
    phone: str = Field(..., description="联系电话")
    password: str = Field(..., min_length=6, description="密码")
    company_name: Optional[str] = Field(None, description="公司名称")
    verification_code: Optional[str] = Field(None, description="验证码")

class ForgetPasswordRequest(BaseModel):
    phone: str = Field(..., description="商家联系电话")
    code: str = Field(..., description="验证码")
    new_pwd: str = Field(..., min_length=6, description="新密码")

class ChangePasswordRequest(BaseModel):
    old_pwd: str = Field(..., description="旧密码")
    new_pwd: str = Field(..., min_length=6, description="新密码")

class UpdateMerchantRequest(BaseModel):
    company_name: Optional[str] = Field(None, description="公司名称")
    contact_name: Optional[str] = Field(None, description="联系人姓名")
    address: Optional[str] = Field(None, description="商家地址")

class MerchantInfo(BaseModel):
    id: int
    company_name: str
    contact_name: str
    contact_phone: str
    address: Optional[str]
    package_type: str
    package_start: str
    package_end: str
    status: int

class DurianAddRequest(BaseModel):
    id: str = Field(..., description="榴莲编号")
    weight: Decimal = Field(..., description="重量")
    grade: str = Field(..., description="等级")
    origin: str = Field(..., description="产地")
    led_ip: Optional[str] = Field(None, description="指示灯模块IP")
    led_port: Optional[str] = Field(None, description="指示灯端口")
    ext_info: Optional[Dict] = Field(None, description="扩展信息")

class DurianUpdateRequest(BaseModel):
    id: str = Field(..., description="榴莲编号")
    weight: Optional[Decimal] = Field(None, description="重量")
    grade: Optional[str] = Field(None, description="等级")
    origin: Optional[str] = Field(None, description="产地")
    led_ip: Optional[str] = Field(None, description="指示灯模块IP")
    led_port: Optional[str] = Field(None, description="指示灯端口")

class DurianDeleteRequest(BaseModel):
    ids: List[str] = Field(..., description="榴莲编号列表")

class DurianInfo(BaseModel):
    id: str
    weight: Decimal
    grade: str
    origin: str
    led_ip: Optional[str]
    led_port: Optional[str]
    is_packed: int
    is_led_on: int
    upload_time: str

class DurianListResponse(BaseModel):
    total: int
    list: List[DurianInfo]

class BatchUploadResponse(BaseModel):
    total: int
    success: int
    fail: int
    fail_msg: List[str]

class PackingMatchRequest(BaseModel):
    batch_id: int = Field(..., description="批次ID")
    size_type: str = Field('large', description="果型大小：large-大果，small-小果")
    max_error: int = Field(500, description="箱内榴莲之间的最大重量差异（克），默认500g，最大1000g。例如：设置500g，表示每箱内最重的榴莲和最轻的榴莲重量差不超过500g")
    box_count: Optional[int] = Field(None, description="每箱数量")
    grade: Optional[str] = Field(None, description="等级筛选")
    origin: Optional[str] = Field(None, description="产地筛选")
    match_rule: Optional[str] = Field(None, description="匹配规则")
    target_min: Optional[float] = Field(None, description="目标最小重量（kg）")
    target_max: Optional[float] = Field(None, description="目标最大重量（kg）")

class PackingMatchResponse(BaseModel):
    packing_id: str
    box_list: List[Dict]

class PackingAdjustRequest(BaseModel):
    packing_id: str = Field(..., description="装箱单编号")
    box_id: str = Field(..., description="箱子编号")
    durian_id: str = Field(..., description="榴莲编号")
    operation: str = Field(..., description="操作类型")
    target_box: Optional[str] = Field(None, description="目标箱子编号")

class PackingResetRequest(BaseModel):
    batch_id: int = Field(..., description="批次ID")

class PackingCompleteRequest(BaseModel):
    packing_id: str = Field(..., description="装箱单编号")
    box_id: Optional[str] = Field(None, description="箱子编号")

class PackingBoxInfo(BaseModel):
    box_id: str
    durian_list: List[Dict]
    box_weight: Decimal
    status: int
    complete_time: Optional[str]

class PackingListResponse(BaseModel):
    total: int
    list: List[Dict]

class PackingDetailResponse(BaseModel):
    box_id: str
    durian_list: List[Dict]
    box_weight: Decimal
    status: int
    complete_time: Optional[str]

class HardwareControlRequest(BaseModel):
    durian_id: str = Field(..., description="榴莲编号")
    status: int = Field(..., description="状态：1-亮灯，0-熄灯")

class HardwareLogResponse(BaseModel):
    total: int
    list: List[Dict]

class OrderCreateRequest(BaseModel):
    package_type: str = Field(..., description="套餐类型")

class OrderCreateResponse(BaseModel):
    order_id: str
    amount: Decimal
    expire_time: str

class OrderListResponse(BaseModel):
    total: int
    list: List[Dict]

class OrderCancelRequest(BaseModel):
    order_id: str = Field(..., description="订单编号")

class SystemLogResponse(BaseModel):
    total: int
    list: List[Dict]


# ==================== 成本核算相关Schema ====================

class CostGradeBase(BaseModel):
    grade_name: str
    pieces: int = 0
    single_weight_kg: float = 0
    buy_price_thb: float = 0
    total_weight_kg: Optional[float] = 0
    total_buy_price_thb: Optional[float] = 0  # 收果总价
    factory_unit_cost_cny: Optional[float] = 0
    factory_unit_price_cny: Optional[float] = 0
    domestic_actual_weight_kg: Optional[float] = 0
    actual_unit_price_cny: Optional[float] = 0


class CostGradeCreate(CostGradeBase):
    pass


class CostGradeResponse(CostGradeBase):
    id: int
    main_id: Optional[int] = None

    class Config:
        from_attributes = True


class CostExpenseBase(BaseModel):
    expense_type: int  # 1-泰国费用, 2-中国费用
    expense_name: str
    unit_price_thb: Optional[float] = 0
    quantity: Optional[int] = 0
    amount_thb: Optional[float] = 0
    amount_cny: float = 0
    remark: Optional[str] = None


class CostExpenseCreate(CostExpenseBase):
    pass


class CostExpenseResponse(CostExpenseBase):
    id: int
    main_id: Optional[int] = None

    class Config:
        from_attributes = True


class CostMainBase(BaseModel):
    cost_name: str = ""
    exchange_rate: float = 4.48
    total_pieces: Optional[int] = 0
    total_weight_kg: Optional[float] = 0
    thai_expense_total_thb: Optional[float] = 0
    thai_expense_total_cny: Optional[float] = 0
    china_expense_total_cny: Optional[float] = 0
    total_cost_cny: Optional[float] = 0
    cost_per_kg_cny: Optional[float] = 0
    status: int = 0


class CostMainCreate(CostMainBase):
    grades: Optional[List[CostGradeBase]] = []
    expenses: Optional[List[CostExpenseBase]] = []


class CostMainUpdate(CostMainBase):
    grades: Optional[List[CostGradeBase]] = None
    expenses: Optional[List[CostExpenseBase]] = None


class CostMainResponse(CostMainBase):
    id: int
    user_id: Optional[int] = None
    grades: Optional[List[CostGradeResponse]] = []
    expenses: Optional[List[CostExpenseResponse]] = []
    created_at: Optional[str] = None

    class Config:
        from_attributes = True


class CostMainListResponse(BaseModel):
    total: int
    list: List[CostMainResponse]
