from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, DECIMAL, ForeignKey, Index, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    company_name = Column(String(100), nullable=False)
    contact_name = Column(String(50))
    contact_phone = Column(String(20))
    company_address = Column(String(255))
    account_status = Column(Integer, default=1)
    created_at = Column(DateTime, default=func.now())
    
    subscriptions = relationship("Subscription", back_populates="user")
    sorting_batches = relationship("SortingBatch", back_populates="user")
    operation_logs = relationship("OperationLog", back_populates="user")

class SubscriptionPlan(Base):
    """套餐定义表（由管理员后台维护）"""
    __tablename__ = "subscription_plans"

    id = Column(Integer, primary_key=True, autoincrement=True)
    plan_code = Column(String(50), nullable=False, unique=True, comment='套餐代码：free, pro, enterprise')
    name = Column(String(100), nullable=False, comment='显示名称：专业版')
    description = Column(Text, comment='详细说明')
    max_batches_per_month = Column(Integer, default=0, comment='0=无限制')
    max_durians_per_batch = Column(Integer, default=0, comment='0=无限制')
    features = Column(JSON, comment='{"mqtt":true, "custom_dict":false, "export_excel":true}')
    price = Column(DECIMAL(10, 2), default=0.00, comment='月费（单位：元）')
    is_active = Column(Boolean, default=True, comment='是否可被新用户选择')
    sort_order = Column(Integer, default=0)
    created_at = Column(DateTime, default=func.now())

    __table_args__ = (
        Index('idx_code', 'plan_code'),
        Index('idx_active', 'is_active'),
    )


class Subscription(Base):
    """用户订阅记录表"""
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    plan_id = Column(Integer, ForeignKey("subscription_plans.id"), nullable=False, comment='引用 subscription_plans.id')
    plan_code = Column(String(50), nullable=False, comment='冗余存储，便于查询')

    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    status = Column(Integer, default=1, comment='1=有效, 0=过期, 2=取消, 3=试用')

    # 可选覆盖字段（用于促销/定制）
    override_features = Column(JSON, comment='临时覆盖套餐功能')
    override_max_batches = Column(Integer, default=None, comment='若非NULL，则覆盖套餐默认值')

    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    user = relationship("User", back_populates="subscriptions")
    plan = relationship("SubscriptionPlan")

    __table_args__ = (
        Index('idx_user_status', 'user_id', 'status'),
        Index('idx_end_time', 'end_time'),
    )


class SortingBatch(Base):
    __tablename__ = "sorting_batches"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    batch_no = Column(String(50), unique=True, nullable=False)
    fruit_type = Column(String(20), default='A')
    origin = Column(String(100))
    total_count = Column(Integer, default=0)
    status = Column(Integer, default=1)
    created_at = Column(DateTime, default=func.now())
    
    user = relationship("User", back_populates="sorting_batches")
    durians = relationship("Durian", back_populates="batch")
    packing_groups = relationship("PackingGroup", back_populates="batch")

