CREATE TABLE `cost_main` (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '核算单ID',
  `user_id` bigint NOT NULL COMMENT '所属用户ID',
  `cost_name` varchar(100) DEFAULT NULL COMMENT '核算单名称',
  `exchange_rate` decimal(10,4) NOT NULL COMMENT 'THB→CNY汇率',
  
  `total_pieces` int NOT NULL DEFAULT 0 COMMENT '合计件数',
  `total_weight_kg` decimal(10,2) NOT NULL DEFAULT 0.00 COMMENT '合计净重',
  
  `thai_expense_total_thb` decimal(15,2) NOT NULL DEFAULT 0.00 COMMENT '泰国费用小计THB',
  `thai_expense_total_cny` decimal(15,2) NOT NULL DEFAULT 0.00 COMMENT '泰国费用小计CNY',
  `china_expense_total_cny` decimal(15,2) NOT NULL DEFAULT 0.00 COMMENT '中国费用小计',
  
  `total_cost_cny` decimal(15,2) NOT NULL DEFAULT 0.00 COMMENT '总成本CNY',
  `cost_per_kg_cny` decimal(10,2) NOT NULL DEFAULT 0.00 COMMENT '每公斤成本',
  
  `status` tinyint NOT NULL DEFAULT 1 COMMENT '0草稿 1已提交',
  `create_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  
  PRIMARY KEY (`id`),
  KEY `idx_user_id` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='成本核算单主表';

CREATE TABLE `cost_grade` (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '明细ID',
  `main_id` bigint NOT NULL COMMENT '关联主单ID',
  
  `grade_name` varchar(50) NOT NULL COMMENT '级别名称',
  `pieces` int NOT NULL DEFAULT 0 COMMENT '件数',
  `single_weight_kg` decimal(10,2) NOT NULL DEFAULT 0.00 COMMENT '单件净重KG',
  `buy_price_thb` decimal(10,2) NOT NULL DEFAULT 0.00 COMMENT '收果价THB/KG',
  `total_weight_kg` decimal(10,2) NOT NULL DEFAULT 0.00 COMMENT '总净重KG',
  `total_buy_price_thb` decimal(10,2) NOT NULL DEFAULT 0.00 COMMENT '收果总价',
  
  `factory_unit_cost_cny` decimal(10,2) NOT NULL DEFAULT 0.00 COMMENT '出厂单件成本',
  `factory_unit_price_cny` decimal(10,2) NOT NULL DEFAULT 0.00 COMMENT '出厂净价',
  `domestic_actual_weight_kg` decimal(10,2) NOT NULL DEFAULT 0.00 COMMENT '国内实际净重',
  `actual_unit_price_cny` decimal(10,2) NOT NULL DEFAULT 0.00 COMMENT '实际净重价',
  
  PRIMARY KEY (`id`),
  KEY `idx_main_id` (`main_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='级别明细表';

CREATE TABLE `cost_expense` (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '费用ID',
  `main_id` bigint NOT NULL COMMENT '关联主单ID',
  `expense_type` tinyint NOT NULL COMMENT '1泰国 2中国',
  `expense_name` varchar(100) NOT NULL COMMENT '费用项目',
  
  `unit_price_thb` decimal(10,2) DEFAULT 0.00 COMMENT '单价THB',
  `quantity` int DEFAULT 1 COMMENT '数量',
  `amount_thb` decimal(15,2) DEFAULT 0.00 COMMENT '金额THB',
  `amount_cny` decimal(15,2) NOT NULL DEFAULT 0.00 COMMENT '金额CNY',
  
  
  PRIMARY KEY (`id`),
  KEY `idx_main_id` (`main_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='费用明细表';