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

 Date: 23/03/2026 12:39:29
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for admin_operation_logs
-- ----------------------------
DROP TABLE IF EXISTS `admin_operation_logs`;
CREATE TABLE `admin_operation_logs`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `admin_id` int(11) NOT NULL,
  `admin_name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `action` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `target_type` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL,
  `target_id` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL,
  `details` json NULL,
  `ip_address` varchar(45) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL,
  `created_at` datetime NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `idx_created_at`(`created_at`) USING BTREE,
  INDEX `idx_admin`(`admin_id`) USING BTREE,
  INDEX `idx_action`(`action`) USING BTREE,
  CONSTRAINT `admin_operation_logs_ibfk_1` FOREIGN KEY (`admin_id`) REFERENCES `admins` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 27 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of admin_operation_logs
-- ----------------------------
INSERT INTO `admin_operation_logs` VALUES (1, 1, '系统管理员', '更新字典', 'dict', '8', 'null', NULL, '2026-03-19 12:42:08');
INSERT INTO `admin_operation_logs` VALUES (2, 1, '系统管理员', '更新字典', 'dict', '9', 'null', NULL, '2026-03-19 12:42:15');
INSERT INTO `admin_operation_logs` VALUES (3, 1, '系统管理员', '更新字典', 'dict', '10', 'null', NULL, '2026-03-19 12:42:24');
INSERT INTO `admin_operation_logs` VALUES (4, 1, '系统管理员', '删除字典', 'dict', '11', 'null', NULL, '2026-03-19 12:42:30');
INSERT INTO `admin_operation_logs` VALUES (5, 1, '系统管理员', '创建字典', 'dict', 'country:泰国', 'null', NULL, '2026-03-19 12:44:34');
INSERT INTO `admin_operation_logs` VALUES (6, 1, '系统管理员', '创建字典', 'dict', 'country:越南', 'null', NULL, '2026-03-19 12:44:55');
INSERT INTO `admin_operation_logs` VALUES (7, 1, '系统管理员', '创建字典', 'dict', 'country:马来西来', 'null', NULL, '2026-03-19 12:45:03');
INSERT INTO `admin_operation_logs` VALUES (8, 1, '系统管理员', '创建字典', 'dict', 'country:印度尼西亚', 'null', NULL, '2026-03-19 12:45:13');
INSERT INTO `admin_operation_logs` VALUES (9, 1, '系统管理员', '创建字典', 'dict', 'country:老挝', 'null', NULL, '2026-03-19 12:45:25');
INSERT INTO `admin_operation_logs` VALUES (10, 1, '系统管理员', '创建字典', 'dict', 'country:柬埔寨', 'null', NULL, '2026-03-19 12:45:36');
INSERT INTO `admin_operation_logs` VALUES (11, 1, '系统管理员', '创建字典', 'dict', 'country:缅甸', 'null', NULL, '2026-03-19 12:45:48');
INSERT INTO `admin_operation_logs` VALUES (12, 1, '系统管理员', '发送系统消息', 'message', '1', 'null', NULL, '2026-03-19 14:32:54');
INSERT INTO `admin_operation_logs` VALUES (13, 1, '系统管理员', '发送系统消息', 'message', '2', 'null', NULL, '2026-03-19 16:09:55');
INSERT INTO `admin_operation_logs` VALUES (14, 1, '系统管理员', '创建用户', 'user', '2', '{\"username\": \"shangxb\"}', NULL, '2026-03-20 13:09:45');
INSERT INTO `admin_operation_logs` VALUES (15, 1, '系统管理员', '创建套餐', 'plan', 'free', 'null', NULL, '2026-03-22 23:18:17');
INSERT INTO `admin_operation_logs` VALUES (16, 1, '系统管理员', '更新用户状态', 'user', '3', '{\"new_status\": 0, \"old_status\": 1}', NULL, '2026-03-23 12:01:25');
INSERT INTO `admin_operation_logs` VALUES (17, 1, '系统管理员', '更新用户状态', 'user', '3', '{\"new_status\": 1, \"old_status\": 0}', NULL, '2026-03-23 12:01:31');
INSERT INTO `admin_operation_logs` VALUES (18, 1, '系统管理员', '更新用户状态', 'user', '3', '{\"new_status\": 0, \"old_status\": 1}', NULL, '2026-03-23 12:04:26');
INSERT INTO `admin_operation_logs` VALUES (19, 1, '系统管理员', '更新套餐', 'plan', '1', 'null', NULL, '2026-03-23 12:32:09');
INSERT INTO `admin_operation_logs` VALUES (20, 1, '系统管理员', '创建套餐', 'plan', 'pro', 'null', NULL, '2026-03-23 12:33:15');
INSERT INTO `admin_operation_logs` VALUES (21, 1, '系统管理员', '更新套餐', 'plan', '1', 'null', NULL, '2026-03-23 12:34:03');
INSERT INTO `admin_operation_logs` VALUES (22, 1, '系统管理员', '创建套餐', 'plan', 'month', 'null', NULL, '2026-03-23 12:35:29');
INSERT INTO `admin_operation_logs` VALUES (23, 1, '系统管理员', '更新套餐', 'plan', '3', 'null', NULL, '2026-03-23 12:36:41');
INSERT INTO `admin_operation_logs` VALUES (24, 1, '系统管理员', '更新套餐', 'plan', '2', 'null', NULL, '2026-03-23 12:37:39');
INSERT INTO `admin_operation_logs` VALUES (25, 1, '系统管理员', '更新套餐', 'plan', '2', 'null', NULL, '2026-03-23 12:38:18');
INSERT INTO `admin_operation_logs` VALUES (26, 1, '系统管理员', '更新套餐', 'plan', '3', 'null', NULL, '2026-03-23 12:38:28');

-- ----------------------------
-- Table structure for admin_permissions
-- ----------------------------
DROP TABLE IF EXISTS `admin_permissions`;
CREATE TABLE `admin_permissions`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '权限名称',
  `code` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '权限代码，如 user:manage, dict:edit',
  `category` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '分类：user / dict / device / message / system',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `code`(`code`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 8 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of admin_permissions
-- ----------------------------
INSERT INTO `admin_permissions` VALUES (1, '用户管理', 'user:manage', 'user', '2026-03-18 10:44:33');
INSERT INTO `admin_permissions` VALUES (2, '查看所有批次', 'batch:view_all', 'user', '2026-03-18 10:44:33');
INSERT INTO `admin_permissions` VALUES (3, '禁用/启用账号', 'user:toggle_status', 'user', '2026-03-18 10:44:33');
INSERT INTO `admin_permissions` VALUES (4, '字典管理', 'dict:manage', 'dict', '2026-03-18 10:44:33');
INSERT INTO `admin_permissions` VALUES (5, '设备监控', 'device:monitor', 'device', '2026-03-18 10:44:33');
INSERT INTO `admin_permissions` VALUES (6, '发送系统消息', 'message:send', 'message', '2026-03-18 10:44:33');
INSERT INTO `admin_permissions` VALUES (7, '查看操作日志', 'log:view', 'system', '2026-03-18 10:44:33');

-- ----------------------------
-- Table structure for admin_roles
-- ----------------------------
DROP TABLE IF EXISTS `admin_roles`;
CREATE TABLE `admin_roles`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '角色名称，如 super_admin, operator',
  `code` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '角色代码，用于程序判断',
  `description` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `is_system` tinyint(1) NULL DEFAULT 0,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `name`(`name`) USING BTREE,
  UNIQUE INDEX `code`(`code`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of admin_roles
-- ----------------------------
INSERT INTO `admin_roles` VALUES (1, '超级管理员', 'super_admin', '拥有全部权限', '2026-03-18 10:44:33', 0);
INSERT INTO `admin_roles` VALUES (2, '运营人员', 'operator', '可管理用户、发送消息、查看设备', '2026-03-18 10:44:33', 0);

-- ----------------------------
-- Table structure for admins
-- ----------------------------
DROP TABLE IF EXISTS `admins`;
CREATE TABLE `admins`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '登录账号',
  `password_hash` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT 'bcrypt 哈希密码',
  `real_name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '真实姓名',
  `email` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL,
  `phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL,
  `role_id` int(11) NOT NULL DEFAULT 1 COMMENT '角色ID，默认1=超级管理员',
  `is_active` tinyint(1) NULL DEFAULT 1 COMMENT '是否启用',
  `last_login_at` timestamp NULL DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `username`(`username`) USING BTREE,
  UNIQUE INDEX `email`(`email`) USING BTREE,
  INDEX `idx_username`(`username`) USING BTREE,
  INDEX `idx_role`(`role_id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 2 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of admins
