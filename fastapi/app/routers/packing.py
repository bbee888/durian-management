from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models import User, Durian, PackingGroup, SortingBatch
from app.schemas import PackingMatchRequest, PackingAdjustRequest, PackingResetRequest, PackingCompleteRequest, ResponseModel
from app.dependencies import get_current_user
from datetime import datetime
from decimal import Decimal
from typing import Optional
import logging
import random
import time
from collections import defaultdict

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/packing", tags=["装箱匹配"])

def find_combinations_fast(items, size, low, high, max_results=100):
    """
    快速组合搜索 - 当不需要 max_error_g 限制时使用
    
    优化：简单高效的贪心搜索，不追求找到最优解
    """
    n = len(items)
    if n < size:
        return []
    
    # 按重量排序
    sorted_items = sorted(items, key=lambda x: x[1])
    ids = [x[0] for x in sorted_items]
    weights = [x[1] for x in sorted_items]
    
    # 添加前缀和，加速 min_possible/max_possible 计算
    prefix_sum = [0] * (n + 1)
    for i in range(n):
        prefix_sum[i + 1] = prefix_sum[i] + weights[i]
    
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
        
        # 使用前缀和 O(1) 剪枝
        min_possible = cur_sum + (prefix_sum[start + remain] - prefix_sum[start])
        if min_possible > high:
            return
        max_possible = cur_sum + (prefix_sum[n] - prefix_sum[n - remain])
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
    使用滑动窗口 + 前缀和加速

    核心优化：如果箱内榴莲最大重量差不超过 max_error_g，
    那么排序后，任何有效组合中的所有榴莲必然落在一个宽度为 max_error_g 的连续窗口内。
    这将搜索空间从 C(n, size) 降到 sum(C(window_size, size))，大幅减少搜索量。
    """
    n = len(items)
    if n < size:
        return []

    sorted_items = sorted(items, key=lambda x: x[1])
    ids = [x[0] for x in sorted_items]
    weights = [x[1] for x in sorted_items]

    results = []
    best_diff = float('inf')
    search_start = time.time()
    max_search_time = 30  # 单次 find_combinations_strict 调用最多 30 秒

    if max_error_g is not None:
        # 滑动窗口策略：只在重量差 <= max_error_g 的窗口内搜索
        # 这将搜索空间从 C(n, size) 降到 sum(C(window_size, size))
        for win_start in range(n):
            if len(results) >= max_results:
                break
            # 超时保护
            if time.time() - search_start > max_search_time:
                logger.info(f"[find_combinations_strict] 搜索超时({max_search_time}s)，已找到 {len(results)} 个结果")
                break

            # 找到窗口右边界：weights[win_end] - weights[win_start] <= max_error_g
            win_end = win_start
            while win_end < n and weights[win_end] - weights[win_start] <= max_error_g:
                win_end += 1
            # 窗口内的元素：[win_start, win_end)
            window_size = win_end - win_start
            if window_size < size:
                continue

            # 如果窗口覆盖大部分元素，跳过中间的起始点
            # 避免大窗口时的冗余搜索（无约束时窗口几乎覆盖全部）
            if window_size > n * 0.8 and win_start > 0 and win_start % max(1, n // 10) != 0:
                continue

            # 在窗口内搜索
            win_ids = ids[win_start:win_end]
            win_weights = weights[win_start:win_end]
            wn = len(win_ids)

            # 窗口内前缀和
            win_prefix = [0] * (wn + 1)
            for i in range(wn):
                win_prefix[i + 1] = win_prefix[i] + win_weights[i]

            path = []
            call_count = [0]  # 用列表避免 nonlocal
            timed_out = [False]

            def dfs(start, remain, cur_sum, min_w, max_w):
                nonlocal best_diff
                if timed_out[0] or len(results) >= max_results:
                    return
                call_count[0] += 1
                if call_count[0] % 5000 == 0:
                    if time.time() - search_start > max_search_time:
                        timed_out[0] = True
                        return
                if remain == 0:
                    weight_diff = max_w - min_w if min_w is not None and max_w is not None else 0
                    if low <= cur_sum <= high and weight_diff <= best_diff:
                        results.append((tuple(path), cur_sum, weight_diff))
                        if weight_diff < best_diff:
                            best_diff = weight_diff
                    return
                if wn - start < remain:
                    return

                # 前缀和剪枝
                min_possible = cur_sum + (win_prefix[start + remain] - win_prefix[start])
                if min_possible > high:
                    return
                max_possible = cur_sum + (win_prefix[wn] - win_prefix[wn - remain])
                if max_possible < low:
                    return

                for i in range(start, wn):
                    w = win_weights[i]
                    if cur_sum + w > high:
                        break

                    new_min = w if min_w is None else min(min_w, w)
                    new_max = w if max_w is None else max(max_w, w)
                    # 窗口内已保证 max_error_g，但仍做检查
                    if new_max - new_min > max_error_g:
                        continue

                    path.append(win_ids[i])
                    dfs(i + 1, remain - 1, cur_sum + w, new_min, new_max)
                    path.pop()

            dfs(0, size, 0, None, None)

        # 去重（不同窗口可能产生相同组合）
        seen = set()
        unique_results = []
        for r in results:
            key = r[0]  # tuple of ids
            if key not in seen:
                seen.add(key)
                unique_results.append(r)
        results = unique_results
    else:
        # 无 max_error_g 限制时的原有逻辑
        prefix_sum = [0] * (n + 1)
        for i in range(n):
            prefix_sum[i + 1] = prefix_sum[i] + weights[i]

        path = []
        call_count = [0]  # 用列表避免 nonlocal
        timed_out = [False]

        def dfs(start, remain, cur_sum, min_w, max_w):
            nonlocal best_diff
            if timed_out[0] or len(results) >= max_results:
                return
            call_count[0] += 1
            if call_count[0] % 5000 == 0:
                if time.time() - search_start > max_search_time:
                    timed_out[0] = True
                    return
            if remain == 0:
                weight_diff = max_w - min_w if min_w is not None and max_w is not None else 0
                if low <= cur_sum <= high and weight_diff <= best_diff:
                    results.append((tuple(path), cur_sum, weight_diff))
                    if weight_diff < best_diff:
                        best_diff = weight_diff
                return
            if n - start < remain:
                return
            min_possible = cur_sum + (prefix_sum[start + remain] - prefix_sum[start])
            if min_possible > high:
                return
            max_possible = cur_sum + (prefix_sum[n] - prefix_sum[n - remain])
            if max_possible < low:
                return

            for i in range(start, n):
                w = weights[i]
                if cur_sum + w > high:
                    break
                new_min = w if min_w is None else min(min_w, w)
                new_max = w if max_w is None else max(max_w, w)
                path.append(ids[i])
                dfs(i + 1, remain - 1, cur_sum + w, new_min, new_max)
                path.pop()

        dfs(0, size, 0, None, None)

    # 按重量差异排序
    results.sort(key=lambda x: (x[2], -x[1]))
    compatible = [(r[0], r[1]) for r in results[:max_results]]

    if results:
        logger.info(f"[find_combinations_strict] size={size}, max_error_g={max_error_g}, 找到 {len(results)} 个, 最小误差={results[0][2]}")
    return compatible


def find_combinations(items, size, low, high, max_results=100, max_error_g=None):
    """
    深度优先搜索组合 - 统一入口
    
    统一使用 find_combinations_strict 的滑动窗口策略：
    - 有 max_error_g：窗口大小由 max_error_g 决定（较小窗口，搜索快）
    - 无 max_error_g：窗口覆盖全部重量范围，滑动窗口的分段搜索仍有效，
      不同起点的窗口会产生不同组合，比单次 DFS 更多样化
    """
    if max_error_g is None and items:
        # 无误差限制时，使用覆盖全部重量范围的默认值
        # 这样仍能利用滑动窗口的分段搜索优势
        weights = [x[1] for x in items]
        max_error_g = max(weights) - min(weights) if len(weights) > 1 else 0
    
    if max_error_g is None or max_error_g == 0:
        # 所有榴莲重量相同或只有一个，用快速路径
        return find_combinations_fast(items, size, low, high, max_results)
    
    return find_combinations_strict(items, size, low, high, max_results, max_error_g)



def multi_box_count_optimization(durians, box_counts, target_min, target_max, priority_min, priority_max, max_error_g):
    """
    多轮迭代 + 五阶段优先装箱算法

    策略：
    1. 外层迭代循环：每轮随机打乱榴莲顺序，跑完整的五阶段流程，保留匹配率最高的结果
    2. 第一阶段：严格范围内，优先匹配6头装（尽可能多）
    3. 第二阶段：严格范围内，用剩余榴莲匹配其他箱规（7→8→5→9）
    4. 第三阶段：放宽范围 + 放宽max_error(1.5倍)，对仍剩余的榴莲再次尝试所有箱规
    5. 第四阶段：进一步放宽范围 + 放宽max_error(2倍)，对仍剩余的榴莲再次尝试所有箱规
    6. 第五阶段：终极抢救 - 范围放宽至target±0.4/0.45kg，尝试2~9头所有箱规，不限制max_error

    参数:
        durians: 可用榴莲列表
        box_counts: 箱规列表，如 [6,7,8,5,9] 或 [3,4]
        target_min: 目标最小重量（kg）
        target_max: 目标最大重量（kg）
        priority_min: 优先范围最小重量（kg）
        priority_max: 优先范围最大重量（kg）
        max_error_g: 箱内最大重量差异（克），None表示不限制
    """
    import time

    start_time = time.time()
    timeout_seconds = 900  # 15分钟超时

    logger.info(f"[多轮迭代装箱] 榴莲数量: {len(durians)}, 箱规: {box_counts}")
    logger.info(f"[多轮迭代装箱] 目标重量: {target_min}-{target_max}kg")
    logger.info(f"[多轮迭代装箱] max_error_g={max_error_g}")

    # 转换为0.01kg单位
    priority_min_g = int(round(priority_min * 100))
    priority_max_g = int(round(priority_max * 100))

    # max_error_g 转换为内部单位 (0.01kg)
    max_error_internal = max_error_g / 10 if max_error_g is not None else None

    # 第三、四阶段放宽 max_error 限制
    phase3_max_error = max_error_internal * 1.5 if max_error_internal is not None else None
    phase4_max_error = max_error_internal * 2 if max_error_internal is not None else None

    # 创建榴莲数据
    durian_dict = {d.id: d for d in durians}
    int_data = [(d.id, int(round(float(d.weight) * 100))) for d in durians]

    # 分析重量分布
    weights = [w for _, w in int_data]
    if weights:
        logger.info(f"榴莲重量: min={min(weights)/100:.2f}kg, max={max(weights)/100:.2f}kg")

    # 构建 weight_map（只构建一次）
    weight_map = {id_: w for id_, w in int_data}

    def is_timeout():
        return (time.time() - start_time) > timeout_seconds

    def greedy_pack_single_size(items, size, low, high, max_err, randomize=True):
        """贪心装箱：对指定箱规尽可能多地匹配，支持随机探索增加多样性"""
        boxes = []
        rem = items[:]
        max_rounds = 500  # 单个 size 最多搜索 500 轮，防止无限循环
        round_count = 0
        # 有 max_error 时减少 max_results，因为每次搜索更耗时
        actual_max_results = 100 if max_err is not None else 200
        while len(rem) >= size:
            if is_timeout() or round_count >= max_rounds:
                break
            round_count += 1
            combos = find_combinations(rem, size, low, high, max_results=actual_max_results, max_error_g=max_err)
            if not combos:
                break

            # 从候选中选择稀缺度最低的组合（优先消耗"难以匹配"的榴莲）
            if len(combos) > 1:
                item_combo_cnt = defaultdict(int)
                for combo, _ in combos:
                    for item in combo:
                        item_combo_cnt[item] += 1
                combos.sort(key=lambda c: sum(item_combo_cnt[item] for item in c[0]))

            # 随机性：从前 top_n 个候选中随机选一个，增加探索多样性
            if randomize and len(combos) > 1:
                top_n = min(len(combos), max(2, len(combos) // 3))
                chosen_idx = random.randint(0, top_n - 1)
            else:
                chosen_idx = 0

            chosen_combo, total_w = combos[chosen_idx]
            weights_list = [weight_map[id_] for id_ in chosen_combo]
            weight_diff = max(weights_list) - min(weights_list) if weights_list else 0
            boxes.append((size, chosen_combo, total_w / 100.0, weight_diff))
            chosen_set = set(chosen_combo)
            rem = [item for item in rem if item[0] not in chosen_set]

        return boxes, rem

    # 判断是否为大箱模式（包含6头装）
    has_six = 6 in box_counts

    # ============ 多轮迭代，寻找最优装箱方案 ============
    if max_error_internal is not None:
        # 有误差限制时，每次搜索更慢，减少迭代次数
        iterations = min(20, max(5, len(durians) // 25))
    else:
        iterations = min(50, max(10, len(durians) // 10))
    logger.info(f"[多轮迭代装箱] 迭代次数: {iterations}")

    best_all_boxes = None
    best_remaining = None
    best_remaining_count = len(durians)

    for it in range(iterations):
        if is_timeout():
            logger.warning(f"迭代 {it+1}: 超时退出")
            break

        # 每轮打乱输入顺序（第一轮保持原序）
        current_data = int_data[:]
        if it > 0:
            random.shuffle(current_data)

        iter_boxes = []
        iter_remaining = current_data[:]

        if has_six:
            # === 第一阶段：严格范围 + 仅6头装 ===
            phase1_boxes, iter_remaining = greedy_pack_single_size(
                iter_remaining, 6, priority_min_g, priority_max_g, max_error_internal
            )
            iter_boxes.extend(phase1_boxes)

            # === 第二阶段：严格范围 + 其他箱规 ===
            if iter_remaining and not is_timeout():
                other_sizes = [s for s in box_counts if s != 6]
                for size in other_sizes:
                    if not iter_remaining or is_timeout():
                        break
                    phase2_boxes, iter_remaining = greedy_pack_single_size(
                        iter_remaining, size, priority_min_g, priority_max_g, max_error_internal
                    )
                    iter_boxes.extend(phase2_boxes)

            # === 第三阶段：放宽范围 18.8-19.20 ===
            if iter_remaining and not is_timeout():
                relaxed_min_g = int(round((target_min - 0.1) * 100))
                relaxed_max_g = int(round((target_max + 0.15) * 100))
                for size in box_counts:
                    if not iter_remaining or is_timeout():
                        break
                    phase3_boxes, iter_remaining = greedy_pack_single_size(
                        iter_remaining, size, relaxed_min_g, relaxed_max_g, phase3_max_error
                    )
                    iter_boxes.extend(phase3_boxes)

            # === 第四阶段：进一步放宽 18.7-19.3 ===
            if iter_remaining and not is_timeout():
                relaxed2_min_g = int(round((target_min - 0.2) * 100))
                relaxed2_max_g = int(round((target_max + 0.25) * 100))
                for size in box_counts:
                    if not iter_remaining or is_timeout():
                        break
                    phase4_boxes, iter_remaining = greedy_pack_single_size(
                        iter_remaining, size, relaxed2_min_g, relaxed2_max_g, phase4_max_error
                    )
                    iter_boxes.extend(phase4_boxes)

            # === 第五阶段：终极抢救 - 尝试所有可能的箱规（2~9头），范围进一步放宽 ===
            if iter_remaining and not is_timeout():
                rescue_min_g = int(round((target_min - 0.4) * 100))
                rescue_max_g = int(round((target_max + 0.45) * 100))
                logger.info(f"=== 第五阶段：终极抢救({rescue_min_g/100:.2f}-{rescue_max_g/100:.2f}kg), 箱规2~9头 ===") if it == 0 else None

                for size in range(9, 1, -1):
                    if not iter_remaining or is_timeout():
                        break
                    if len(iter_remaining) < size:
                        continue
                    rescue_boxes, iter_remaining = greedy_pack_single_size(
                        iter_remaining, size, rescue_min_g, rescue_max_g, None
                    )
                    iter_boxes.extend(rescue_boxes)
        else:
            # === 小箱模式 ===
            for size in box_counts:
                if not iter_remaining or is_timeout():
                    break
                size_boxes, iter_remaining = greedy_pack_single_size(
                    iter_remaining, size, priority_min_g, priority_max_g, max_error_internal
                )
                iter_boxes.extend(size_boxes)

            # 小箱放宽范围
            if iter_remaining and not is_timeout():
                relaxed_min_g = int(round((target_min - 0.1) * 100))
                relaxed_max_g = int(round((target_max + 0.15) * 100))
                for size in box_counts:
                    if not iter_remaining or is_timeout():
                        break
                    relaxed_boxes, iter_remaining = greedy_pack_single_size(
                        iter_remaining, size, relaxed_min_g, relaxed_max_g, phase3_max_error
                    )
                    iter_boxes.extend(relaxed_boxes)

            # 小箱进一步放宽
            if iter_remaining and not is_timeout():
                relaxed2_min_g = int(round((target_min - 0.2) * 100))
                relaxed2_max_g = int(round((target_max + 0.25) * 100))
                for size in box_counts:
                    if not iter_remaining or is_timeout():
                        break
                    relaxed2_boxes, iter_remaining = greedy_pack_single_size(
                        iter_remaining, size, relaxed2_min_g, relaxed2_max_g, phase4_max_error
                    )
                    iter_boxes.extend(relaxed2_boxes)

            # 小箱终极抢救 - 尝试所有可能的箱规（2~9头），范围进一步放宽
            if iter_remaining and not is_timeout():
                rescue_min_g = int(round((target_min - 0.4) * 100))
                rescue_max_g = int(round((target_max + 0.45) * 100))
                logger.info(f"=== 第五阶段(小箱)：终极抢救({rescue_min_g/100:.2f}-{rescue_max_g/100:.2f}kg), 箱规2~9头 ===") if it == 0 else None

                for size in range(9, 1, -1):
                    if not iter_remaining or is_timeout():
                        break
                    if len(iter_remaining) < size:
                        continue
                    rescue_boxes, iter_remaining = greedy_pack_single_size(
                        iter_remaining, size, rescue_min_g, rescue_max_g, None
                    )
                    iter_boxes.extend(rescue_boxes)

        # 评估本轮结果
        current_remaining_count = len(iter_remaining)
        matched_count = len(durians) - current_remaining_count
        match_rate = matched_count / len(durians) * 100 if len(durians) > 0 else 0

        # 统计6头装数量
        six_count = sum(1 for box in iter_boxes if box[0] == 6)

        if current_remaining_count < best_remaining_count:
            best_remaining_count = current_remaining_count
            best_all_boxes = iter_boxes
            best_remaining = iter_remaining
            logger.info(f"迭代 {it+1:2d}: 装箱{len(iter_boxes)}个, 剩余{current_remaining_count}, 匹配率{match_rate:.1f}%, 6头装{six_count}箱 ✓")

        # 匹配率达 98% 以上可提前终止
        if best_remaining_count <= max(1, int(len(durians) * 0.02)):
            logger.info(f"匹配率已达 {(1 - best_remaining_count/len(durians))*100:.1f}%，提前终止")
            break

    all_boxes = best_all_boxes if best_all_boxes is not None else []
    remaining = best_remaining if best_remaining is not None else int_data[:]

    # 转换为榴莲对象
    final_groups = []
    for _, durian_ids, _, _ in all_boxes:
        final_groups.append([durian_dict[id_] for id_ in durian_ids])

    unmatched_list = [durian_dict[id_] for id_, _ in remaining]

    # 统计
    elapsed = time.time() - start_time
    total_boxes = len(all_boxes)
    six_count = sum(1 for box in all_boxes if box[0] == 6)
    six_ratio = six_count / total_boxes if total_boxes > 0 else 0

    # 验证 max_error_internal
    if max_error_internal is not None and all_boxes:
        violations = [box for box in all_boxes if box[3] > max_error_internal]
        if violations:
            logger.warning(f"警告: {len(violations)}箱超出max_error限制")

    logger.info(f"=== 装箱完成 ===")
    logger.info(f"  耗时: {elapsed:.1f}秒")
    logger.info(f"  总箱数: {total_boxes}, 6头装: {six_count} ({six_ratio*100:.0f}%)")
    logger.info(f"  已匹配: {len(durians) - len(unmatched_list)}个, 剩余: {len(unmatched_list)}个")

    if is_timeout():
        logger.warning(f"注意: 算法因超时({timeout_seconds}秒)提前结束")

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
