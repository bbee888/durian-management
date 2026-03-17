/*
 Navicat Premium Data Transfer

 Source Server         : mysql57
 Source Server Type    : MySQL
 Source Server Version : 50744 (5.7.44-log)
 Source Host           : localhost:3306
 Source Schema         : durian_sorting_db

 Target Server Type    : MySQL
 Target Server Version : 50744 (5.7.44-log)
 File Encoding         : 65001

 Date: 17/03/2026 09:15:55
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for durians
-- ----------------------------
DROP TABLE IF EXISTS `durians`;
CREATE TABLE `durians`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `batch_id` int(11) NOT NULL,
  `serial_no` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '榴莲唯一编号',
  `weight` decimal(5, 2) NOT NULL COMMENT '重量（KG）',
  `current_slot_code` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '当前物理槽位编码，格式如 L1-S01 ~ L6-S50',
  `status` tinyint(4) NULL DEFAULT 1 COMMENT '1-待分拣，2-已分组未装箱，3-已装箱，4-异常/尾货',
  `group_id` int(11) NULL DEFAULT NULL COMMENT '所属分组ID（packing_groups.id）',
  `is_locked` tinyint(1) NULL DEFAULT 0 COMMENT '是否被计算任务锁定',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `idx_batch_status`(`batch_id`, `status`) USING BTREE,
  INDEX `idx_weight`(`weight`) USING BTREE,
  INDEX `idx_slot`(`current_slot_code`) USING BTREE,
  CONSTRAINT `durians_ibfk_1` FOREIGN KEY (`batch_id`) REFERENCES `sorting_batches` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of durians
-- ----------------------------

-- ----------------------------
-- Table structure for hardware_devices
-- ----------------------------
DROP TABLE IF EXISTS `hardware_devices`;
CREATE TABLE `hardware_devices`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `device_id` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT 'ESP32设备ID（如MAC地址或自定义）',
  `shelf_name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '货架名称（如 Shelf-A）',
  `layer_num` tinyint(4) NULL DEFAULT NULL COMMENT '控制层数（1~6）',
  `slot_range_start` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '管辖槽位起始（如 L1-S01）',
  `slot_range_end` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '管辖槽位结束（如 L1-S50）',
  `is_online` tinyint(1) NULL DEFAULT 0,
  `last_heartbeat` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `device_id`(`device_id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of hardware_devices
-- ----------------------------

-- ----------------------------
-- Table structure for operation_logs
-- ----------------------------
DROP TABLE IF EXISTS `operation_logs`;
CREATE TABLE `operation_logs`  (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NULL DEFAULT NULL,
  `action` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '操作类型',
  `details` json NULL COMMENT '操作详情（JSON格式）',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of operation_logs
-- ----------------------------

-- ----------------------------
-- Table structure for packing_groups
-- ----------------------------
DROP TABLE IF EXISTS `packing_groups`;
CREATE TABLE `packing_groups`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `batch_id` int(11) NOT NULL,
  `group_no` int(11) NOT NULL COMMENT '组序号（第几箱）',
  `target_weight_min` decimal(5, 2) NULL DEFAULT 17.80,
  `target_weight_max` decimal(5, 2) NULL DEFAULT 18.20,
  `actual_weight` decimal(5, 2) NOT NULL COMMENT '实际总重',
  `count` int(11) NOT NULL COMMENT '榴莲数量（5~7）',
  `priority_score` int(11) NULL DEFAULT 0 COMMENT '优先级（越高越优）',
  `light_color` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT 'red' COMMENT '指示灯颜色：red / green',
  `is_packed` tinyint(1) NULL DEFAULT 0 COMMENT '是否已确认装箱',
  `packed_at` timestamp NULL DEFAULT NULL,
  `calculation_round` int(11) NULL DEFAULT 1 COMMENT '计算轮次（1=首轮完美匹配，2=放宽匹配...）',
  `residual_reason` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '尾货原因（如：数量不足、重量不匹配）',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `idx_batch_group`(`batch_id`, `group_no`) USING BTREE,
  CONSTRAINT `packing_groups_ibfk_1` FOREIGN KEY (`batch_id`) REFERENCES `sorting_batches` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of packing_groups
-- ----------------------------

-- ----------------------------
-- Table structure for sorting_batches
-- ----------------------------
DROP TABLE IF EXISTS `sorting_batches`;
CREATE TABLE `sorting_batches`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `batch_no` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '批次编号，如 BAT-20260307-001',
  `fruit_type` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT 'A' COMMENT '果型（A/B/C...）',
  `origin` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '产地',
  `total_count` int(11) NULL DEFAULT 0 COMMENT '本批次总数量',
  `status` tinyint(4) NULL DEFAULT 1 COMMENT '1-进行中，2-已完成，3-已归档',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `batch_no`(`batch_no`) USING BTREE,
  INDEX `user_id`(`user_id`) USING BTREE,
  CONSTRAINT `sorting_batches_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of sorting_batches
-- ----------------------------

-- ----------------------------
-- Table structure for subscriptions
-- ----------------------------
DROP TABLE IF EXISTS `subscriptions`;
CREATE TABLE `subscriptions`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `plan_name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '套餐名称',
  `plan_code` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '套餐代码（用于权限判断）',
  `start_time` datetime NOT NULL COMMENT '生效开始时间',
  `end_time` datetime NOT NULL COMMENT '到期结束时间',
  `max_batches_per_month` int(11) NULL DEFAULT 0 COMMENT '每月最大批次限制（0=无限制）',
  `max_durians_per_batch` int(11) NULL DEFAULT 0 COMMENT '单批次最大榴莲数（0=无限制）',
  `status` tinyint(4) NULL DEFAULT 1 COMMENT '1-有效，0-过期，2-取消',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `idx_user_status`(`user_id`, `status`) USING BTREE,
  INDEX `idx_end_time`(`end_time`) USING BTREE,
  CONSTRAINT `subscriptions_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of subscriptions
-- ----------------------------

-- ----------------------------
-- Table structure for users
-- ----------------------------
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '登录账号',
  `password_hash` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL,
  `company_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '公司名称',
  `contact_name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '联系人姓名',
  `contact_phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '联系电话',
  `company_address` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '公司/仓库地址',
  `account_status` tinyint(4) NULL DEFAULT 1 COMMENT '账号状态：1-正常，0-禁用',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `username`(`username`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 2 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of users
-- ----------------------------
INSERT INTO `users` VALUES (1, '13800138000', '$pbkdf2-sha256$29000$tNbaO.e8l3IuhXBuDSHk3A$tIVSW1cpCcx5PNkW8GYiiU9F3ZyHUky2mDCrlJHgsbI', '智奥线业', '??', '13800138000', '智奥线业智奥线业智奥线业', 1, '2026-03-07 23:58:37');

SET FOREIGN_KEY_CHECKS = 1;