-- ----------------------------
INSERT INTO `admins` VALUES (1, 'admin', '$2b$12$xneB3o7zzW4MH.YkmHNWjerPM0RIce4KVwcXMi6MOJTCR1BXTBlnq', '系统管理员', 'admin@example.com', '18827633950', 1, 1, '2026-03-20 10:17:39', '2026-03-18 10:44:33');

-- ----------------------------
-- Table structure for durians
-- ----------------------------
DROP TABLE IF EXISTS `durians`;
CREATE TABLE `durians`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `batch_id` int(11) NOT NULL COMMENT '批次编号',
  `serial_no` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '榴莲唯一编号',
  `weight` decimal(5, 2) NOT NULL COMMENT '重量（KG）',
  `current_slot_code` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '当前物理槽位编码，格式如 L1-S01 ~ L6-S50',
  `status` tinyint(4) NULL DEFAULT 1 COMMENT '1-待分拣，2-已分组未装箱，3-已装箱，4-异常/尾货',
  `group_id` int(11) NULL DEFAULT NULL COMMENT '所属分组ID（packing_groups.id）',
  `is_locked` tinyint(1) NULL DEFAULT 0 COMMENT '是否被计算任务锁定',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `user_id` int(11) NOT NULL COMMENT '所属用户ID',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `idx_batch_status`(`batch_id`, `status`) USING BTREE,
  INDEX `idx_weight`(`weight`) USING BTREE,
  INDEX `idx_slot`(`current_slot_code`) USING BTREE,
  INDEX `idx_user_status`(`user_id`, `status`) USING BTREE,
  CONSTRAINT `durians_ibfk_1` FOREIGN KEY (`batch_id`) REFERENCES `sorting_batches` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT,
  CONSTRAINT `durians_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 601 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of durians
-- ----------------------------
INSERT INTO `durians` VALUES (1, 1, 'A001', 2.87, NULL, 2, 3, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (2, 1, 'A002', 3.45, NULL, 2, 15, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (3, 1, 'A003', 3.23, NULL, 2, 8, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (4, 1, 'A004', 3.10, NULL, 2, 4, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (5, 1, 'A005', 2.66, NULL, 2, 11, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (6, 1, 'A006', 2.66, NULL, 2, 11, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (7, 1, 'A007', 2.56, NULL, 2, 16, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (8, 1, 'A008', 3.37, NULL, 2, 13, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (9, 1, 'A009', 3.10, NULL, 2, 4, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (10, 1, 'A010', 3.21, NULL, 2, 7, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (11, 1, 'A011', 2.52, NULL, 1, NULL, 0, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (12, 1, 'A012', 3.47, NULL, 2, 15, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (13, 1, 'A013', 3.33, NULL, 2, 12, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (14, 1, 'A014', 2.71, NULL, 2, 8, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (15, 1, 'A015', 2.68, NULL, 2, 10, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (16, 1, 'A016', 2.68, NULL, 2, 10, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (17, 1, 'A017', 2.80, NULL, 2, 6, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (18, 1, 'A018', 3.02, NULL, 2, 2, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (19, 1, 'A019', 2.93, NULL, 2, 2, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (20, 1, 'A020', 2.79, NULL, 2, 7, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (21, 1, 'A021', 3.11, NULL, 2, 5, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (22, 1, 'A022', 2.64, NULL, 2, 12, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (23, 1, 'A023', 2.79, NULL, 2, 7, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (24, 1, 'A024', 2.87, NULL, 2, 3, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (25, 1, 'A025', 2.96, NULL, 2, 1, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (26, 1, 'A026', 3.29, NULL, 2, 10, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (27, 1, 'A027', 2.70, NULL, 2, 9, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (28, 1, 'A028', 3.01, NULL, 2, 1, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (29, 1, 'A029', 3.09, NULL, 2, 3, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (30, 1, 'A030', 2.55, NULL, 2, 16, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (31, 1, 'A031', 3.11, NULL, 2, 5, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (32, 1, 'A032', 2.67, NULL, 2, 11, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (33, 1, 'A033', 2.57, NULL, 2, 15, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (34, 1, 'A034', 3.45, NULL, 2, 15, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (35, 1, 'A035', 3.47, NULL, 2, 16, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (36, 1, 'A036', 3.31, NULL, 2, 11, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (37, 1, 'A037', 2.80, NULL, 2, 6, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (38, 1, 'A038', 2.60, NULL, 2, 14, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (39, 1, 'A039', 3.18, NULL, 2, 6, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (40, 1, 'A040', 2.94, NULL, 2, 1, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (41, 1, 'A041', 2.62, NULL, 2, 13, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (42, 1, 'A042', 3.00, NULL, 2, 1, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (43, 1, 'A043', 2.53, NULL, 1, NULL, 0, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (44, 1, 'A044', 3.41, NULL, 2, 14, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (45, 1, 'A045', 2.76, NULL, 2, 8, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (46, 1, 'A046', 3.16, NULL, 2, 6, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (47, 1, 'A047', 2.81, NULL, 2, 6, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (48, 1, 'A048', 3.02, NULL, 2, 2, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (49, 1, 'A049', 3.05, NULL, 2, 3, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (50, 1, 'A050', 2.68, NULL, 2, 10, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (51, 1, 'A051', 3.47, NULL, 2, 16, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (52, 1, 'A052', 3.28, NULL, 2, 10, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (53, 1, 'A053', 3.44, NULL, 2, 14, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (54, 1, 'A054', 3.39, NULL, 2, 13, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (55, 1, 'A055', 3.10, NULL, 2, 4, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (56, 1, 'A056', 3.42, NULL, 2, 14, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (57, 1, 'A057', 2.59, NULL, 2, 14, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (58, 1, 'A058', 2.70, NULL, 2, 9, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (59, 1, 'A059', 2.55, NULL, 2, 16, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (60, 1, 'A060', 2.83, NULL, 2, 5, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (61, 1, 'A061', 2.89, NULL, 2, 2, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (62, 1, 'A062', 2.77, NULL, 2, 8, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (63, 1, 'A063', 3.33, NULL, 2, 12, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (64, 1, 'A064', 2.86, NULL, 2, 4, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (65, 1, 'A065', 2.78, NULL, 2, 7, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (66, 1, 'A066', 3.04, NULL, 2, 3, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (67, 1, 'A067', 2.64, NULL, 2, 12, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (68, 1, 'A068', 3.30, NULL, 2, 11, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (69, 1, 'A069', 2.57, NULL, 2, 15, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (70, 1, 'A070', 3.49, NULL, 2, 16, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (71, 1, 'A071', 3.27, NULL, 2, 9, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (72, 1, 'A072', 2.70, NULL, 2, 9, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (73, 1, 'A073', 2.51, NULL, 1, NULL, 0, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (74, 1, 'A074', 3.32, NULL, 2, 11, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (75, 1, 'A075', 3.21, NULL, 2, 7, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (76, 1, 'A076', 3.23, NULL, 2, 8, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (77, 1, 'A077', 3.27, NULL, 2, 9, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (78, 1, 'A078', 2.57, NULL, 2, 14, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (79, 1, 'A079', 2.86, NULL, 2, 4, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (80, 1, 'A080', 2.62, NULL, 2, 13, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (81, 1, 'A081', 3.36, NULL, 2, 12, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (82, 1, 'A082', 3.12, NULL, 2, 5, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (83, 1, 'A083', 2.83, NULL, 2, 5, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (84, 1, 'A084', 2.56, NULL, 2, 15, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (85, 1, 'A085', 2.81, NULL, 2, 5, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (86, 1, 'A086', 2.83, NULL, 2, 4, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (87, 1, 'A087', 3.23, NULL, 2, 8, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (88, 1, 'A088', 3.14, NULL, 2, 6, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (89, 1, 'A089', 3.39, NULL, 2, 13, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (90, 1, 'A090', 2.97, NULL, 2, 1, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (91, 1, 'A091', 2.62, NULL, 2, 12, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (92, 1, 'A092', 3.21, NULL, 2, 7, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (93, 1, 'A093', 3.26, NULL, 2, 9, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (94, 1, 'A094', 3.06, NULL, 2, 3, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (95, 1, 'A095', 3.27, NULL, 2, 10, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (96, 1, 'A096', 2.99, NULL, 2, 1, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (97, 1, 'A097', 3.02, NULL, 2, 2, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (98, 1, 'A098', 2.93, NULL, 2, 2, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (99, 1, 'A099', 2.53, NULL, 1, NULL, 0, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (100, 1, 'A100', 2.61, NULL, 2, 13, 1, '2026-03-17 20:55:03', 1);
INSERT INTO `durians` VALUES (101, 2, 'A101', 2.53, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (102, 2, 'A102', 3.14, NULL, 2, 27, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (103, 2, 'A103', 2.81, NULL, 2, 27, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (104, 2, 'A104', 3.01, NULL, 2, 17, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (105, 2, 'A105', 3.41, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (106, 2, 'A106', 2.75, NULL, 2, 30, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (107, 2, 'A107', 2.91, NULL, 2, 19, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (108, 2, 'A108', 3.26, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (109, 2, 'A109', 2.73, NULL, 2, 33, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (110, 2, 'A110', 2.58, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (111, 2, 'A111', 2.79, NULL, 2, 28, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (112, 2, 'A112', 2.66, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (113, 2, 'A113', 3.43, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (114, 2, 'A114', 3.31, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (115, 2, 'A115', 3.13, NULL, 2, 25, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (116, 2, 'A116', 3.37, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (117, 2, 'A117', 3.30, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (118, 2, 'A118', 2.69, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (119, 2, 'A119', 3.39, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (120, 2, 'A120', 3.04, NULL, 2, 20, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (121, 2, 'A121', 3.31, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (122, 2, 'A122', 3.40, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (123, 2, 'A123', 2.82, NULL, 2, 26, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (124, 2, 'A124', 2.61, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (125, 2, 'A125', 2.73, NULL, 2, 33, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (126, 2, 'A126', 2.93, NULL, 2, 18, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (127, 2, 'A127', 3.32, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (128, 2, 'A128', 3.36, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (129, 2, 'A129', 2.51, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (130, 2, 'A130', 3.01, NULL, 2, 18, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (131, 2, 'A131', 2.92, NULL, 2, 19, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (132, 2, 'A132', 2.72, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (133, 2, 'A133', 2.62, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (134, 2, 'A134', 2.84, NULL, 2, 25, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (135, 2, 'A135', 3.44, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (136, 2, 'A136', 2.82, NULL, 2, 26, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (137, 2, 'A137', 3.02, NULL, 2, 19, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (138, 2, 'A138', 3.20, NULL, 2, 32, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (139, 2, 'A139', 2.86, NULL, 2, 23, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (140, 2, 'A140', 3.47, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (141, 2, 'A141', 3.46, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (142, 2, 'A142', 2.75, NULL, 2, 30, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (143, 2, 'A143', 3.00, NULL, 2, 17, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (144, 2, 'A144', 2.80, NULL, 2, 27, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (145, 2, 'A145', 2.78, NULL, 2, 29, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (146, 2, 'A146', 2.54, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (147, 2, 'A147', 3.11, NULL, 2, 24, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (148, 2, 'A148', 3.00, NULL, 2, 17, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (149, 2, 'A149', 2.55, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (150, 2, 'A150', 2.78, NULL, 2, 29, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (151, 2, 'A151', 3.41, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (152, 2, 'A152', 2.74, NULL, 2, 32, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (153, 2, 'A153', 2.64, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (154, 2, 'A154', 2.99, NULL, 2, 18, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (155, 2, 'A155', 3.49, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (156, 2, 'A156', 2.74, NULL, 2, 32, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (157, 2, 'A157', 3.17, NULL, 2, 30, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (158, 2, 'A158', 3.26, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (159, 2, 'A159', 2.74, NULL, 2, 31, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (160, 2, 'A160', 3.23, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (161, 2, 'A161', 2.87, NULL, 2, 22, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (162, 2, 'A162', 3.13, NULL, 2, 25, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (163, 2, 'A163', 3.13, NULL, 2, 26, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (164, 2, 'A164', 3.04, NULL, 2, 20, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (165, 2, 'A165', 2.59, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (166, 2, 'A166', 3.34, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (167, 2, 'A167', 2.82, NULL, 2, 26, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (168, 2, 'A168', 2.69, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (169, 2, 'A169', 2.54, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (170, 2, 'A170', 3.09, NULL, 2, 23, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (171, 2, 'A171', 3.18, NULL, 2, 31, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (172, 2, 'A172', 2.52, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (173, 2, 'A173', 3.01, NULL, 2, 18, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (174, 2, 'A174', 2.73, NULL, 2, 32, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (175, 2, 'A175', 3.15, NULL, 2, 27, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (176, 2, 'A176', 2.67, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (177, 2, 'A177', 3.19, NULL, 2, 31, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (178, 2, 'A178', 2.89, NULL, 2, 21, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (179, 2, 'A179', 3.44, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (180, 2, 'A180', 2.64, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (181, 2, 'A181', 2.84, NULL, 2, 24, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (182, 2, 'A182', 2.61, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (183, 2, 'A183', 3.42, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (184, 2, 'A184', 3.38, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (185, 2, 'A185', 2.76, NULL, 2, 30, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (186, 2, 'A186', 3.16, NULL, 2, 29, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (187, 2, 'A187', 3.32, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (188, 2, 'A188', 3.06, NULL, 2, 21, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (189, 2, 'A189', 3.03, NULL, 2, 20, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (190, 2, 'A190', 2.74, NULL, 2, 31, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (191, 2, 'A191', 2.59, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (192, 2, 'A192', 3.40, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (193, 2, 'A193', 3.40, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (194, 2, 'A194', 3.13, NULL, 2, 26, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (195, 2, 'A195', 2.84, NULL, 2, 24, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (196, 2, 'A196', 2.85, NULL, 2, 23, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (197, 2, 'A197', 3.23, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (198, 2, 'A198', 3.40, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (199, 2, 'A199', 3.39, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (200, 2, 'A200', 3.28, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (201, 2, 'A201', 3.14, NULL, 2, 27, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (202, 2, 'A202', 2.58, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (203, 2, 'A203', 2.66, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (204, 2, 'A204', 3.40, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (205, 2, 'A205', 3.11, NULL, 2, 24, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (206, 2, 'A206', 2.51, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (207, 2, 'A207', 2.60, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (208, 2, 'A208', 3.16, NULL, 2, 29, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (209, 2, 'A209', 2.51, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (210, 2, 'A210', 2.66, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (211, 2, 'A211', 3.05, NULL, 2, 21, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (212, 2, 'A212', 3.19, NULL, 2, 32, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (213, 2, 'A213', 3.15, NULL, 2, 28, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (214, 2, 'A214', 2.72, NULL, 2, 33, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (215, 2, 'A215', 3.21, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (216, 2, 'A216', 2.74, NULL, 2, 31, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (217, 2, 'A217', 2.83, NULL, 2, 25, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (218, 2, 'A218', 3.25, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (219, 2, 'A219', 3.15, NULL, 2, 28, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (220, 2, 'A220', 3.35, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (221, 2, 'A221', 3.16, NULL, 2, 30, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (222, 2, 'A222', 3.07, NULL, 2, 22, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (223, 2, 'A223', 2.59, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (224, 2, 'A224', 2.87, NULL, 2, 22, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (225, 2, 'A225', 2.77, NULL, 2, 30, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (226, 2, 'A226', 2.74, NULL, 2, 31, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (227, 2, 'A227', 3.47, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (228, 2, 'A228', 2.89, NULL, 2, 20, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (229, 2, 'A229', 3.39, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (230, 2, 'A230', 3.13, NULL, 2, 26, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (231, 2, 'A231', 3.29, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (232, 2, 'A232', 3.00, NULL, 2, 17, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (233, 2, 'A233', 3.08, NULL, 2, 22, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (234, 2, 'A234', 2.99, NULL, 2, 17, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (235, 2, 'A235', 2.70, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (236, 2, 'A236', 3.22, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (237, 2, 'A237', 2.78, NULL, 2, 29, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (238, 2, 'A238', 2.52, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (239, 2, 'A239', 3.15, NULL, 2, 28, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (240, 2, 'A240', 2.68, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (241, 2, 'A241', 3.44, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (242, 2, 'A242', 3.45, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (243, 2, 'A243', 3.41, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (244, 2, 'A244', 2.87, NULL, 2, 21, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (245, 2, 'A245', 2.52, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (246, 2, 'A246', 3.43, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (247, 2, 'A247', 2.93, NULL, 2, 18, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (248, 2, 'A248', 3.47, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (249, 2, 'A249', 3.46, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (250, 2, 'A250', 3.35, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (251, 2, 'A251', 2.79, NULL, 2, 28, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (252, 2, 'A252', 2.89, NULL, 2, 20, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (253, 2, 'A253', 3.35, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (254, 2, 'A254', 2.82, NULL, 2, 25, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (255, 2, 'A255', 2.67, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (256, 2, 'A256', 3.06, NULL, 2, 21, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (257, 2, 'A257', 3.44, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (258, 2, 'A258', 3.20, NULL, 2, 32, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (259, 2, 'A259', 3.07, NULL, 2, 22, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (260, 2, 'A260', 2.60, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (261, 2, 'A261', 3.12, NULL, 2, 24, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (262, 2, 'A262', 3.49, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (263, 2, 'A263', 2.64, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (264, 2, 'A264', 3.02, NULL, 2, 19, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (265, 2, 'A265', 3.38, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (266, 2, 'A266', 3.24, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (267, 2, 'A267', 3.20, NULL, 2, 33, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (268, 2, 'A268', 3.20, NULL, 2, 33, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (269, 2, 'A269', 2.86, NULL, 2, 23, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (270, 2, 'A270', 2.79, NULL, 2, 28, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (271, 2, 'A271', 3.31, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (272, 2, 'A272', 3.31, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (273, 2, 'A273', 3.37, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (274, 2, 'A274', 3.41, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (275, 2, 'A275', 3.01, NULL, 2, 19, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (276, 2, 'A276', 3.00, NULL, 2, 17, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (277, 2, 'A277', 3.30, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (278, 2, 'A278', 3.15, NULL, 2, 29, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (279, 2, 'A279', 3.20, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (280, 2, 'A280', 3.30, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (281, 2, 'A281', 3.39, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (282, 2, 'A282', 2.84, NULL, 2, 24, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (283, 2, 'A283', 2.88, NULL, 2, 21, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (284, 2, 'A284', 2.59, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (285, 2, 'A285', 3.08, NULL, 2, 23, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (286, 2, 'A286', 2.54, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (287, 2, 'A287', 2.97, NULL, 2, 18, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (288, 2, 'A288', 3.04, NULL, 2, 20, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (289, 2, 'A289', 2.79, NULL, 2, 27, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (290, 2, 'A290', 3.09, NULL, 2, 23, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (291, 2, 'A291', 2.53, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (292, 2, 'A292', 2.54, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (293, 2, 'A293', 3.32, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (294, 2, 'A294', 2.86, NULL, 2, 22, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (295, 2, 'A295', 2.63, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (296, 2, 'A296', 3.02, NULL, 2, 19, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (297, 2, 'A297', 3.27, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (298, 2, 'A298', 2.72, NULL, 2, 33, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (299, 2, 'A299', 3.12, NULL, 2, 25, 1, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (300, 2, 'A300', 2.59, NULL, 1, NULL, 0, '2026-03-21 16:31:29', 1);
INSERT INTO `durians` VALUES (301, 4, 'A001', 3.20, NULL, 2, 69, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (302, 4, 'A002', 2.79, NULL, 2, 51, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (303, 4, 'A003', 2.73, NULL, 2, 73, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (304, 4, 'A004', 3.05, NULL, 2, 53, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (305, 4, 'A005', 3.22, NULL, 2, 41, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (306, 4, 'A006', 2.92, NULL, 2, 55, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (307, 4, 'A007', 3.48, NULL, 2, 57, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (308, 4, 'A008', 3.18, NULL, 2, 39, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (309, 4, 'A009', 2.98, NULL, 2, 77, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (310, 4, 'A010', 2.89, NULL, 2, 66, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (311, 4, 'A011', 2.84, NULL, 2, 68, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (312, 4, 'A012', 3.23, NULL, 2, 61, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (313, 4, 'A013', 2.94, NULL, 2, 47, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (314, 4, 'A014', 2.56, NULL, 2, 81, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (315, 4, 'A015', 2.90, NULL, 2, 50, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (316, 4, 'A016', 3.24, NULL, 1, NULL, 0, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (317, 4, 'A017', 2.68, NULL, 2, 79, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (318, 4, 'A018', 2.68, NULL, 2, 36, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (319, 4, 'A019', 3.03, NULL, 2, 41, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (320, 4, 'A020', 3.03, NULL, 2, 34, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (321, 4, 'A021', 3.13, NULL, 2, 79, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (322, 4, 'A022', 3.35, NULL, 2, 55, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (323, 4, 'A023', 3.22, NULL, 2, 60, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (324, 4, 'A024', 3.11, NULL, 2, 61, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (325, 4, 'A025', 3.22, NULL, 2, 34, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (326, 4, 'A026', 2.82, NULL, 2, 40, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (327, 4, 'A027', 2.86, NULL, 2, 38, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (328, 4, 'A028', 2.73, NULL, 2, 35, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (329, 4, 'A029', 2.79, NULL, 2, 42, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (330, 4, 'A030', 3.13, NULL, 2, 37, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (331, 4, 'A031', 2.59, NULL, 2, 46, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (332, 4, 'A032', 2.93, NULL, 1, NULL, 0, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (333, 4, 'A033', 2.93, NULL, 2, 50, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (334, 4, 'A034', 2.99, NULL, 2, 37, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (335, 4, 'A035', 2.93, NULL, 2, 43, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (336, 4, 'A036', 2.81, NULL, 2, 80, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (337, 4, 'A037', 2.93, NULL, 2, 79, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (338, 4, 'A038', 3.39, NULL, 2, 46, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (339, 4, 'A039', 3.44, NULL, 2, 78, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (340, 4, 'A040', 3.00, NULL, 2, 47, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (341, 4, 'A041', 3.12, NULL, 2, 59, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (342, 4, 'A042', 2.62, NULL, 2, 77, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (343, 4, 'A043', 2.82, NULL, 2, 56, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (344, 4, 'A044', 2.91, NULL, 2, 75, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (345, 4, 'A045', 3.37, NULL, 2, 80, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (346, 4, 'A046', 2.75, NULL, 2, 54, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (347, 4, 'A047', 2.98, NULL, 2, 37, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (348, 4, 'A048', 3.49, NULL, 2, 45, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (349, 4, 'A049', 3.02, NULL, 2, 60, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (350, 4, 'A050', 3.11, NULL, 2, 61, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (351, 4, 'A051', 2.62, NULL, 2, 60, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (352, 4, 'A052', 3.33, NULL, 2, 58, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (353, 4, 'A053', 3.10, NULL, 2, 59, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (354, 4, 'A054', 3.05, NULL, 2, 63, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (355, 4, 'A055', 2.84, NULL, 2, 71, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (356, 4, 'A056', 2.80, NULL, 2, 63, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (357, 4, 'A057', 2.92, NULL, 2, 64, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (358, 4, 'A058', 3.18, NULL, 2, 67, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (359, 4, 'A059', 3.38, NULL, 2, 79, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (360, 4, 'A060', 3.01, NULL, 2, 67, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (361, 4, 'A061', 3.17, NULL, 2, 74, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (362, 4, 'A062', 3.09, NULL, 2, 48, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (363, 4, 'A063', 3.12, NULL, 2, 50, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (364, 4, 'A064', 3.17, NULL, 2, 74, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (365, 4, 'A065', 3.34, NULL, 2, 42, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (366, 4, 'A066', 2.58, NULL, 2, 65, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (367, 4, 'A067', 3.26, NULL, 2, 36, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (368, 4, 'A068', 2.74, NULL, 2, 45, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (369, 4, 'A069', 2.69, NULL, 2, 55, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (370, 4, 'A070', 3.07, NULL, 2, 64, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (371, 4, 'A071', 2.60, NULL, 2, 75, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (372, 4, 'A072', 3.39, NULL, 2, 48, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (373, 4, 'A073', 3.13, NULL, 2, 45, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (374, 4, 'A074', 3.22, NULL, 2, 57, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (375, 4, 'A075', 2.52, NULL, 2, 47, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (376, 4, 'A076', 3.09, NULL, 2, 74, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (377, 4, 'A077', 3.06, NULL, 2, 77, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (378, 4, 'A078', 2.66, NULL, 2, 48, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (379, 4, 'A079', 2.65, NULL, 2, 67, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (380, 4, 'A080', 3.20, NULL, 2, 62, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (381, 4, 'A081', 2.82, NULL, 2, 43, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (382, 4, 'A082', 3.19, NULL, 2, 64, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (383, 4, 'A083', 3.05, NULL, 2, 67, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (384, 4, 'A084', 2.89, NULL, 2, 64, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (385, 4, 'A085', 3.43, NULL, 2, 76, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (386, 4, 'A086', 3.34, NULL, 2, 72, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (387, 4, 'A087', 2.86, NULL, 2, 71, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (388, 4, 'A088', 2.54, NULL, 2, 76, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (389, 4, 'A089', 2.80, NULL, 2, 38, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (390, 4, 'A090', 2.90, NULL, 2, 77, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (391, 4, 'A091', 3.20, NULL, 2, 42, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (392, 4, 'A092', 3.50, NULL, 2, 62, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (393, 4, 'A093', 2.86, NULL, 2, 58, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (394, 4, 'A094', 3.26, NULL, 2, 35, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (395, 4, 'A095', 3.09, NULL, 2, 59, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (396, 4, 'A096', 3.19, NULL, 2, 54, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (397, 4, 'A097', 2.65, NULL, 2, 44, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (398, 4, 'A098', 2.90, NULL, 2, 64, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (399, 4, 'A099', 2.74, NULL, 2, 60, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (400, 4, 'A100', 2.84, NULL, 2, 80, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (401, 4, 'A101', 3.01, NULL, 2, 40, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (402, 4, 'A102', 3.17, NULL, 2, 81, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (403, 4, 'A103', 2.61, NULL, 2, 36, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (404, 4, 'A104', 2.63, NULL, 2, 76, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (405, 4, 'A105', 2.82, NULL, 2, 56, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (406, 4, 'A106', 3.16, NULL, 2, 67, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (407, 4, 'A107', 3.35, NULL, 1, NULL, 0, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (408, 4, 'A108', 3.05, NULL, 2, 75, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (409, 4, 'A109', 3.35, NULL, 2, 75, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (410, 4, 'A110', 2.88, NULL, 2, 70, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (411, 4, 'A111', 2.82, NULL, 2, 68, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (412, 4, 'A112', 2.85, NULL, 2, 67, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (413, 4, 'A113', 2.67, NULL, 2, 70, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (414, 4, 'A114', 3.33, NULL, 2, 34, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (415, 4, 'A115', 2.84, NULL, 2, 41, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (416, 4, 'A116', 3.05, NULL, 2, 69, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (417, 4, 'A117', 3.08, NULL, 2, 52, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (418, 4, 'A118', 3.02, NULL, 2, 38, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (419, 4, 'A119', 2.50, NULL, 2, 71, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (420, 4, 'A120', 3.49, NULL, 1, NULL, 0, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (421, 4, 'A121', 3.41, NULL, 2, 76, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (422, 4, 'A122', 2.71, NULL, 2, 66, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (423, 4, 'A123', 2.79, NULL, 2, 65, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (424, 4, 'A124', 3.02, NULL, 2, 48, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (425, 4, 'A125', 3.40, NULL, 2, 70, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (426, 4, 'A126', 3.48, NULL, 2, 52, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (427, 4, 'A127', 2.76, NULL, 2, 78, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (428, 4, 'A128', 3.06, NULL, 2, 58, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (429, 4, 'A129', 3.31, NULL, 2, 66, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (430, 4, 'A130', 2.89, NULL, 2, 36, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (431, 4, 'A131', 3.23, NULL, 2, 66, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (432, 4, 'A132', 2.66, NULL, 2, 68, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (433, 4, 'A133', 3.10, NULL, 2, 51, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (434, 4, 'A134', 3.37, NULL, 2, 47, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (435, 4, 'A135', 3.48, NULL, 1, NULL, 0, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (436, 4, 'A136', 2.58, NULL, 2, 52, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (437, 4, 'A137', 2.93, NULL, 2, 72, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (438, 4, 'A138', 2.70, NULL, 2, 39, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (439, 4, 'A139', 2.95, NULL, 2, 38, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (440, 4, 'A140', 3.05, NULL, 2, 72, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (441, 4, 'A141', 2.59, NULL, 2, 41, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (442, 4, 'A142', 2.80, NULL, 2, 61, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (443, 4, 'A143', 3.43, NULL, 1, NULL, 0, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (444, 4, 'A144', 3.07, NULL, 2, 54, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (445, 4, 'A145', 2.96, NULL, 2, 46, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (446, 4, 'A146', 3.25, NULL, 2, 81, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (447, 4, 'A147', 3.24, NULL, 2, 45, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (448, 4, 'A148', 2.55, NULL, 2, 42, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (449, 4, 'A149', 3.21, NULL, 2, 60, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (450, 4, 'A150', 3.34, NULL, 2, 65, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (451, 4, 'A151', 2.67, NULL, 2, 44, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (452, 4, 'A152', 3.28, NULL, 2, 50, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (453, 4, 'A153', 2.79, NULL, 2, 53, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (454, 4, 'A154', 2.81, NULL, 2, 56, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (455, 4, 'A155', 3.17, NULL, 2, 52, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (456, 4, 'A156', 2.61, NULL, 2, 49, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (457, 4, 'A157', 3.16, NULL, 2, 49, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (458, 4, 'A158', 3.39, NULL, 2, 73, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (459, 4, 'A159', 3.20, NULL, 2, 44, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (460, 4, 'A160', 2.94, NULL, 2, 43, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (461, 4, 'A161', 2.94, NULL, 2, 36, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (462, 4, 'A162', 3.27, NULL, 2, 71, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (463, 4, 'A163', 3.07, NULL, 2, 53, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (464, 4, 'A164', 2.58, NULL, 2, 69, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (465, 4, 'A165', 3.08, NULL, 2, 60, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (466, 4, 'A166', 3.31, NULL, 2, 40, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (467, 4, 'A167', 2.84, NULL, 2, 40, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (468, 4, 'A168', 3.43, NULL, 1, NULL, 0, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (469, 4, 'A169', 3.25, NULL, 1, NULL, 0, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (470, 4, 'A170', 3.07, NULL, 2, 46, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (471, 4, 'A171', 3.25, NULL, 2, 43, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (472, 4, 'A172', 2.58, NULL, 2, 78, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (473, 4, 'A173', 3.36, NULL, 2, 81, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (474, 4, 'A174', 3.32, NULL, 2, 76, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (475, 4, 'A175', 3.41, NULL, 2, 78, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (476, 4, 'A176', 2.63, NULL, 2, 49, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (477, 4, 'A177', 2.58, NULL, 2, 58, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (478, 4, 'A178', 2.64, NULL, 2, 45, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (479, 4, 'A179', 2.90, NULL, 2, 71, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (480, 4, 'A180', 2.92, NULL, 2, 49, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (481, 4, 'A181', 3.06, NULL, 2, 73, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (482, 4, 'A182', 2.62, NULL, 2, 51, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (483, 4, 'A183', 2.70, NULL, 2, 53, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (484, 4, 'A184', 3.31, NULL, 2, 44, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (485, 4, 'A185', 2.97, NULL, 2, 38, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (486, 4, 'A186', 3.31, NULL, 2, 65, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (487, 4, 'A187', 2.51, NULL, 2, 78, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (488, 4, 'A188', 3.05, NULL, 2, 44, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (489, 4, 'A189', 3.43, NULL, 2, 56, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (490, 4, 'A190', 3.08, NULL, 2, 63, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (491, 4, 'A191', 2.71, NULL, 2, 40, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (492, 4, 'A192', 3.22, NULL, 2, 69, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (493, 4, 'A193', 2.88, NULL, 2, 73, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (494, 4, 'A194', 3.17, NULL, 2, 59, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (495, 4, 'A195', 2.53, NULL, 2, 52, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (496, 4, 'A196', 3.14, NULL, 2, 55, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (497, 4, 'A197', 2.53, NULL, 2, 70, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (498, 4, 'A198', 3.24, NULL, 2, 63, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (499, 4, 'A199', 2.97, NULL, 2, 72, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (500, 4, 'A200', 2.62, NULL, 2, 57, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (501, 4, 'A201', 3.04, NULL, 2, 34, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (502, 4, 'A202', 2.57, NULL, 2, 62, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (503, 4, 'A203', 3.15, NULL, 2, 65, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (504, 4, 'A204', 3.50, NULL, 2, 71, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (505, 4, 'A205', 3.27, NULL, 2, 46, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (506, 4, 'A206', 3.07, NULL, 2, 81, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (507, 4, 'A207', 2.60, NULL, 2, 75, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (508, 4, 'A208', 3.20, NULL, 2, 61, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (509, 4, 'A209', 3.16, NULL, 2, 40, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (510, 4, 'A210', 2.55, NULL, 2, 34, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (511, 4, 'A211', 3.29, NULL, 2, 35, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (512, 4, 'A212', 3.02, NULL, 2, 66, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (513, 4, 'A213', 2.93, NULL, 2, 56, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (514, 4, 'A214', 3.29, NULL, 2, 53, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (515, 4, 'A215', 2.91, NULL, 2, 53, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (516, 4, 'A216', 2.98, NULL, 2, 77, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (517, 4, 'A217', 2.68, NULL, 2, 37, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (518, 4, 'A218', 2.82, NULL, 2, 65, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (519, 4, 'A219', 3.35, NULL, 2, 51, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (520, 4, 'A220', 2.69, NULL, 2, 57, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (521, 4, 'A221', 2.92, NULL, 2, 70, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (522, 4, 'A222', 3.49, NULL, 2, 35, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (523, 4, 'A223', 2.74, NULL, 2, 68, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (524, 4, 'A224', 3.42, NULL, 2, 49, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (525, 4, 'A225', 3.42, NULL, 2, 39, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (526, 4, 'A226', 2.59, NULL, 2, 35, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (527, 4, 'A227', 2.96, NULL, 2, 57, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (528, 4, 'A228', 3.00, NULL, 2, 55, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (529, 4, 'A229', 2.81, NULL, 2, 66, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (530, 4, 'A230', 2.55, NULL, 2, 62, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (531, 4, 'A231', 2.74, NULL, 2, 62, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (532, 4, 'A232', 2.60, NULL, 2, 72, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (533, 4, 'A233', 2.74, NULL, 2, 55, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (534, 4, 'A234', 3.31, NULL, 1, NULL, 0, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (535, 4, 'A235', 3.39, NULL, 2, 73, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (536, 4, 'A236', 2.54, NULL, 2, 76, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (537, 4, 'A237', 2.80, NULL, 2, 63, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (538, 4, 'A238', 3.48, NULL, 2, 51, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (539, 4, 'A239', 3.04, NULL, 2, 39, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (540, 4, 'A240', 3.13, NULL, 2, 58, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (541, 4, 'A241', 2.51, NULL, 2, 51, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (542, 4, 'A242', 2.98, NULL, 2, 72, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (543, 4, 'A243', 3.49, NULL, 2, 80, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (544, 4, 'A244', 2.88, NULL, 2, 50, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (545, 4, 'A245', 2.60, NULL, 2, 46, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (546, 4, 'A246', 2.96, NULL, 2, 64, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (547, 4, 'A247', 3.46, NULL, 1, NULL, 0, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (548, 4, 'A248', 2.84, NULL, 2, 58, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (549, 4, 'A249', 3.30, NULL, 2, 78, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (550, 4, 'A250', 3.30, NULL, 2, 38, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (551, 4, 'A251', 2.71, NULL, 2, 34, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (552, 4, 'A252', 2.94, NULL, 2, 79, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (553, 4, 'A253', 3.22, NULL, 2, 74, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (554, 4, 'A254', 2.91, NULL, 2, 41, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (555, 4, 'A255', 2.69, NULL, 2, 59, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (556, 4, 'A256', 3.47, NULL, 2, 47, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (557, 4, 'A257', 3.15, NULL, 2, 69, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (558, 4, 'A258', 3.37, NULL, 2, 68, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (559, 4, 'A259', 2.53, NULL, 2, 74, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (560, 4, 'A260', 2.77, NULL, 2, 43, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (561, 4, 'A261', 3.00, NULL, 2, 56, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (562, 4, 'A262', 2.57, NULL, 2, 81, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (563, 4, 'A263', 3.49, NULL, 2, 37, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (564, 4, 'A264', 2.74, NULL, 2, 48, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (565, 4, 'A265', 2.87, NULL, 2, 54, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (566, 4, 'A266', 2.71, NULL, 2, 74, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (567, 4, 'A267', 2.61, NULL, 2, 37, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (568, 4, 'A268', 2.73, NULL, 2, 54, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (569, 4, 'A269', 2.80, NULL, 2, 80, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (570, 4, 'A270', 3.13, NULL, 2, 49, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (571, 4, 'A271', 2.78, NULL, 2, 59, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (572, 4, 'A272', 2.86, NULL, 2, 42, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (573, 4, 'A273', 2.51, NULL, 2, 61, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (574, 4, 'A274', 2.87, NULL, 2, 39, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (575, 4, 'A275', 3.03, NULL, 2, 63, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (576, 4, 'A276', 2.66, NULL, 2, 47, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (577, 4, 'A277', 3.10, NULL, 2, 44, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (578, 4, 'A278', 2.79, NULL, 2, 79, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (579, 4, 'A279', 3.13, NULL, 2, 52, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (580, 4, 'A280', 2.53, NULL, 2, 80, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (581, 4, 'A281', 3.39, NULL, 2, 77, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (582, 4, 'A282', 2.52, NULL, 2, 35, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (583, 4, 'A283', 2.63, NULL, 2, 39, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (584, 4, 'A284', 3.28, NULL, 2, 43, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (585, 4, 'A285', 2.55, NULL, 2, 73, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (586, 4, 'A286', 3.21, NULL, 1, NULL, 0, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (587, 4, 'A287', 3.47, NULL, 2, 68, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (588, 4, 'A288', 3.37, NULL, 2, 75, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (589, 4, 'A289', 3.21, NULL, 2, 42, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (590, 4, 'A290', 3.46, NULL, 1, NULL, 0, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (591, 4, 'A291', 2.93, NULL, 2, 57, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (592, 4, 'A292', 3.37, NULL, 2, 62, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (593, 4, 'A293', 2.86, NULL, 2, 50, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (594, 4, 'A294', 3.43, NULL, 2, 70, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (595, 4, 'A295', 2.65, NULL, 2, 69, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (596, 4, 'A296', 3.44, NULL, 2, 36, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (597, 4, 'A297', 3.33, NULL, 2, 41, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (598, 4, 'A298', 3.35, NULL, 2, 54, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (599, 4, 'A299', 2.62, NULL, 2, 45, 1, '2026-03-22 18:24:29', 1);
INSERT INTO `durians` VALUES (600, 4, 'A300', 3.10, NULL, 2, 48, 1, '2026-03-22 18:24:29', 1);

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
-- Table structure for hardware_logs
-- ----------------------------
DROP TABLE IF EXISTS `hardware_logs`;
CREATE TABLE `hardware_logs`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `durian_id` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL,
  `led_ip` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL,
  `led_port` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL,
  `operation` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL,
  `status` int(11) NULL DEFAULT NULL,
  `create_time` datetime NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of hardware_logs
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
-- Table structure for orders
-- ----------------------------
DROP TABLE IF EXISTS `orders`;
CREATE TABLE `orders`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `order_id` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `user_id` int(11) NOT NULL,
  `package_type` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `amount` decimal(10, 2) NOT NULL,
  `pay_type` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL,
  `status` int(11) NULL DEFAULT NULL,
  `expire_time` datetime NULL DEFAULT NULL,
  `pay_time` datetime NULL DEFAULT NULL,
  `created_at` datetime NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `order_id`(`order_id`) USING BTREE,
  INDEX `user_id`(`user_id`) USING BTREE,
  CONSTRAINT `orders_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of orders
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
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `idx_batch_group`(`batch_id`, `group_no`) USING BTREE,
  INDEX `idx_user_batch`(`user_id`, `batch_id`) USING BTREE,
  CONSTRAINT `packing_groups_ibfk_1` FOREIGN KEY (`batch_id`) REFERENCES `sorting_batches` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `packing_groups_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 82 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of packing_groups
-- ----------------------------
INSERT INTO `packing_groups` VALUES (1, 1, 1, 17.80, 18.20, 17.87, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (2, 1, 2, 17.80, 18.20, 17.81, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (3, 1, 3, 17.80, 18.20, 17.98, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (4, 1, 4, 17.80, 18.20, 17.85, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (5, 1, 5, 17.80, 18.20, 17.81, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (6, 1, 6, 17.80, 18.20, 17.89, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (7, 1, 7, 17.80, 18.20, 17.99, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (8, 1, 8, 17.80, 18.20, 17.93, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (9, 1, 9, 17.80, 18.20, 17.90, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (10, 1, 10, 17.80, 18.20, 17.88, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (11, 1, 11, 17.80, 18.20, 17.92, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (12, 1, 12, 17.80, 18.20, 17.92, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (13, 1, 13, 17.80, 18.20, 18.00, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (14, 1, 14, 17.80, 18.20, 18.03, 6, 80, 'red', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (15, 1, 15, 17.80, 18.20, 18.07, 6, 80, 'red', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (16, 1, 16, 17.80, 18.20, 18.09, 6, 80, 'red', 0, NULL, 1, NULL, '2026-03-20 23:43:25', 1);
INSERT INTO `packing_groups` VALUES (17, 2, 1, 17.80, 18.20, 18.00, 6, 100, 'green', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (18, 2, 2, 17.80, 18.20, 17.84, 6, 100, 'green', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (19, 2, 3, 17.80, 18.20, 17.90, 6, 100, 'green', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (20, 2, 4, 17.80, 18.20, 17.93, 6, 100, 'green', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (21, 2, 5, 17.80, 18.20, 17.81, 6, 100, 'green', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (22, 2, 6, 17.80, 18.20, 17.82, 6, 100, 'green', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (23, 2, 7, 17.80, 18.20, 17.83, 6, 100, 'green', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (24, 2, 8, 17.80, 18.20, 17.86, 6, 100, 'green', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (25, 2, 9, 17.80, 18.20, 17.87, 6, 100, 'green', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (26, 2, 10, 17.80, 18.20, 17.85, 6, 100, 'green', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (27, 2, 11, 17.80, 18.20, 17.83, 6, 100, 'green', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (28, 2, 12, 17.80, 18.20, 17.82, 6, 100, 'green', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (29, 2, 13, 17.80, 18.20, 17.81, 6, 100, 'green', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (30, 2, 14, 17.80, 18.20, 17.36, 6, 60, 'red', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (31, 2, 15, 17.80, 18.20, 17.33, 6, 60, 'red', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (32, 2, 16, 17.80, 18.20, 17.80, 6, 100, 'green', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (33, 2, 17, 17.80, 18.20, 17.30, 6, 60, 'red', 0, NULL, 5, NULL, '2026-03-21 23:28:23', 1);
INSERT INTO `packing_groups` VALUES (34, 4, 1, 17.80, 18.20, 17.88, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (35, 4, 2, 17.80, 18.20, 17.88, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (36, 4, 3, 17.80, 18.20, 17.82, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (37, 4, 4, 17.80, 18.20, 17.88, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (38, 4, 5, 17.80, 18.20, 17.90, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (39, 4, 6, 17.80, 18.20, 17.84, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (40, 4, 7, 17.80, 18.20, 17.85, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (41, 4, 8, 17.80, 18.20, 17.92, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (42, 4, 9, 17.80, 18.20, 17.95, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (43, 4, 10, 17.80, 18.20, 17.99, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (44, 4, 11, 17.80, 18.20, 17.98, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (45, 4, 12, 17.80, 18.20, 17.86, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (46, 4, 13, 17.80, 18.20, 17.88, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (47, 4, 14, 17.80, 18.20, 17.96, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (48, 4, 15, 17.80, 18.20, 18.00, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (49, 4, 16, 17.80, 18.20, 17.87, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (50, 4, 17, 17.80, 18.20, 17.97, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (51, 4, 18, 17.80, 18.20, 17.85, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (52, 4, 19, 17.80, 18.20, 17.97, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:08', 1);
INSERT INTO `packing_groups` VALUES (53, 4, 20, 17.80, 18.20, 17.81, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (54, 4, 21, 17.80, 18.20, 17.96, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (55, 4, 22, 17.80, 18.20, 17.84, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (56, 4, 23, 17.80, 18.20, 17.81, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (57, 4, 24, 17.80, 18.20, 17.90, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (58, 4, 25, 17.80, 18.20, 17.80, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (59, 4, 26, 17.80, 18.20, 17.95, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (60, 4, 27, 17.80, 18.20, 17.89, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (61, 4, 28, 17.80, 18.20, 17.96, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (62, 4, 29, 17.80, 18.20, 17.93, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (63, 4, 30, 17.80, 18.20, 18.00, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (64, 4, 31, 17.80, 18.20, 17.93, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (65, 4, 32, 17.80, 18.20, 17.99, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (66, 4, 33, 17.80, 18.20, 17.97, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (67, 4, 34, 17.80, 18.20, 17.90, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (68, 4, 35, 17.80, 18.20, 17.90, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (69, 4, 36, 17.80, 18.20, 17.85, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (70, 4, 37, 17.80, 18.20, 17.83, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (71, 4, 38, 17.80, 18.20, 17.87, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (72, 4, 39, 17.80, 18.20, 17.87, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (73, 4, 40, 17.80, 18.20, 18.00, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (74, 4, 41, 17.80, 18.20, 17.89, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (75, 4, 42, 17.80, 18.20, 17.88, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (76, 4, 43, 17.80, 18.20, 17.87, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (77, 4, 44, 17.80, 18.20, 17.93, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (78, 4, 45, 17.80, 18.20, 18.00, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (79, 4, 46, 17.80, 18.20, 17.85, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (80, 4, 47, 17.80, 18.20, 17.84, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);
INSERT INTO `packing_groups` VALUES (81, 4, 48, 17.80, 18.20, 17.98, 6, 100, 'green', 0, NULL, 1, NULL, '2026-03-22 18:25:09', 1);

-- ----------------------------
-- Table structure for role_permissions
-- ----------------------------
DROP TABLE IF EXISTS `role_permissions`;
CREATE TABLE `role_permissions`  (
  `role_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`role_id`, `permission_id`) USING BTREE,
  INDEX `permission_id`(`permission_id`) USING BTREE,
  CONSTRAINT `role_permissions_ibfk_1` FOREIGN KEY (`role_id`) REFERENCES `admin_roles` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT,
  CONSTRAINT `role_permissions_ibfk_2` FOREIGN KEY (`permission_id`) REFERENCES `admin_permissions` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of role_permissions
