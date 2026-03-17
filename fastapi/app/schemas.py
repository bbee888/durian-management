from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from decimal import Decimal

class ResponseModel(BaseModel):
    code: int = 200
    message: str = "操作成功"
    data: Optional[Any] = None

class LoginRequest(BaseModel):
    phone: str = Field(..., description="商家联系电话")
    password: str = Field(..., description="密码")

class RegisterRequest(BaseModel):
    merchant_name: str = Field(..., description="商家名称")
    contact_name: str = Field(..., description="联系人姓名")
    phone: str = Field(..., description="联系电话")
    password: str = Field(..., min_length=6, description="密码")
    address: Optional[str] = Field(None, description="商家地址")

class ForgetPasswordRequest(BaseModel):
    phone: str = Field(..., description="商家联系电话")
    code: str = Field(..., description="验证码")
    new_pwd: str = Field(..., min_length=6, description="新密码")

class ChangePasswordRequest(BaseModel):
    old_pwd: str = Field(..., description="旧密码")
    new_pwd: str = Field(..., min_length=6, description="新密码")

class UpdateMerchantRequest(BaseModel):
    merchant_name: Optional[str] = Field(None, description="商家名称")
    contact_name: Optional[str] = Field(None, description="联系人姓名")
    address: Optional[str] = Field(None, description="商家地址")

class MerchantInfo(BaseModel):
    id: int
    merchant_name: str
    contact_name: str
    phone: str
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
    box_count: Optional[int] = Field(6, description="每箱数量")
    grade: Optional[str] = Field(None, description="等级筛选")
    origin: Optional[str] = Field(None, description="产地筛选")
    match_rule: Optional[str] = Field(None, description="匹配规则")

class PackingMatchResponse(BaseModel):
    packing_id: str
    box_list: List[Dict]

class PackingAdjustRequest(BaseModel):
    packing_id: str = Field(..., description="装箱单编号")
    box_id: str = Field(..., description="箱子编号")
    durian_id: str = Field(..., description="榴莲编号")
    operation: str = Field(..., description="操作类型")
    target_box: Optional[str] = Field(None, description="目标箱子编号")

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
