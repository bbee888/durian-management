from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models import User, Durian, PackingGroup, SortingBatch
from app.schemas import PackingMatchRequest, PackingAdjustRequest, PackingResetRequest, PackingCompleteRequest, ResponseModel
from app.dependencies import get_current_user
from datetime import datetime
from decimal import Decimal
from typing import Optional, List, Tuple
import uuid

router = APIRouter(prefix="/packing", tags=["装箱匹配"])

def find_combinations_fast(items, size, low, high, max_results=100):
    """
    快速组合搜索 - 当不需要 max_error_g 限制时使用
    
    优化：简单高效的贪心搜索，不追求找到最优解
    """
    import logging
    import random
    logger = logging.getLogger(__name__)
    
    n = len(items)
    if n < size:
        return []
    
    # 按重量排序
    sorted_items = sorted(items, key=lambda x: x[1])
    ids = [x[0] for x in sorted_items]
    weights = [x[1] for x in sorted_items]
    
    results = []
    path = []
    
    def dfs(start, remain, cur_sum):
        if len(results) >= max_results:
            return
        if remain == 0:
            if low <= cur_sum <= high:
                results.append((tuple(path), cur_sum))
            return
        if n - start < remain:
            return
        
        # 简单的上下界剪枝
        min_possible = cur_sum + sum(weights[i] for i in range(start, start + remain))
        if min_possible > high:
            return
        max_possible = cur_sum + sum(weights[i] for i in range(n - remain, n))
        if max_possible < low:
            return
        
        for i in range(start, n):
            if cur_sum + weights[i] > high:
                break
            path.append(ids[i])
            dfs(i + 1, remain - 1, cur_sum + weights[i])
            path.pop()

    dfs(0, size, 0)
    
    if len(results) > 1:
        # 随机打乱，避免总是选择相同的组合
        random.shuffle(results)
    
    return results


def find_combinations_strict(items, size, low, high, max_results=100, max_error_g=None):
    """
    严格组合搜索 - 当需要 max_error_g 限制时使用
    
    使用最大误差限制进行剪枝
    """
    import logging
    logger = logging.getLogger(__name__)
    
    n = len(items)
    if n < size:
        return []
    
    sorted_items = sorted(items, key=lambda x: x[1])
    ids = [x[0] for x in sorted_items]
    weights = [x[1] for x in sorted_items]
    
    results = []
    path = []
    
    def dfs(start, remain, cur_sum, min_w, max_w):
        if len(results) >= max_results:
            return
        if remain == 0:
            if low <= cur_sum <= high:
                weight_diff = max_w - min_w
                if max_error_g is None or weight_diff <= max_error_g:
                    results.append((tuple(path), cur_sum, weight_diff))
            return
        if n - start < remain:
            return
        
        # 上下界剪枝
        min_possible = cur_sum + sum(weights[i] for i in range(start, start + remain))
        if min_possible > high:
            return
        max_possible = cur_sum + sum(weights[i] for i in range(n - remain, n))
        if max_possible < low:
            return
        
        for i in range(start, n):
            w = weights[i]
            if cur_sum + w > high:
                break
            
            # max_error_g 剪枝
            if max_error_g is not None and remain < size:
                new_min = min(min_w, w)
                new_max = max(max_w, w)
                if new_max - new_min > max_error_g:
                    continue
            
            path.append(ids[i])
            new_min_w = min_w if min_w > 0 else w
            new_max_w = max_w if max_w > 0 else w
            dfs(i + 1, remain - 1, cur_sum + w, 
                min(new_min_w, w), max(new_max_w, w))
            path.pop()

    dfs(0, size, 0, 0, 0)
    
    # 按重量差异排序
    results.sort(key=lambda x: (x[2], -x[1]))
    
    # 返回格式兼容
    compatible = [(r[0], r[1]) for r in results]
    
    logger.info(f"[find_combinations_strict] size={size}, max_error_g={max_error_g}, 找到 {len(results)} 个")
    return compatible


def find_combinations(items, size, low, high, max_results=100, max_error_g=None):
    """
    深度优先搜索组合 - 统一入口
    
    根据是否有 max_error_g 选择合适的算法
    - 无 max_error_g：使用快速贪心算法
    - 有 max_error_g：使用带重量差异控制的严格搜索
    """
    if max_error_g is None:
        return find_combinations_fast(items, size, low, high, max_results)
    else:
        return find_combinations_strict(items, size, low, high, max_results, max_error_g)