-- ----------------------------
INSERT INTO `role_permissions` VALUES (1, 1);
INSERT INTO `role_permissions` VALUES (2, 1);
INSERT INTO `role_permissions` VALUES (1, 2);
INSERT INTO `role_permissions` VALUES (1, 3);
INSERT INTO `role_permissions` VALUES (1, 4);
INSERT INTO `role_permissions` VALUES (1, 5);
INSERT INTO `role_permissions` VALUES (2, 5);
INSERT INTO `role_permissions` VALUES (1, 6);
INSERT INTO `role_permissions` VALUES (2, 6);
INSERT INTO `role_permissions` VALUES (1, 7);
INSERT INTO `role_permissions` VALUES (2, 7);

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
  `total_count` int(11) NULL DEFAULT 0 COMMENT '本批次总个数',
  `status` tinyint(4) NULL DEFAULT 1 COMMENT '1:待处理, 2:已分组, 3:已完成',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `is_archived` tinyint(1) NOT NULL DEFAULT 0 COMMENT '是否归档，用于数据清理 0-未归档 1-已归档',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `batch_no`(`batch_no`) USING BTREE,
  INDEX `user_id`(`user_id`) USING BTREE,
  CONSTRAINT `sorting_batches_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 5 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of sorting_batches
-- ----------------------------
INSERT INTO `sorting_batches` VALUES (1, 1, 'BAT-20260317205503', 'A', '泰国', 100, 2, '2026-03-17 20:55:03', 0);
INSERT INTO `sorting_batches` VALUES (2, 1, 'BAT-20260321163128', 'A', '越南', 200, 2, '2026-03-21 16:31:28', 0);
INSERT INTO `sorting_batches` VALUES (4, 1, 'BAT-20260322182429', 'A', '马来西亚', 300, 2, '2026-03-22 18:24:29', 0);

-- ----------------------------
-- Table structure for subscription_plans
-- ----------------------------
DROP TABLE IF EXISTS `subscription_plans`;
CREATE TABLE `subscription_plans`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `plan_code` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '套餐代码：free, pro, enterprise',
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '显示名称：专业版',
  `description` text CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL COMMENT '详细说明',
  `max_batches_per_month` int(11) NULL DEFAULT 0 COMMENT '0=无限制',
  `max_durians_per_batch` int(11) NULL DEFAULT 0,
  `features` json NULL COMMENT '{\"mqtt\":true, \"custom_dict\":false, \"export_excel\":true}',
  `price` decimal(10, 2) NULL DEFAULT 0.00 COMMENT '月费（单位：元）',
  `is_active` tinyint(1) NULL DEFAULT 1 COMMENT '是否可被新用户选择',
  `sort_order` int(11) NULL DEFAULT 0,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `plan_code`(`plan_code`) USING BTREE,
  INDEX `idx_code`(`plan_code`) USING BTREE,
  INDEX `idx_active`(`is_active`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 4 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of subscription_plans
-- ----------------------------
INSERT INTO `subscription_plans` VALUES (1, 'free', '体检版', '体检版', 5, 100, '{\"mqtt\": false, \"custom_dict\": false, \"export_excel\": false}', 0.00, 1, 0, '2026-03-22 23:18:17');
INSERT INTO `subscription_plans` VALUES (2, 'pro', '专业版', '专业版，即包年服务', 0, 0, '{\"mqtt\": false, \"custom_dict\": false, \"export_excel\": false}', 499.00, 1, 3, '2026-03-23 12:33:15');
INSERT INTO `subscription_plans` VALUES (3, 'month', '包月版', '包月服务，总共30次批次处理，每批数量最多200个。', 30, 200, '{\"mqtt\": false, \"custom_dict\": false, \"export_excel\": false}', 999.00, 1, 2, '2026-03-23 12:35:29');

-- ----------------------------
-- Table structure for subscriptions
-- ----------------------------
DROP TABLE IF EXISTS `subscriptions`;
CREATE TABLE `subscriptions`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `plan_id` int(11) NOT NULL COMMENT '引用 subscription_plans.id',
  `plan_code` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '冗余存储，便于查询',
  `start_time` datetime NOT NULL,
  `end_time` datetime NOT NULL,
  `status` tinyint(4) NULL DEFAULT 1 COMMENT '1=有效, 0=过期, 2=取消, 3=试用',
  `override_features` json NULL COMMENT '临时覆盖套餐功能',
  `override_max_batches` int(11) NULL DEFAULT NULL COMMENT '若非NULL，则覆盖套餐默认值',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `plan_id`(`plan_id`) USING BTREE,
  INDEX `idx_user_status`(`user_id`, `status`) USING BTREE,
  INDEX `idx_end_time`(`end_time`) USING BTREE,
  CONSTRAINT `subscriptions_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT,
  CONSTRAINT `subscriptions_ibfk_2` FOREIGN KEY (`plan_id`) REFERENCES `subscription_plans` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of subscriptions
