-- 创建数据库（如已存在可注释掉）
CREATE DATABASE IF NOT EXISTS durian_sorting_db 
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;

USE durian_sorting_db;

-- 1. 用户表（商家信息 + 账号状态）
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE COMMENT '登录账号',
    password_hash VARCHAR(255) NOT NULL,
    company_name VARCHAR(100) NOT NULL COMMENT '公司名称',
    contact_name VARCHAR(50) COMMENT '联系人姓名',
    contact_phone VARCHAR(20) COMMENT '联系电话',
    company_address VARCHAR(255) COMMENT '公司/仓库地址',
    account_status TINYINT DEFAULT 1 COMMENT '账号状态：1-正常，0-禁用',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. 订阅/套餐表（支持多周期、历史记录）
CREATE TABLE subscriptions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    plan_name VARCHAR(50) NOT NULL COMMENT '套餐名称',
    plan_code VARCHAR(50) NOT NULL COMMENT '套餐代码（用于权限判断）',
    start_time DATETIME NOT NULL COMMENT '生效开始时间',
    end_time DATETIME NOT NULL COMMENT '到期结束时间',
    max_batches_per_month INT DEFAULT 0 COMMENT '每月最大批次限制（0=无限制）',
    max_durians_per_batch INT DEFAULT 0 COMMENT '单批次最大榴莲数（0=无限制）',
    status TINYINT DEFAULT 1 COMMENT '1-有效，0-过期，2-取消',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user_status (user_id, status),
    INDEX idx_end_time (end_time)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 3. 分拣批次表
CREATE TABLE sorting_batches (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    batch_no VARCHAR(50) NOT NULL UNIQUE COMMENT '批次编号，如 BAT-20260307-001',
    fruit_type VARCHAR(20) DEFAULT 'A' COMMENT '果型（A/B/C...）',
    origin VARCHAR(100) COMMENT '产地',
    total_count INT DEFAULT 0 COMMENT '本批次总数量',
    status TINYINT DEFAULT 1 COMMENT '1-进行中，2-已完成，3-已归档',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (user_id) REFERENCES users(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 4. 榴莲明细表（核心数据 + 槽位绑定）
CREATE TABLE durians (
    id INT AUTO_INCREMENT PRIMARY KEY,
    batch_id INT NOT NULL,
    serial_no VARCHAR(50) NOT NULL COMMENT '榴莲唯一编号',
    weight DECIMAL(5, 2) NOT NULL COMMENT '重量（KG）',
    current_slot_code VARCHAR(50) COMMENT '当前物理槽位编码，格式如 L1-S01 ~ L6-S50',
    status TINYINT DEFAULT 1 COMMENT '1-待分拣，2-已分组未装箱，3-已装箱，4-异常/尾货',
    group_id INT DEFAULT NULL COMMENT '所属分组ID（packing_groups.id）',
    is_locked BOOLEAN DEFAULT FALSE COMMENT '是否被计算任务锁定',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_batch_status (batch_id, status),
    INDEX idx_weight (weight),
    INDEX idx_slot (current_slot_code),
    FOREIGN KEY (batch_id) REFERENCES sorting_batches(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 5. 装箱分组表（支持多轮计算）
CREATE TABLE packing_groups (
    id INT AUTO_INCREMENT PRIMARY KEY,
    batch_id INT NOT NULL,
    group_no INT NOT NULL COMMENT '组序号（第几箱）',
    target_weight_min DECIMAL(5, 2) DEFAULT 17.80,
    target_weight_max DECIMAL(5, 2) DEFAULT 18.20,
    actual_weight DECIMAL(5, 2) NOT NULL COMMENT '实际总重',
    count INT NOT NULL COMMENT '榴莲数量（5~7）',
    priority_score INT DEFAULT 0 COMMENT '优先级（越高越优）',
    light_color VARCHAR(10) DEFAULT 'red' COMMENT '指示灯颜色：red / green',
    is_packed BOOLEAN DEFAULT FALSE COMMENT '是否已确认装箱',
    packed_at TIMESTAMP NULL,
    calculation_round INT DEFAULT 1 COMMENT '计算轮次（1=首轮完美匹配，2=放宽匹配...）',
    residual_reason VARCHAR(100) COMMENT '尾货原因（如：数量不足、重量不匹配）',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (batch_id) REFERENCES sorting_batches(id),
    INDEX idx_batch_group (batch_id, group_no)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 6. 硬件设备映射表（可选，用于设备管理）
CREATE TABLE hardware_devices (
    id INT AUTO_INCREMENT PRIMARY KEY,
    device_id VARCHAR(50) NOT NULL UNIQUE COMMENT 'ESP32设备ID（如MAC地址或自定义）',
    shelf_name VARCHAR(50) COMMENT '货架名称（如 Shelf-A）',
    layer_num TINYINT COMMENT '控制层数（1~6）',
    slot_range_start VARCHAR(10) COMMENT '管辖槽位起始（如 L1-S01）',
    slot_range_end VARCHAR(10) COMMENT '管辖槽位结束（如 L1-S50）',
    is_online BOOLEAN DEFAULT FALSE,
    last_heartbeat TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 7. 操作日志表
CREATE TABLE operation_logs (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    action VARCHAR(50) COMMENT '操作类型',
    details JSON COMMENT '操作详情（JSON格式）',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