def calculate_packing_groups(durians, box_count, target_min, target_max, priority_min, priority_max, max_error_g):
    """
    装箱算法：使用深度优先搜索、模拟退火、稀缺度评分等先进技术

    参数:
        durians: 可用榴莲列表
        box_count: 每箱榴莲数量
        target_min: 目标最小重量（单位：kg）
        target_max: 目标最大重量（单位：kg）
        priority_min: 优先级最小重量（单位：kg）
        priority_max: 优先级最大重量（单位：kg）
        max_error_g: 每箱内榴莲之间的最大重量差异（单位：克，当 max_error_g 为 None 时，不计算误差差异）
    """
    import logging
    import random
    from collections import defaultdict
    logger = logging.getLogger(__name__)

    logger.info(f"开始装箱计算 - 榴莲数量：{len(durians)}, 每箱数量：{box_count}")
    logger.info(f"目标重量范围：{target_min}-{target_max}kg")
    logger.info(f"接受范围：{priority_min:.2f}-{priority_max:.2f}kg (区间内都可以)")
    logger.info(f"箱内榴莲最大重量差异：{max_error_g}g")

    # 转换为0.01kg单位进行计算，避免浮点数误差
    target_min_g = int(round(target_min * 100))
    target_max_g = int(round(target_max * 100))
    priority_min_g = int(round(priority_min * 100))
    priority_max_g = int(round(priority_max * 100))

    # 创建榴莲数据格式
    durian_dict = {d.id: d for d in durians}
    int_data = [(d.id, int(round(float(d.weight) * 100))) for d in durians]
    low_int = priority_min_g
    high_int = priority_max_g

    # 使用模拟退火式贪心装箱
    remaining = int_data[:]
    random.shuffle(remaining)
    boxes = []
    temp = 5.0
    cooling = 0.95

    while True:
        if len(remaining) < box_count:
            break
        combos = find_combinations(remaining, box_count, low_int, high_int, max_results=500, max_error_g=max_error_g)
        if not combos:
            break

        # 计算稀缺度
        item_combo_cnt = defaultdict(int)
        for combo, _ in combos:
            for item in combo:
                item_combo_cnt[item] += 1

        def score(c):
            return sum(item_combo_cnt[item] for item in c[0])

        # 按得分排序
        combos.sort(key=score)
        best_score = score(combos[0])

        # 根据温度决定是否接受非最优
        chosen_idx = 0
        if temp > 0.1:
            # 随机选一个排名靠前的
            top_n = min(len(combos), max(2, int(5 / temp)))
            chosen_idx = random.randint(0, top_n-1)
        chosen_combo, total_w = combos[chosen_idx]

        # 转换为完整的榴莲对象
        selected_durians = [durian_dict[id_] for id_ in chosen_combo]
        boxes.append(selected_durians)
        chosen_set = set(chosen_combo)
        remaining = [item for item in remaining if item[0] not in chosen_set]
        temp *= cooling

    # 未匹配的榴莲列表
    unmatched_list = [durian_dict[id_] for id_, _ in remaining]

    logger.info(f"装箱计算完成")
    logger.info(f"  总榴莲数：{len(durians)}")
    logger.info(f"  已匹配：{len(durians) - len(unmatched_list)} 个")
    logger.info(f"  未匹配：{len(unmatched_list)} 个")
    logger.info(f"  生成箱数：{len(boxes)}")

    return boxes, unmatched_list


def annealed_pack(all_items, sizes_order, low, high, initial_temp=5.0, cooling=0.95, max_error_g=None):
    """
    模拟退火式贪心装箱
    每次选组合时，按概率接受非最优组合，增加探索。
    
    参数:
        max_error_g: 箱内榴莲最大重量差异（克），None表示不限制
    """
    import logging
    import random
    from collections import defaultdict
    logger = logging.getLogger(__name__)
    
    logger.info(f"[annealed_pack] max_error_g={max_error_g}")
    
    remaining = all_items[:]
    random.shuffle(remaining)
    boxes = []
    temp = initial_temp

    for size in sizes_order:
        while True:
            if len(remaining) < size:
                break
            combos = find_combinations(remaining, size, low, high, max_results=500, max_error_g=max_error_g)
            if not combos:
                break

            # 计算稀缺度
            item_combo_cnt = defaultdict(int)
            for combo, _ in combos:
                for item in combo:
                    item_combo_cnt[item] += 1

            def score(c):
                return sum(item_combo_cnt[item] for item in c[0])

            # 按得分排序
            combos.sort(key=score)

            # 根据温度决定是否接受非最优
            chosen_idx = 0
            if temp > 0.1:
                # 随机选一个排名靠前的
                top_n = min(len(combos), max(2, int(5 / temp)))
                chosen_idx = random.randint(0, top_n-1)
            chosen_combo, total_w = combos[chosen_idx]

            boxes.append((size, chosen_combo, total_w / 100.0))
            chosen_set = set(chosen_combo)
            remaining = [item for item in remaining if item[0] not in chosen_set]
            temp *= cooling

    return boxes, remaining


def annealed_pack_v2(all_items, sizes_order, low, high, initial_temp=5.0, cooling=0.95, max_error_g=None, target_center=None):
    """
    改进的模拟退火式贪心装箱
    
    返回: boxes = [(size, combo_ids, total_w, weight_diff), ...]
    """
    import logging
    import random
    from collections import defaultdict
    logger = logging.getLogger(__name__)
    
    remaining = all_items[:]
    random.shuffle(remaining)
    boxes = []
    temp = initial_temp

    for size in sizes_order:
        while True:
            if len(remaining) < size:
                break
            combos = find_combinations(remaining, size, low, high, max_results=100, max_error_g=max_error_g)
            if not combos:
                break

            # 计算稀缺度
            item_combo_cnt = defaultdict(int)
            for combo, _ in combos:
                for item in combo:
                    item_combo_cnt[item] += 1

            def score(c):
                combo_id = c[0]
                scarcity = sum(item_combo_cnt[item] for item in combo_id)
                return scarcity

            # 按得分排序
            combos_with_error = []
            for combo, total_w in combos:
                weights = [w for id_, w in remaining if id_ in combo]
                error = max(weights) - min(weights) if weights else 0
                combos_with_error.append((combo, total_w, error))
            
            combos_with_error.sort(key=lambda x: (x[2], -x[1]))  # 先按误差，再按重量

            # 根据温度决定是否接受非最优
            chosen_idx = 0
            if temp > 0.1:
                top_n = min(len(combos_with_error), max(2, int(5 / temp)))
                chosen_idx = random.randint(0, top_n-1)
            
            chosen_combo, total_w, weight_diff = combos_with_error[chosen_idx]

            boxes.append((size, chosen_combo, total_w / 100.0, weight_diff))
            chosen_set = set(chosen_combo)
            remaining = [item for item in remaining if item[0] not in chosen_set]
            temp *= cooling

    return boxes, remaining