-- ----------------------------

-- ----------------------------
-- Table structure for system_dicts
-- ----------------------------
DROP TABLE IF EXISTS `system_dicts`;
CREATE TABLE `system_dicts`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `type` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '字典类型：fruit_type, origin, light_strategy...',
  `code` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '字典值代码，如 A, thailand',
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '显示名称，如 金枕A, 泰国',
  `sort_order` int(11) NULL DEFAULT 0 COMMENT '排序',
  `is_active` tinyint(1) NULL DEFAULT 1,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `uk_type_code`(`type`, `code`) USING BTREE,
  INDEX `idx_type`(`type`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 19 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of system_dicts
-- ----------------------------
INSERT INTO `system_dicts` VALUES (1, 'gender', 'male', '男', 1, 1, '2026-03-18 12:35:27');
INSERT INTO `system_dicts` VALUES (2, 'gender', 'female', '女', 2, 1, '2026-03-18 12:35:27');
INSERT INTO `system_dicts` VALUES (3, 'gender', 'other', '其他', 3, 1, '2026-03-18 12:35:27');
INSERT INTO `system_dicts` VALUES (4, 'order_status', 'pending', '待处理', 1, 1, '2026-03-18 12:35:27');
INSERT INTO `system_dicts` VALUES (5, 'order_status', 'processing', '处理中', 2, 1, '2026-03-18 12:35:27');
INSERT INTO `system_dicts` VALUES (6, 'order_status', 'completed', '已完成', 3, 1, '2026-03-18 12:35:27');
INSERT INTO `system_dicts` VALUES (7, 'order_status', 'cancelled', '已取消', 4, 1, '2026-03-18 12:35:27');
INSERT INTO `system_dicts` VALUES (8, 'fruit_type', 'A', 'A果', 1, 1, '2026-03-18 12:35:27');
INSERT INTO `system_dicts` VALUES (9, 'fruit_type', 'B', 'B果', 2, 1, '2026-03-18 12:35:27');
INSERT INTO `system_dicts` VALUES (10, 'fruit_type', 'C', 'C果', 3, 1, '2026-03-18 12:35:27');
INSERT INTO `system_dicts` VALUES (12, 'origin', '泰国', '泰国', 1, 1, '2026-03-19 12:44:34');
INSERT INTO `system_dicts` VALUES (13, 'origin', '越南', '越南', 2, 1, '2026-03-19 12:44:55');
INSERT INTO `system_dicts` VALUES (14, 'origin', '马来西亚', '马来西亚', 3, 1, '2026-03-19 12:45:03');
INSERT INTO `system_dicts` VALUES (15, 'origin', '印度尼西亚', '印度尼西亚', 4, 1, '2026-03-19 12:45:13');
INSERT INTO `system_dicts` VALUES (16, 'origin', '老挝', '老挝', 5, 1, '2026-03-19 12:45:25');
INSERT INTO `system_dicts` VALUES (17, 'origin', '柬埔寨', '柬埔寨', 6, 1, '2026-03-19 12:45:36');
INSERT INTO `system_dicts` VALUES (18, 'origin', '缅甸', '缅甸', 7, 1, '2026-03-19 12:45:48');

-- ----------------------------
-- Table structure for system_messages
-- ----------------------------
DROP TABLE IF EXISTS `system_messages`;
CREATE TABLE `system_messages`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `title` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `content` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `target_type` int(11) NULL DEFAULT NULL,
  `target_user_ids` json NULL,
  `is_read_by_all` tinyint(1) NULL DEFAULT NULL,
  `created_by` int(11) NULL DEFAULT NULL,
  `created_at` datetime NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `created_by`(`created_by`) USING BTREE,
  INDEX `idx_created_at`(`created_at`) USING BTREE,
  CONSTRAINT `system_messages_ibfk_1` FOREIGN KEY (`created_by`) REFERENCES `admins` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of system_messages
-- ----------------------------
INSERT INTO `system_messages` VALUES (1, '你好，欢迎回来', '你好你好，欢迎回家', 0, '[]', 0, 1, '2026-03-19 14:32:54');
INSERT INTO `system_messages` VALUES (2, '今天必须得要跑步', '今天必须得要跑步今天必须得要跑步今天必须得要跑步', 1, '[1]', 0, 1, '2026-03-19 16:09:55');

-- ----------------------------
-- Table structure for user_message_reads
-- ----------------------------
DROP TABLE IF EXISTS `user_message_reads`;
CREATE TABLE `user_message_reads`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `message_id` int(11) NOT NULL,
  `is_read` tinyint(1) NULL DEFAULT NULL,
  `read_at` datetime NULL DEFAULT NULL,
  `created_at` datetime NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `idx_user_message`(`user_id`, `message_id`) USING BTREE,
  INDEX `message_id`(`message_id`) USING BTREE,
  INDEX `idx_read`(`is_read`) USING BTREE,
  CONSTRAINT `user_message_reads_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `user_message_reads_ibfk_2` FOREIGN KEY (`message_id`) REFERENCES `system_messages` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of user_message_reads
-- ----------------------------
INSERT INTO `user_message_reads` VALUES (1, 1, 1, 1, '2026-03-19 16:06:48', '2026-03-19 16:06:47');
INSERT INTO `user_message_reads` VALUES (2, 1, 2, 1, '2026-03-19 17:24:38', '2026-03-19 17:24:38');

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
) ENGINE = InnoDB AUTO_INCREMENT = 4 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of users
-- ----------------------------
INSERT INTO `users` VALUES (1, '13800138000', '$2b$12$fcm/JmTDxcaw.v0TZfHMf.eKsvPekD87joT16aXY8a0GR.RC2Lzbu', '智奥线业', '商先生', '13800138000', '智奥线业智奥线业智奥线业', 1, '2026-03-07 23:58:37');
INSERT INTO `users` VALUES (2, 'shangxb', '$2b$12$QE3aYwPxW62y3jFdwIhbM.VnysZwZBgWTdup6k6aAml2bJKnA91vu', '本佳汽车', '商先生', '18827633950', NULL, 1, '2026-03-20 13:09:45');
INSERT INTO `users` VALUES (3, 'xieqing', '$2b$12$OtvZ.TffOAj0b4Cqd6CdZu9gI2CH9dHboEAE68jLCRmmhN2M2VlOq', '仙桃本佳', 'xieqing', '15527788153', NULL, 0, '2026-03-23 11:22:39');

SET FOREIGN_KEY_CHECKS = 1;
