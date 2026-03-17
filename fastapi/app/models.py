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

class Subscription(Base):
    __tablename__ = "subscriptions"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    plan_name = Column(String(50), nullable=False)
    plan_code = Column(String(50), nullable=False)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    max_batches_per_month = Column(Integer, default=0)
    max_durians_per_batch = Column(Integer, default=0)
    status = Column(Integer, default=1)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    user = relationship("User", back_populates="subscriptions")
    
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
    serial_no = Column(String(50), nullable=False)
    weight = Column(DECIMAL(5, 2), nullable=False)
    current_slot_code = Column(String(50))
    status = Column(Integer, default=1)
    group_id = Column(Integer, ForeignKey("packing_groups.id"))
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
    batch_id = Column(Integer, ForeignKey("sorting_batches.id"), nullable=False)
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