def rescue_remaining(remaining_items, low, high, max_error_g=None, target_min=None, target_max=None):
    """
    尝试用任何数量的组合（2~9个）对剩余榴莲进行最后抢救。
    
    参数:
        max_error_g: 箱内榴莲最大重量差异（克），None表示不限制
        target_min: 每箱目标最小重量（kg），用于计算不同箱数的重量范围
        target_max: 每箱目标最大重量（kg）
    """
    import logging
    logger = logging.getLogger(__name__)
    
    if len(remaining_items) < 2:
        return [], remaining_items
    
    rescued_boxes = []
    
    # 重量范围：目标值 ±200g（而不是 ±20%）
    weight_tolerance_g = 200  # 重量误差 ±200g
    
    # 按数量从多到少尝试（9到2）
    for size in range(9, 1, -1):
        if len(remaining_items) < size:
            continue
        
        # 根据箱数计算合适的重量范围：目标值 ±200g
        if target_min is not None and target_max is not None:
            # 目标重量 = (target_min + target_max) / 2
            target_center = (target_min + target_max) / 2
            size_low = int((target_center - weight_tolerance_g) * 100)  # 目标中心 ±200g
            size_high = int((target_center + weight_tolerance_g) * 100)
            # 确保下限不低于 target_min
            size_low = max(size_low, int(target_min * 100 - 100))  # 最多再降低 100g
            # 确保上限不超过 target_max
            size_high = min(size_high, int(target_max * 100 + 100))  # 最多再提高 100g
        else:
            size_low = low
            size_high = high
        
        logger.info(f"[rescue_remaining] 尝试 {size} 头装, 范围: {size_low}-{size_high}g, max_error_g={max_error_g}")
        
        # 尝试找组合
        combos = find_combinations(remaining_items, size, size_low, size_high, max_results=200, max_error_g=max_error_g)
        
        if combos:
            logger.info(f"[rescue_remaining] {size} 头装找到 {len(combos)} 个组合")
            # 直接选第一个
            chosen_combo, total_w = combos[0]
            rescued_boxes.append((size, chosen_combo, total_w / 100.0))
            chosen_set = set(chosen_combo)
            remaining_items = [item for item in remaining_items if item[0] not in chosen_set]
            # 继续尝试同一 size，直到无法组
            while True:
                if len(remaining_items) < size:
                    break
                combos2 = find_combinations(remaining_items, size, size_low, size_high, max_results=100, max_error_g=max_error_g)
                if not combos2:
                    break
                chosen2, tw2 = combos2[0]
                rescued_boxes.append((size, chosen2, tw2 / 100.0))
                chosen_set2 = set(chosen2)
                remaining_items = [item for item in remaining_items if item[0] not in chosen_set2]
        else:
            logger.info(f"[rescue_remaining] {size} 头装未找到有效组合")
    
    logger.info(f"[rescue_remaining] 抢救完成: {len(rescued_boxes)} 箱, 剩余 {len(remaining_items)} 个榴莲")
    return rescued_boxes, remaining_items


def rescue_remaining_v2(remaining_items, low, high, max_error_g=None, target_min=None, target_max=None):
    """
    改进的剩余榴莲抢救算法
    
    返回: boxes = [(size, combo_ids, total_w, weight_diff), ...]
    """
    import logging
    logger = logging.getLogger(__name__)
    
    if len(remaining_items) < 2:
        return [], remaining_items
    
    rescued_boxes = []
    
    # 重量范围：目标值 ±200g（而不是 ±20%）
    weight_tolerance_g = 200  # 重量误差 ±200g
    
    # 按数量从多到少尝试（9到2）
    for size in range(9, 1, -1):
        if len(remaining_items) < size:
            continue
        
        # 根据箱数计算合适的重量范围：目标值 ±200g
        if target_min is not None and target_max is not None:
            target_center = (target_min + target_max) / 2
            size_low = int((target_center - weight_tolerance_g) * 100)
            size_high = int((target_center + weight_tolerance_g) * 100)
            # 确保下限不低于 target_min
            size_low = max(size_low, int(target_min * 100 - 100))
            # 确保上限不超过 target_max
            size_high = min(size_high, int(target_max * 100 + 100))
        else:
            size_low = low
            size_high = high
        
        logger.info(f"[rescue_remaining_v2] 尝试 {size} 头装, 范围: {size_low}-{size_high}g, max_error_g={max_error_g}")
        
        # 使用统一的 find_combinations
        combos = find_combinations(remaining_items, size, size_low, size_high, max_results=100, max_error_g=max_error_g)
        
        if combos:
            logger.info(f"[rescue_remaining_v2] {size} 头装找到 {len(combos)} 个组合")
            # 直接选第一个（已经按重量紧凑性排序）
            chosen_combo, total_w = combos[0]
            weights = [w for id_, w in remaining_items if id_ in chosen_combo]
            weight_diff = max(weights) - min(weights) if weights else 0
            rescued_boxes.append((size, chosen_combo, total_w / 100.0, weight_diff))
            chosen_set = set(chosen_combo)
            remaining_items = [item for item in remaining_items if item[0] not in chosen_set]
            
            # 继续尝试同一 size，直到无法组合
            while True:
                if len(remaining_items) < size:
                    break
                combos2 = find_combinations(remaining_items, size, size_low, size_high, max_results=100, max_error_g=max_error_g)
                if not combos2:
                    break
                chosen2, tw2 = combos2[0]
                weights2 = [w for id_, w in remaining_items if id_ in chosen2]
                weight_diff2 = max(weights2) - min(weights2) if weights2 else 0
                rescued_boxes.append((size, chosen2, tw2 / 100.0, weight_diff2))
                chosen_set2 = set(chosen2)
                remaining_items = [item for item in remaining_items if item[0] not in chosen_set2]
        else:
            logger.info(f"[rescue_remaining_v2] {size} 头装未找到有效组合")
    
    logger.info(f"[rescue_remaining_v2] 抢救完成: {len(rescued_boxes)} 箱, 剩余 {len(remaining_items)} 个榴莲")
    return rescued_boxes, remaining_items