class Durian(Base):
    __tablename__ = "durians"

    id = Column(Integer, primary_key=True, autoincrement=True)
    batch_id = Column(Integer, ForeignKey("sorting_batches.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    serial_no = Column(String(50), nullable=False)
    weight = Column(DECIMAL(5, 2), nullable=False)
    current_slot_code = Column(String(50))
    status = Column(Integer, default=1)
    group_id = Column(Integer, ForeignKey("packing_groups.id", ondelete="SET NULL"))
    is_locked = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now())

    batch = relationship("SortingBatch", back_populates="durians")
    packing_group = relationship("PackingGroup", back_populates="durians")

    __table_args__ = (
        Index('idx_batch_status', 'batch_id', 'status'),
        Index('idx_weight', 'weight'),
        Index('idx_slot', 'current_slot_code'),
    )

class PackingGroup(Base):
    __tablename__ = "packing_groups"

    id = Column(Integer, primary_key=True, autoincrement=True)
    batch_id = Column(Integer, ForeignKey("sorting_batches.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    group_no = Column(Integer, nullable=False)
    target_weight_min = Column(DECIMAL(5, 2), default=17.80)
    target_weight_max = Column(DECIMAL(5, 2), default=18.20)
    actual_weight = Column(DECIMAL(5, 2), nullable=False)
    count = Column(Integer, nullable=False)
    priority_score = Column(Integer, default=0)
    light_color = Column(String(10), default='red')
    is_packed = Column(Boolean, default=False)
    packed_at = Column(DateTime)
    calculation_round = Column(Integer, default=1)
    residual_reason = Column(String(100))
    created_at = Column(DateTime, default=func.now())

    batch = relationship("SortingBatch", back_populates="packing_groups")
    durians = relationship("Durian", back_populates="packing_group")

    __table_args__ = (
        Index('idx_batch_group', 'batch_id', 'group_no'),
    )

class HardwareDevice(Base):
    __tablename__ = "hardware_devices"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    device_id = Column(String(50), unique=True, nullable=False)
    shelf_name = Column(String(50))
    layer_num = Column(Integer)
    slot_range_start = Column(String(10))
    slot_range_end = Column(String(10))
    is_online = Column(Boolean, default=False)
    last_heartbeat = Column(DateTime, default=func.now(), onupdate=func.now())

class OperationLog(Base):
    __tablename__ = "operation_logs"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    action = Column(String(50))
    details = Column(JSON)
    created_at = Column(DateTime, default=func.now())
    
    user = relationship("User", back_populates="operation_logs")

class Order(Base):
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    order_id = Column(String(50), unique=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    package_type = Column(String(50), nullable=False)
    amount = Column(DECIMAL(10, 2), nullable=False)
    pay_type = Column(String(20))
    status = Column(Integer, default=0)
    expire_time = Column(DateTime)
    pay_time = Column(DateTime)
    created_at = Column(DateTime, default=func.now())

class HardwareLog(Base):
    __tablename__ = "hardware_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    durian_id = Column(String(50))
    led_ip = Column(String(50))
    led_port = Column(String(10))
    operation = Column(String(10))
    status = Column(Integer)
    create_time = Column(DateTime, default=func.now())


# ==================== 管理员相关模型 ====================

class Admin(Base):
    __tablename__ = "admins"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    real_name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True)
    phone = Column(String(20))
    role_id = Column(Integer, ForeignKey("admin_roles.id"), default=1)
    is_active = Column(Boolean, default=True)
    last_login_at = Column(DateTime)
    created_at = Column(DateTime, default=func.now())

    role = relationship("AdminRole", back_populates="admins")

    __table_args__ = (
        Index('idx_username', 'username'),
        Index('idx_role', 'role_id'),
    )


class AdminRole(Base):
    __tablename__ = "admin_roles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), unique=True, nullable=False)
    code = Column(String(50), unique=True, nullable=False)
    description = Column(String(255))
    is_system = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now())

    admins = relationship("Admin", back_populates="role")
    permissions = relationship("AdminPermission", secondary="role_permissions", back_populates="roles")


class AdminPermission(Base):
    __tablename__ = "admin_permissions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    code = Column(String(100), unique=True, nullable=False)
    category = Column(String(50), nullable=False)
    created_at = Column(DateTime, default=func.now())

    roles = relationship("AdminRole", secondary="role_permissions", back_populates="permissions")


class RolePermission(Base):
    __tablename__ = "role_permissions"

    role_id = Column(Integer, ForeignKey("admin_roles.id", ondelete="CASCADE"), primary_key=True)
    permission_id = Column(Integer, ForeignKey("admin_permissions.id", ondelete="CASCADE"), primary_key=True)


class SystemDict(Base):
    __tablename__ = "system_dicts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    type = Column(String(50), nullable=False)
    code = Column(String(50), nullable=False)
    name = Column(String(100), nullable=False)
    sort_order = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=func.now())

    __table_args__ = (
        Index('idx_type', 'type'),
    )


class SystemMessage(Base):
    __tablename__ = "system_messages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(100), nullable=False)
    content = Column(Text, nullable=False)
    target_type = Column(Integer, default=0)
    target_user_ids = Column(JSON)
    is_read_by_all = Column(Boolean, default=False)
    created_by = Column(Integer, ForeignKey("admins.id"))
    created_at = Column(DateTime, default=func.now())

    __table_args__ = (
        Index('idx_created_at', 'created_at'),
    )


class AdminOperationLog(Base):
    __tablename__ = "admin_operation_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    admin_id = Column(Integer, ForeignKey("admins.id"), nullable=False)
    admin_name = Column(String(50), nullable=False)
    action = Column(String(100), nullable=False)
    target_type = Column(String(50))
    target_id = Column(String(50))
    details = Column(JSON)
    ip_address = Column(String(45))
    created_at = Column(DateTime, default=func.now())

    __table_args__ = (
        Index('idx_admin', 'admin_id'),
        Index('idx_action', 'action'),
        Index('idx_created_at', 'created_at'),
    )


class UserMessageRead(Base):
    """用户消息阅读记录表"""
    __tablename__ = "user_message_reads"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    message_id = Column(Integer, ForeignKey("system_messages.id"), nullable=False)
    is_read = Column(Boolean, default=False)
    read_at = Column(DateTime)
    created_at = Column(DateTime, default=func.now())

    __table_args__ = (
        Index('idx_user_message', 'user_id', 'message_id', unique=True),
        Index('idx_read', 'is_read'),
    )


# ==================== 成本核算相关模型 ====================

class CostMain(Base):
    """成本核算主表"""
    __tablename__ = "cost_main"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    cost_name = Column(String(100))
    exchange_rate = Column(DECIMAL(10, 4), default=4.48)
    total_pieces = Column(Integer, default=0)
    total_weight_kg = Column(DECIMAL(10, 2), default=0)
    thai_expense_total_thb = Column(DECIMAL(15, 2), default=0)
    thai_expense_total_cny = Column(DECIMAL(15, 2), default=0)
    china_expense_total_cny = Column(DECIMAL(15, 2), default=0)
    total_cost_cny = Column(DECIMAL(15, 2), default=0)
    cost_per_kg_cny = Column(DECIMAL(10, 2), default=0)
    status = Column(Integer, default=1)  # 0-草稿, 1-已提交
    create_at = Column(DateTime, default=func.now())

    user = relationship("User")
    grades = relationship("CostGrade", back_populates="main", cascade="all, delete-orphan")
    expenses = relationship("CostExpense", back_populates="main", cascade="all, delete-orphan")

    __table_args__ = (
        Index('idx_cost_user', 'user_id'),
        Index('idx_cost_status', 'status'),
    )


class CostGrade(Base):
    """成本核算级别表"""
    __tablename__ = "cost_grade"

    id = Column(Integer, primary_key=True, autoincrement=True)
    main_id = Column(Integer, ForeignKey("cost_main.id", ondelete="CASCADE"), nullable=False)
    grade_name = Column(String(50), nullable=False)
    pieces = Column(Integer, default=0)
    single_weight_kg = Column(DECIMAL(10, 2), default=0)
    buy_price_thb = Column(DECIMAL(10, 2), default=0)
    total_weight_kg = Column(DECIMAL(10, 2), default=0)
    total_buy_price_thb = Column(DECIMAL(10, 2), default=0)  # 收果总价
    factory_unit_cost_cny = Column(DECIMAL(10, 2), default=0)
    factory_unit_price_cny = Column(DECIMAL(10, 2), default=0)
    domestic_actual_weight_kg = Column(DECIMAL(10, 2), default=0)
    actual_unit_price_cny = Column(DECIMAL(10, 2), default=0)

    main = relationship("CostMain", back_populates="grades")

    __table_args__ = (
        Index('idx_grade_main', 'main_id'),
    )


class CostExpense(Base):
    """成本核算费用明细表"""
    __tablename__ = "cost_expense"

    id = Column(Integer, primary_key=True, autoincrement=True)
    main_id = Column(Integer, ForeignKey("cost_main.id", ondelete="CASCADE"), nullable=False)
    expense_type = Column(Integer, nullable=False)  # 1-泰国费用, 2-中国费用
    expense_name = Column(String(100), nullable=False)
    unit_price_thb = Column(DECIMAL(10, 2), default=0)
    quantity = Column(Integer, default=1)
    amount_thb = Column(DECIMAL(15, 2), default=0)
    amount_cny = Column(DECIMAL(15, 2), default=0)
    remark = Column(String(255))

    main = relationship("CostMain", back_populates="expenses")

    __table_args__ = (
        Index('idx_expense_main', 'main_id'),
        Index('idx_expense_type', 'expense_type'),
    )


# ==================== 榴莲重量采集 ====================

class WeightCollection(Base):
    """榴莲收货批次表"""
    __tablename__ = "weight_collection"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    receive_date = Column(DateTime, nullable=False)
    license_plate = Column(String(32), nullable=False)
    variety_id = Column(Integer, nullable=False)
    grade_id = Column(Integer, nullable=False)
    total_weight = Column(DECIMAL(10, 2), nullable=False)
    photo_url = Column(String(255))
    create_time = Column(DateTime, default=func.now())

    __table_args__ = (
        Index('idx_wc_user_id', 'user_id'),
        Index('idx_wc_receive_date', 'receive_date'),
        Index('idx_wc_license_plate', 'license_plate'),
    )


class CollectVarietyDict(Base):
    """用户水果品种字典表"""
    __tablename__ = "collect_variety_dict"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    variety_name = Column(String(64), nullable=False)
    create_time = Column(DateTime, default=func.now())

    __table_args__ = (
        Index('idx_variety_user_id', 'user_id'),
    )


class CollectGradeDict(Base):
    """用户规格等级字典表"""
    __tablename__ = "collect_grade_dict"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    grade_name = Column(String(64), nullable=False)
    create_time = Column(DateTime, default=func.now())

    __table_args__ = (
        Index('idx_grade_user_id', 'user_id'),
    )


class CollectLicensePlateDict(Base):
    """用户车牌号字典表"""
    __tablename__ = "collect_license_plate_dict"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    license_plate = Column(String(32), nullable=False)
    create_time = Column(DateTime, default=func.now())

    __table_args__ = (
        Index('idx_lp_user_id', 'user_id'),
    )
