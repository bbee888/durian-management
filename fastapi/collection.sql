CREATE TABLE `weight_collection` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '批次ID',
  `user_id` int NOT NULL COMMENT '所属用户ID',
  `receive_date` date NOT NULL COMMENT '收货日期',
  `license_plate` varchar(32) NOT NULL COMMENT '车牌号',
  `variety_id` int NOT NULL COMMENT '水果品种ID',
  `grade_id` int NOT NULL COMMENT '规格等级ID',
  `total_weight` decimal(10,2) NOT NULL COMMENT '总重量(KG)',
  `photo_url` varchar(255) DEFAULT NULL COMMENT '现场照片地址',
  `create_time` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  PRIMARY KEY (`id`),
  KEY `idx_user_id` (`user_id`),
  KEY `idx_receive_date` (`receive_date`),
  KEY `idx_license_plate` (`license_plate`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='榴莲收货批次表';


CREATE TABLE `collect_variety_dict` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '品种ID',
  `user_id` int NOT NULL COMMENT '所属用户ID',
  `variety_name` varchar(64) NOT NULL COMMENT '品种名称',
  `create_time` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  PRIMARY KEY (`id`),
  KEY `idx_user_id` (`user_id`),
  UNIQUE KEY `uk_user_variety` (`user_id`,`variety_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户水果品种字典表';

CREATE TABLE `collect_grade_dict` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '等级ID',
  `user_id` int NOT NULL COMMENT '所属用户ID',
  `grade_name` varchar(64) NOT NULL COMMENT '规格等级名称',
  `create_time` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  PRIMARY KEY (`id`),
  KEY `idx_user_id` (`user_id`),
  UNIQUE KEY `uk_user_grade` (`user_id`,`grade_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户规格等级字典表';


CREATE TABLE `collect_license_plate_dict` (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '车牌号ID',
  `user_id` int NOT NULL COMMENT '所属用户ID',
  `license_plate` varchar(32) NOT NULL COMMENT '车牌号',
  `create_time` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  PRIMARY KEY (`id`),
  KEY `idx_user_id` (`user_id`),
  UNIQUE KEY `uk_user_license_plate` (`user_id`,`license_plate`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户车牌号字典表';


-- --------------------------------------------------------
-- 默认品种数据（user_id=1 示例用户）
-- --------------------------------------------------------
INSERT INTO `collect_variety_dict` (`user_id`, `variety_name`) VALUES
(1, '猫山王'),
(1, '甲仑'),
(1, '青尼'),
(1, '金枕');

-- --------------------------------------------------------
-- 默认规格等级数据（user_id=1 示例用户）
-- --------------------------------------------------------
INSERT INTO `collect_grade_dict` (`user_id`, `grade_name`) VALUES
(1, '验肉'),
(1, '猫山王小果'),
(1, '多塞黑刺'),
(1, '多塞猫山王'),
(1, '多塞金枕头'),
(1, 'D'),
(1, 'C'),
(1, 'AB');