def multi_box_count_optimization(durians, box_counts, target_min, target_max, priority_min, priority_max, max_error_g):
    """
    多箱数优化：高效算法
    
    根据是否有 max_error_g 选择不同的优化策略：
    - 无限制：快速贪心搜索，少量迭代
    - 有限制：更严格的搜索策略
    """
    import logging
    import random
    logger = logging.getLogger(__name__)
    
    logger.info(f"[multi_box_count_optimization] max_error_g={max_error_g}, 榴莲数量: {len(durians)}")
    
    # 箱规优先级
    sorted_box_counts = [6, 7, 8, 5, 9]
    
    # 转换为0.01kg单位
    priority_min_g = int(round(priority_min * 100))
    priority_max_g = int(round(priority_max * 100))
    
    # 创建榴莲数据
    durian_dict = {d.id: d for d in durians}
    int_data = [(d.id, int(round(float(d.weight) * 100))) for d in durians]
    low_int = priority_min_g
    high_int = priority_max_g
    
    # 分析榴莲重量分布
    weights = [w for _, w in int_data]
    weight_range = max(weights) - min(weights) if weights else 0
    logger.info(f"榴莲重量: min={min(weights)}g, max={max(weights)}g, 范围={weight_range}g")
    
    # 决定迭代次数
    if max_error_g is None:
        # 无限制模式：少量迭代即可
        iterations = min(20, max(3, len(durians) // 20))
    else:
        # 有限制模式：根据严格程度调整
        strict_mode = max_error_g < weight_range
        iterations = min(50, max(10, len(durians) // 5))
        if strict_mode:
            iterations = int(iterations * 1.5)
    
    logger.info(f"迭代次数: {iterations}")
    
    best_remaining = len(durians)
    best_boxes = None
    best_unmatched = None
    best_six_ratio = 0.0
    
    for it in range(iterations):
        # 打乱箱规顺序
        cur_sizes = sorted_box_counts[:]
        if it > 0:
            random.shuffle(cur_sizes)
        
        # 模拟退火温度
        temp = 3.0 * (1 - it / iterations)
        
        boxes_tuple, remaining_tuple = annealed_pack_v2(
            int_data, cur_sizes, low_int, high_int, 
            initial_temp=temp, cooling=0.95, 
            max_error_g=max_error_g
        )
        
        # 抢救剩余榴莲
        rescued, final_unmatched = rescue_remaining_v2(
            remaining_tuple[:], low_int, high_int, max_error_g,
            target_min=target_min, target_max=target_max
        )
        boxes_tuple.extend(rescued)
        
        current_remaining = len(final_unmatched)
        total_boxes = len(boxes_tuple)
        six_count = sum(1 for box in boxes_tuple if box[0] == 6)
        six_ratio = six_count / total_boxes if total_boxes > 0 else 0
        
        # 评估分数：6头装占比必须 > 50%，否则大幅扣分
        # 硬约束：six_ratio < 0.5 视为无效方案
        if six_ratio >= 0.5:
            # 有效方案：剩余少优先，相同则6头装占比高优先
            effective_remaining = current_remaining
            if (effective_remaining < best_remaining - 2) or \
               (effective_remaining <= best_remaining and six_ratio > best_six_ratio):
                best_remaining = current_remaining
                best_boxes = boxes_tuple
                best_unmatched = final_unmatched
                best_six_ratio = six_ratio
                
                logger.info(f"迭代 {it+1:2d}: 装箱{total_boxes}个, 剩余{current_remaining}, 6头装{six_ratio*100:.0f}% ✓")
                
                if best_remaining <= 3 and best_six_ratio >= 0.5:
                    break
        else:
            # 6头装占比 < 50%，标记为无效方案
            logger.info(f"迭代 {it+1:2d}: 6头装{six_ratio*100:.0f}% < 50% ✗ (剩余{current_remaining})")
    
    # 转换为榴莲对象
    final_groups = []
    for _, durian_ids, _, _ in best_boxes:
        final_groups.append([durian_dict[id_] for id_ in durian_ids])
    
    unmatched_list = [durian_dict[id_] for id_, _ in best_unmatched]
    
    # 验证
    if max_error_g is not None and best_boxes:
        violations = [box for box in best_boxes if box[3] > max_error_g]
        if violations:
            logger.warning(f"警告: {len(violations)}箱超出max_error_g={max_error_g}g")
    
    # 强制确保6头装占比 > 50%
    if best_boxes and best_six_ratio < 0.5:
        logger.warning(f"6头装占比 {best_six_ratio*100:.0f}% < 50%，尝试强制调整...")
        # 尝试将非6头装的箱拆分为更小的箱，或用6头装替换
        adjusted_boxes = []
        non_six_boxes = [b for b in best_boxes if b[0] != 6]
        six_boxes = [b for b in best_boxes if b[0] == 6]
        
        # 收集所有榴莲ID
        all_durian_ids = []
        for _, durian_ids, _, _ in best_boxes:
            all_durian_ids.extend(durian_ids)
        
        # 重新尝试用6头装分配
        remaining_ids = set(all_durian_ids)
        int_data_dict = {id_: w for id_, w in int_data}
        remaining_items = [(id_, int_data_dict[id_]) for id_ in remaining_ids]
        
        # 优先用6头装填充
        while len(remaining_items) >= 6:
            combos = find_combinations(remaining_items, 6, low_int, high_int, max_results=100, max_error_g=max_error_g)
            if not combos:
                break
            chosen_combo, total_w = combos[0]
            weights = [w for id_, w in remaining_items if id_ in chosen_combo]
            weight_diff = max(weights) - min(weights) if weights else 0
            adjusted_boxes.append((6, chosen_combo, total_w / 100.0, weight_diff))
            chosen_set = set(chosen_combo)
            remaining_items = [item for item in remaining_items if item[0] not in chosen_set]
        
        # 抢救剩余榴莲
        if remaining_items:
            rescued, rescued_remaining = rescue_remaining_v2(
                remaining_items, low_int, high_int, max_error_g,
                target_min=target_min, target_max=target_max
            )
            adjusted_boxes.extend(rescued)
            remaining_items = rescued_remaining
        
        # 检查调整后的6头装占比
        if adjusted_boxes:
            total_adj = len(adjusted_boxes)
            six_adj = sum(1 for b in adjusted_boxes if b[0] == 6)
            six_adj_ratio = six_adj / total_adj if total_adj > 0 else 0
            
            if six_adj_ratio >= 0.5:
                logger.info(f"调整成功: 6头装 {six_adj}/{total_adj} = {six_adj_ratio*100:.0f}%")
                best_boxes = adjusted_boxes
                best_six_ratio = six_adj_ratio
                # 更新 remaining_items
                final_groups = []
                for _, durian_ids, _, _ in best_boxes:
                    final_groups.append([durian_dict[id_] for id_ in durian_ids])
                unmatched_list = [durian_dict[id_] for id_ in [id_ for id_, _ in remaining_items]]
            else:
                logger.warning(f"调整失败: 6头装 {six_adj}/{total_adj} = {six_adj_ratio*100:.0f}% 仍 < 50%")
    
    logger.info(f"完成: 装箱{len(final_groups)}个, 剩余{len(unmatched_list)}个, 6头装{best_six_ratio*100:.0f}%")
    return final_groups, unmatched_list

@router.post("/match", response_model=ResponseModel)
def packing_match(
    request: PackingMatchRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    装箱匹配接口

    参数:
        batch_id: 批次ID
        size_type: 果型大小
            - 'large': 大箱(优先6头装，6头装完后按7、8、5、9的顺序，总重量18.9kg-19.05kg)
            - 'small': 小箱(3-4头装，不区分优先级，以全部匹配成功为准, 总重量10.9kg-11.05kg)
        max_error: 箱内榴莲之间的最大重量差异（克）
                 例如：设置1000g，表示每箱内最重的榴莲和最轻的榴莲重量差不超过1000g
                 设置为0表示不计算误差差异

    总重量范围：
        - 大箱：18.9kg-19.05kg
        - 小箱：10.9kg-11.05kg
        区间内的都可以，取消了±200g的误差条件
    """
    batch_id = request.batch_id
    size_type = request.size_type
    max_error = request.max_error
    target_min = request.target_min
    target_max = request.target_max

    import logging
    logger = logging.getLogger(__name__)
    logger.info(f"装箱匹配请求 - 用户ID: {current_user.id}, 批次ID: {batch_id}, 果型: {size_type}, 箱内最大重量差异: {max_error}g")
    logger.info(f"目标重量范围：{target_min}-{target_max}kg")

    # 验证误差范围
    # max_error = 0 表示不计算误差，其他值必须在100g到2000g之间
    if max_error != 0 and (max_error < 100 or max_error > 2000):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="箱内重量差异必须在100g到2000g之间，或者设置为0表示不计算误差"
        )
    
    # 验证目标重量范围
    if target_min is not None and target_max is not None:
        if target_min >= target_max:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="目标最小重量必须小于目标最大重量"
            )
    elif target_min is not None or target_max is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="目标最小重量和目标最大重量必须同时提供"
        )

    # 查找批次
    batch = db.query(SortingBatch).filter(
        SortingBatch.id == batch_id,
        SortingBatch.user_id == current_user.id,
        SortingBatch.status == 1  # 正常匹配只允许进行中的批次
    ).first()

    if not batch:
        logger.warning(f"未找到进行中的批次 - 批次ID: {batch_id}, 用户ID: {current_user.id}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="没有进行中的批次"
        )

    # 查询榴莲
    durians = db.query(Durian).filter(
        Durian.batch_id == batch_id,
        Durian.status == 1,
        Durian.is_locked == False
    ).all()
    logger.info(f"正常匹配 - 找到可用榴莲数量: {len(durians)}")

    # 根据果型设置参数
    if size_type == 'large':
        # 大箱：优先6头装，6头装完后按7、8、5、9的顺序，总重量18.9kg-19.05kg
        box_counts = [6, 7, 8, 5, 9]  # 按优先级顺序：6 → 7 → 8 → 5 → 9
        # 如果用户指定了目标重量范围，则使用用户指定的值，否则使用默认值
        if target_min is None or target_max is None:
            target_min = 18.9  # 目标最小重量：18.9kg
            target_max = 19.05  # 目标最大重量：19.05kg
    elif size_type == 'small':
        # 小箱：3-4头装，不区分优先级，以全部匹配成功为准, 总重量10.9kg-11.05kg
        box_counts = [3, 4]  # 不区分优先级
        # 如果用户指定了目标重量范围，则使用用户指定的值，否则使用默认值
        if target_min is None or target_max is None:
            target_min = 10.9  # 目标最小重量：10.9kg
            target_max = 11.05  # 目标最大重量：11.05kg
    else:
        logger.error(f"无效的果型大小: {size_type}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="无效的果型大小"
        )

    # 取消了±200g的误差条件，只要在区间内的都可以
    priority_min = target_min  # 下限：目标最小重量
    priority_max = target_max  # 上限：目标最大重量

    logger.info(f"目标重量范围：{target_min}-{target_max}kg")
    logger.info(f"箱内榴莲最大重量差异：{max_error}g")
    logger.info(f"接受范围：{priority_min:.2f}-{priority_max:.2f}kg (区间内都可以)")

    # 检查是否有足够的榴莲
    min_box_count = min(box_counts)
    if len(durians) < min_box_count:
        logger.warning(f"榴莲数量不足 - 需要: {min_box_count}, 可用: {len(durians)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"可用榴莲数量不足，至少需要 {min_box_count} 个"
        )

    packing_id = f"PK{datetime.now().strftime('%Y%m%d%H%M%S')}"

    logger.info(f"开始计算装箱组合 - 装箱ID: {packing_id}")

    # 计算装箱组合（传入 max_error 控制箱内榴莲重量差异）
    # max_error = 0 表示不计算误差，转换为 None 传给算法
    max_error_for_calc = None if max_error == 0 else max_error
    
    # 使用多箱数优化算法
    logger.info(f"开始多箱数优化计算...")
    groups, unmatched_durians = multi_box_count_optimization(
        durians,
        box_counts,
        target_min,
        target_max,
        priority_min,
        priority_max,
        max_error_for_calc  # 箱内榴莲最大重量差异（克），None 表示不计算误差
    )

    logger.info(f"计算完成 - 生成 {len(groups)} 箱，未匹配榴莲数: {len(unmatched_durians)}")

    # 获取当前批次最大的装箱组编号
    max_group_no = db.query(func.max(PackingGroup.group_no)).filter(
        PackingGroup.batch_id == batch.id
    ).scalar() or 0

    box_list = []
    for idx, group in enumerate(groups):
        group_no = max_group_no + idx + 1
        total_weight = sum(float(d.weight) for d in group)
        weights = [float(d.weight) * 1000 for d in group]  # 转换为克

        # 计算箱内重量差异
        weight_diff_g = max(weights) - min(weights)

        # 优先级分数计算：只要在区间内的都可以，统一设置为100
        if priority_min <= total_weight <= priority_max:
            # 区间内都可以，统一设置为100分
            priority_score = 100
        else:
            # 超出允许范围（理论上不会出现，因为算法只接受区间内的组合）
            priority_score = 0

        packing_group = PackingGroup(
            batch_id=batch.id,
            user_id=current_user.id,
            group_no=group_no,
            target_weight_min=Decimal(str(target_min)),
            target_weight_max=Decimal(str(target_max)),
            actual_weight=Decimal(str(total_weight)),
            count=len(group),
            priority_score=priority_score,
            light_color='green' if priority_score == 100 else 'red',
            calculation_round=1
        )
        db.add(packing_group)
        db.commit()
        db.refresh(packing_group)

        for durian in group:
            durian.group_id = packing_group.id
            durian.status = 2
            durian.is_locked = True

        box_id = f"BOX{packing_id}{str(group_no).zfill(2)}"
        durian_ids = [d.serial_no for d in group]

        box_list.append({
            "box_id": box_id,
            "durian_ids": durian_ids,
            "box_weight": total_weight,
            "weight_diff_g": weight_diff_g,  # 箱内重量差异
            "success_led": len(group),
            "fail_led": 0
        })

    db.commit()

    # 更新批次状态为已完成（status=2）
    batch.status = 2
    db.commit()

    logger.info(f"装箱匹配成功 - 总箱数: {len(groups)}, 总榴莲数: {sum(len(g) for g in groups)}")
    logger.info(f"批次状态已更新 - 批次ID: {batch.id}, 批次号: {batch.batch_no}, 状态: 已完成(2)")

    return ResponseModel(
        code=200,
        message=f"匹配成功，共生成 {len(groups)} 箱",
        data={
            "packing_id": packing_id,
            "batch_no": batch.batch_no,
            "size_type": size_type,
            "box_count": len(groups),
            "total_durians": sum(len(g) for g in groups),
            "box_list": box_list
        }
    )

@router.post("/adjust", response_model=ResponseModel)
def packing_adjust(
    request: PackingAdjustRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    durian = db.query(Durian).filter(Durian.serial_no == request.durian_id).first()
    if not durian:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="榴莲不存在"
        )
    
    batch = db.query(SortingBatch).filter(SortingBatch.id == durian.batch_id).first()
    if not batch or batch.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权限操作"
        )
    
    if request.operation == "add":
        target_group = db.query(PackingGroup).filter(
            PackingGroup.batch_id == batch.id,
            PackingGroup.group_no == int(request.box_id[-2:])
        ).first()
        
        if not target_group:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="目标箱子不存在"
            )
        
        if target_group.is_packed:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="箱子已装箱，无法添加"
            )
        
        durian.group_id = target_group.id
        durian.status = 2
        target_group.count += 1
        target_group.actual_weight += durian.weight
        
    elif request.operation == "remove":
        if not durian.group_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="榴莲未分组"
            )
        
        group = db.query(PackingGroup).filter(PackingGroup.id == durian.group_id).first()
        if group and group.is_packed:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="箱子已装箱，无法移除"
            )
        
        if group:
            group.count -= 1
            group.actual_weight -= durian.weight
        
        durian.group_id = None
        durian.status = 1
        durian.is_locked = False
        
    elif request.operation == "move":
        if not durian.group_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="榴莲未分组"
            )
        
        old_group = db.query(PackingGroup).filter(PackingGroup.id == durian.group_id).first()
        if old_group and old_group.is_packed:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="原箱子已装箱，无法移动"
            )
        
        target_group = db.query(PackingGroup).filter(
            PackingGroup.batch_id == batch.id,
            PackingGroup.group_no == int(request.target_box[-2:])
        ).first()
        
        if not target_group:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="目标箱子不存在"
            )
        
        if target_group.is_packed:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="目标箱子已装箱，无法移动"
            )
        
        if old_group:
            old_group.count -= 1
            old_group.actual_weight -= durian.weight
        
        durian.group_id = target_group.id
        target_group.count += 1
        target_group.actual_weight += durian.weight
    
    db.commit()
    
    return ResponseModel(
        code=200,
        message="调整成功",
        data=None
    )


@router.post("/reset", response_model=ResponseModel)
def packing_reset(
    request: PackingResetRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    重置装箱结果

    功能:
        1. 删除该批次的所有装箱组记录（PackingGroup）
        2. 释放已装箱的榴莲，将其状态重置为待分拣（status=1），解除锁定（is_locked=False）
        3. 将批次状态从已完成（status=2）改回进行中（status=1）

    参数:
        request.batch_id: 批次ID

    返回:
        重置成功信息
    """
    import logging
    logger = logging.getLogger(__name__)
    batch_id = request.batch_id
    logger.info(f"重置装箱请求 - 用户ID: {current_user.id}, 批次ID: {batch_id}")

    # 1. 查找批次
    batch = db.query(SortingBatch).filter(
        SortingBatch.id == batch_id,
        SortingBatch.user_id == current_user.id
    ).first()

    if not batch:
        logger.warning(f"未找到批次 - 批次ID: {batch_id}, 用户ID: {current_user.id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="批次不存在"
        )

    # 2. 检查批次状态（只有已完成的批次才能重置）
    if batch.status != 2:
        logger.warning(f"批次状态不正确 - 批次ID: {batch_id}, 当前状态: {batch.status}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="只能重置已完成的批次"
        )

    # 3. 获取该批次的所有装箱组
    packing_groups = db.query(PackingGroup).filter(
        PackingGroup.batch_id == batch_id
    ).all()

    if not packing_groups:
        logger.warning(f"没有找到装箱组 - 批次ID: {batch_id}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="没有找到装箱组"
        )

    logger.info(f"找到 {len(packing_groups)} 个装箱组")

    # 4. 释放所有已装箱的榴莲
    total_durians_released = 0
    for group in packing_groups:
        # 获取该组内的所有榴莲
        durians = db.query(Durian).filter(Durian.group_id == group.id).all()

        for durian in durians:
            # 重置榴莲状态：从已装箱(status=2) 改为待分拣(status=1)
            durian.status = 1
            # 解除锁定
            durian.is_locked = False
            # 清除分组关联
            durian.group_id = None
            total_durians_released += 1

        logger.info(f"  已释放装箱组 #{group.group_no} 中的 {len(durians)} 个榴莲")

    # 5. 删除所有装箱组记录
    for group in packing_groups:
        db.delete(group)

    # 6. 将批次状态从已完成(status=2) 改回进行中(status=1)
    batch.status = 1

    # 7. 提交更改
    db.commit()

    logger.info(f"装箱重置成功 - 批次ID: {batch_id}, 批次号: {batch.batch_no}")
    logger.info(f"  已删除装箱组数: {len(packing_groups)}")
    logger.info(f"  已释放榴莲数: {total_durians_released}")

    return ResponseModel(
        code=200,
        message=f"重置成功，已释放 {total_durians_released} 个榴莲",
        data={
            "batch_id": batch_id,
            "batch_no": batch.batch_no,
            "released_durians": total_durians_released,
            "deleted_groups": len(packing_groups)
        }
    )


@router.post("/complete", response_model=ResponseModel)
def packing_complete(
    request: PackingCompleteRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    batch = db.query(SortingBatch).filter(
        SortingBatch.user_id == current_user.id,
        SortingBatch.status == 1
    ).first()
    
    if not batch:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="没有进行中的批次"
        )
    
    if request.box_id:
        group_no = int(request.box_id[-2:])
        groups = db.query(PackingGroup).filter(
            PackingGroup.batch_id == batch.id,
            PackingGroup.group_no == group_no
        ).all()
    else:
        groups = db.query(PackingGroup).filter(
            PackingGroup.batch_id == batch.id,
            PackingGroup.is_packed == False
        ).all()
    
    for group in groups:
        group.is_packed = True
        group.packed_at = datetime.now()
        group.light_color = 'red'
        
        durians = db.query(Durian).filter(Durian.group_id == group.id).all()
        for durian in durians:
            durian.status = 3
            durian.is_locked = False
    
    db.commit()
    
    return ResponseModel(
        code=200,
        message="装箱完成，指示灯已熄灭",
        data=None
    )

@router.get("/result/{batch_id}", response_model=ResponseModel)
def get_packing_result(
    batch_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    获取装箱结果
    """
    # 验证批次权限
    batch = db.query(SortingBatch).filter(
        SortingBatch.id == batch_id,
        SortingBatch.user_id == current_user.id
    ).first()

    if not batch:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="批次不存在"
        )

    # 获取装箱组
    groups = db.query(PackingGroup).filter(
        PackingGroup.batch_id == batch_id
    ).order_by(PackingGroup.group_no).all()

    if not groups:
        return ResponseModel(
            code=200,
            message="暂无装箱结果",
            data={
                "batch_no": batch.batch_no,
                "total_boxes": 0,
                "average_weight": 0,
                "match_rate": 0,
                "unmatched_count": 0,
                "boxes": []
            }
        )

    # 获取该批次的所有榴莲
    total_durians = db.query(Durian).filter(Durian.batch_id == batch_id).count()

    # 获取未匹配的榴莲（状态为1的榴莲）
    unmatched_durians = db.query(Durian).filter(
        Durian.batch_id == batch_id,
        Durian.status == 1
    ).all()

    # 获取已匹配的榴莲（状态为2的榴莲）
    matched_durians = db.query(Durian).filter(
        Durian.batch_id == batch_id,
        Durian.status == 2
    ).count()

    # 组装未匹配榴莲详细信息
    unmatched_list = []
    total_unmatched_weight = 0
    for durian in unmatched_durians:
        unmatched_list.append({
            "id": durian.serial_no,
            "weight": float(durian.weight),
            "current_slot_code": durian.current_slot_code
        })
        total_unmatched_weight += float(durian.weight)

    unmatched_count = len(unmatched_durians)

    # 计算统计数据
    total_weight = sum(float(g.actual_weight) for g in groups)
    average_weight = total_weight / len(groups) if groups else 0

    # 计算匹配成功率 = 已匹配的榴莲数 / 总榴莲数 × 100%
    match_rate = (matched_durians / total_durians * 100) if total_durians > 0 else 0

    # 组装箱详细信息
    boxes = []
    for group in groups:
        durians = db.query(Durian).filter(Durian.group_id == group.id).all()

        durian_list = []
        for durian in durians:
            durian_list.append({
                "id": durian.serial_no,
                "weight": float(durian.weight),
                "slot_code": durian.current_slot_code
            })

        boxes.append({
            "box_id": f"BOX{group.group_no}",
            "box_number": group.group_no,
            "fruit_type": batch.fruit_type,
            "head_count": group.count,
            "total_weight": float(group.actual_weight),
            "error": float(group.actual_weight) - (float(group.target_weight_min) + float(group.target_weight_max)) / 2,
            "priority_score": group.priority_score,
            "light_color": group.light_color,
            "is_packed": group.is_packed,
            "durians": durian_list
        })

    return ResponseModel(
        code=200,
        message="查询成功",
        data={
            "batch_no": batch.batch_no,
            "fruit_type": batch.fruit_type,
            "origin": batch.origin,
            "total_boxes": len(groups),
            "average_weight": round(average_weight, 2),
            "match_rate": round(match_rate, 1),
            "unmatched_count": unmatched_count,
            "unmatched_durians": unmatched_list,
            "unmatched_total_weight": round(total_unmatched_weight, 2),
            "boxes": boxes
        }
    )

@router.get("/list", response_model=ResponseModel)
def get_packing_list(
    page: int = 1,
    size: int = 20,
    status: Optional[int] = None,
    start_time: Optional[str] = None,
    end_time: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(PackingGroup).filter(PackingGroup.user_id == current_user.id)

    if status is not None:
        query = query.filter(PackingGroup.is_packed == (status == 2))

    if start_time:
        start_datetime = datetime.strptime(start_time, "%Y-%m-%d")
        query = query.filter(PackingGroup.created_at >= start_datetime)

    if end_time:
        end_datetime = datetime.strptime(end_time, "%Y-%m-%d")
        query = query.filter(PackingGroup.created_at <= end_datetime)

    total = query.count()
    groups = query.order_by(PackingGroup.created_at.desc()).offset((page - 1) * size).limit(size).all()

    packing_list = []
    for group in groups:
        # 过滤只查询当前用户的 Durian
        durians = db.query(Durian).filter(
            Durian.group_id == group.id,
            Durian.user_id == current_user.id
        ).all()
        packing_list.append({
            "id": f"PK{group.batch.batch_no}",
            "box_count": group.count,
            "box_number": 1,
            "total_weight": float(group.actual_weight),
            "status": 2 if group.is_packed else 1,
            "create_time": group.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "complete_time": group.packed_at.strftime("%Y-%m-%d %H:%M:%S") if group.packed_at else None
        })
    
    return ResponseModel(
        code=200,
        message="查询成功",
        data={
            "total": total,
            "list": packing_list
        }
    )

@router.get("/detail", response_model=ResponseModel)
def get_packing_detail(
    packing_id: str,
    box_id: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    batch = db.query(SortingBatch).filter(
        SortingBatch.batch_no == packing_id.replace("PK", ""),
        SortingBatch.user_id == current_user.id
    ).first()
    
    if not batch:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="装箱单不存在"
        )
    
    query = db.query(PackingGroup).filter(PackingGroup.batch_id == batch.id)
    
    if box_id:
        group_no = int(box_id[-2:])
        query = query.filter(PackingGroup.group_no == group_no)
    
    groups = query.all()
    
    result = []
    for group in groups:
        durians = db.query(Durian).filter(Durian.group_id == group.id).all()
        durian_list = []
        for durian in durians:
            durian_list.append({
                "id": durian.serial_no,
                "weight": float(durian.weight),
                "grade": batch.fruit_type,
                "origin": batch.origin
            })
        
        result.append({
            "box_id": f"BOX{packing_id}{str(group.group_no).zfill(2)}",
            "durian_list": durian_list,
            "box_weight": float(group.actual_weight),
            "status": 2 if group.is_packed else 1,
            "complete_time": group.packed_at.strftime("%Y-%m-%d %H:%M:%S") if group.packed_at else None
        })
    
    return ResponseModel(
        code=200,
        message="查询成功",
        data=result
    )
