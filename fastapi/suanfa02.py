import random
import math
from collections import defaultdict

# 榴莲数据
data = {
    "A001": 2.15, "A002": 2.55, "A003": 5.0, "A004": 2.2, "A005": 2.6,
    "A006": 3.1, "A007": 1.35, "A008": 1.75, "A009": 3.85, "A010": 2.45,
    "A011": 2.05, "A012": 2.6, "A013": 3.1, "A014": 1.75, "A015": 1.35,
    "A016": 3.85, "A017": 2.45, "A018": 2.05, "A019": 1.7, "A020": 2.1,
    "A021": 1.6, "A022": 2.15, "A023": 2.05, "A024": 2.8, "A025": 2.3,
    "A026": 2.5, "A027": 2.1, "A028": 2.2, "A029": 2.45, "A030": 3.25,
    "A031": 3.35, "A032": 2.1, "A033": 2.8, "A034": 3.75, "A035": 2.05,
    "A036": 2.8, "A037": 2.45, "A038": 3.35, "A039": 2.45, "A040": 2.7,
    "A041": 2.45, "A042": 2.7, "A043": 3.35, "A044": 2.65, "A045": 2.45,
    "A046": 2.3, "A047": 3.35, "A048": 2.65, "A049": 2.45, "A050": 2.3,
    "A051": 2.1, "A052": 4.25, "A053": 2.9, "A054": 2.4, "A055": 2.1,
    "A056": 2.4, "A057": 2.1, "A058": 4.25, "A059": 2.9, "A060": 2.0,
    "A061": 2.3, "A062": 2.2, "A063": 2.3, "A064": 2.45, "A065": 4.15,
    "A066": 2.6, "A067": 4.2, "A068": 3.1, "A069": 2.25, "A070": 2.2,
    "A071": 2.1, "A072": 4.8, "A073": 3.45, "A074": 3.35, "A075": 3.45,
    "A076": 3.05, "A077": 3.35, "A078": 2.3, "A079": 2.0, "A080": 2.35,
    "A081": 2.5, "A082": 3.0, "A083": 5.0, "A084": 2.45, "A085": 2.25,
    "A086": 2.45, "A087": 2.95, "A088": 2.9, "A089": 3.2, "A090": 2.3,
    "A091": 3.55, "A092": 2.25, "A093": 2.35, "A094": 3.9, "A095": 2.35,
    "A096": 3.35, "A097": 2.65, "A098": 2.0, "A099": 2.4, "A100": 2.4,
    "A101": 2.55, "A102": 4.0, "A103": 3.4, "A104": 4.5, "A105": 2.5,
    "A106": 3.05, "A107": 2.8, "A108": 2.6, "A109": 3.55, "A110": 2.4,
    "A111": 2.55, "A112": 3.2, "A113": 3.4, "A114": 4.4, "A115": 2.45,
    "A116": 3.45, "A117": 2.55, "A118": 3.5, "A119": 2.55, "A120": 3.15,
    "A121": 3.05, "A122": 2.2, "A123": 2.55, "A124": 2.65, "A125": 3.25,
    "A126": 2.0, "A127": 2.5, "A128": 2.35, "A129": 1.9, "A130": 3.1,
    "A131": 1.9, "A132": 3.35, "A133": 3.05, "A134": 2.65, "A135": 2.55,
    "A136": 2.2, "A137": 3.3, "A138": 3.35, "A139": 4.55, "A140": 4.6,
    "A141": 3.7, "A142": 2.15, "A143": 2.9, "A144": 2.6, "A145": 3.1,
    "A146": 2.5, "A147": 1.85, "A148": 1.75, "A149": 2.2, "A150": 1.7,
    "A151": 1.85, "A152": 3.1, "A153": 2.5, "A154": 4.1, "A155": 2.4,
    "A156": 2.5, "A157": 3.3, "A158": 3.3, "A159": 3.8, "A160": 3.1,
    "A161": 3.1, "A162": 3.05, "A163": 2.45, "A164": 2.2, "A165": 3.9,
    "A166": 2.3, "A167": 2.75, "A168": 2.1, "A169": 2.75, "A170": 2.45,
    "A171": 2.45, "A172": 2.6, "A173": 3.3, "A174": 1.7, "A175": 3.2,
    "A176": 2.5, "A177": 2.25, "A178": 2.2, "A179": 2.65, "A180": 2.75,
    "A181": 1.85, "A182": 2.2, "A183": 2.65, "A184": 2.15, "A185": 2.3,
    "A186": 2.4, "A187": 4.55, "A188": 4.0, "A189": 4.9, "A190": 2.2,
    "A191": 1.85, "A192": 2.8, "A193": 3.3, "A194": 4.95, "A195": 2.25,
    "A196": 2.05, "A197": 2.25, "A198": 3.0, "A199": 2.3, "A200": 2.15,
    "A201": 2.6, "A202": 4.85, "A203": 3.1, "A204": 3.05, "A205": 4.8,
    "A206": 2.3, "A207": 2.5, "A208": 3.3, "A209": 2.25, "A210": 2.65,
    "A211": 2.3, "A212": 5.0, "A213": 3.3, "A214": 2.2, "A215": 2.5,
    "A216": 2.3, "A217": 2.05, "A218": 2.55, "A219": 2.75, "A220": 2.05,
    "A221": 2.25, "A222": 3.2, "A223": 2.2, "A224": 2.05, "A225": 4.9,
    "A226": 3.35, "A227": 3.85, "A228": 2.65, "A229": 2.2, "A230": 2.25,
    "A231": 2.7, "A232": 2.55, "A233": 2.25, "A234": 2.5, "A235": 2.8,
    "A236": 2.55, "A237": 2.85, "A238": 2.8, "A239": 2.7, "A240": 2.6,
    "A241": 1.75, "A242": 2.0, "A243": 1.8, "A244": 2.75, "A245": 2.65,
    "A246": 3.55, "A247": 2.55, "A248": 3.85, "A249": 4.9, "A250": 3.35,
    "A251": 2.25, "A252": 2.25, "A253": 2.3, "A254": 1.85, "A255": 2.55,
    "A256": 3.35, "A257": 5.27, "A258": 2.85, "A259": 2.2, "A260": 1.55,
    "A261": 2.0, "A262": 1.9, "A263": 5.25, "A264": 4.35, "A265": 2.7,
    "A266": 1.6, "A267": 2.0, "A268": 3.7, "A269": 2.7, "A270": 2.75,
    "A271": 2.25, "A272": 3.0, "A273": 4.9, "A274": 2.65, "A275": 3.4,
    "A276": 4.55, "A277": 3.5, "A278": 2.65, "A279": 3.55, "A280": 4.25,
    "A281": 4.8, "A282": 2.5, "A283": 2.6, "A284": 2.8, "A285": 2.8,
    "A286": 2.65, "A287": 2.2, "A288": 3.1, "A289": 2.6, "A290": 2.55,
    "A291": 2.25, "A292": 3.0, "A293": 2.55, "A294": 2.15, "A295": 3.45,
    "A296": 2.25, "A297": 2.65, "A298": 2.4, "A299": 2.7, "A300": 3.65,
    "A301": 1.75, "A302": 2.2, "A303": 2.1, "A304": 2.0, "A305": 2.65,
    "A306": 3.4, "A307": 3.25, "A308": 4.1, "A309": 2.85, "A310": 1.85,
    "A311": 3.0, "A312": 3.25, "A313": 3.9, "A314": 3.2, "A315": 3.6,
    "A316": 2.5, "A317": 3.6, "A318": 3.15, "A319": 3.35, "A320": 3.1,
    "A321": 3.2, "A322": 2.6, "A323": 2.85, "A324": 2.2, "A325": 2.3,
    "A326": 2.95, "A327": 3.0, "A328": 3.6, "A329": 2.3, "A330": 2.25,
    "A331": 2.45, "A332": 2.6, "A333": 2.95, "A334": 3.05, "A335": 3.8,
    "A336": 2.5, "A337": 2.25, "A338": 1.85, "A339": 2.25, "A340": 2.15,
    "A341": 2.35, "A342": 4.0, "A343": 3.85, "A344": 2.2, "A345": 2.2,
    "A346": 2.55, "A347": 2.5, "A348": 3.0, "A349": 2.3, "A350": 2.65,
    "A351": 3.2, "A352": 4.0, "A353": 4.05, "A354": 3.95, "A355": 2.5,
    "A356": 2.45, "A357": 2.3, "A358": 2.4, "A359": 2.45, "A360": 2.8,
    "A361": 3.3, "A362": 2.55, "A363": 2.7, "A364": 3.3, "A365": 2.55,
    "A366": 2.4, "A367": 2.5, "A368": 2.95, "A369": 2.95, "A370": 3.05,
    "A371": 2.4, "A372": 2.95, "A373": 2.55, "A374": 3.4, "A375": 1.75,
    "A376": 5.05, "A377": 3.05, "A378": 2.55, "A379": 3.35, "A380": 1.9,
    "A381": 2.35, "A382": 3.0, "A383": 2.75, "A384": 4.25, "A385": 3.2,
    "A386": 2.75, "A387": 2.6, "A388": 2.45, "A389": 2.9, "A390": 3.0,
    "A391": 3.4, "A392": 3.15, "A393": 2.5, "A394": 4.5, "A395": 2.5,
    "A396": 2.5, "A397": 3.15, "A398": 3.4, "A399": 2.5, "A400": 3.45,
    "A401": 1.75, "A402": 1.95, "A403": 1.75, "A404": 1.9, "A405": 2.9,
    "A406": 3.85, "A407": 2.55, "A408": 2.55, "A409": 2.35, "A410": 2.25,
    "A411": 2.9, "A412": 3.65, "A413": 2.5, "A414": 3.15, "A415": 2.15,
    "A416": 2.9, "A417": 3.65, "A418": 2.5, "A419": 3.15, "A420": 2.15,
    "A421": 2.9, "A422": 2.7, "A423": 2.5, "A424": 3.0, "A425": 2.7,
    "A426": 2.3, "A427": 3.1
}



LOW = 18.9
HIGH = 19.1
BOX_SIZES = [6, 7, 8, 5, 9]   # 优先顺序

# ---------- 重量整数化 ----------
def f2i(w):
    return int(round(w * 100))

LOW_INT = f2i(LOW)
HIGH_INT = f2i(HIGH)

# ---------- 组合搜索（增强版，返回更多结果）----------
def find_combinations(items, size, low, high, max_results=800):
    n = len(items)
    if n < size:
        return []
    sorted_items = sorted(items, key=lambda x: x[1])
    ids = [x[0] for x in sorted_items]
    weights = [x[1] for x in sorted_items]

    # 前缀最小和
    pref_min = [0]*(n+1)
    for i in range(n):
        pref_min[i+1] = pref_min[i] + weights[i]
    # 后缀最大和（用于快速估算）
    weights_desc = sorted(weights, reverse=True)
    pref_max = [0]*(n+1)
    for i in range(n):
        pref_max[i+1] = pref_max[i] + weights_desc[i]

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
        # 最小可能和
        min_possible = cur_sum + (pref_min[start+remain] - pref_min[start])
        if min_possible > high:
            return
        # 最大可能和：剩余中选最大的 remain 个
        # 可以用后缀最大，但 weights 已排序，最大 remain 即最后 remain 个
        max_possible = cur_sum + sum(weights[-remain:])
        if max_possible < low:
            return

        for i in range(start, n):
            w = weights[i]
            if cur_sum + w > high:
                break
            path.append(ids[i])
            dfs(i+1, remain-1, cur_sum + w)
            path.pop()

    dfs(0, size, 0)
    return results


# ---------- 模拟退火式贪心装箱 ----------
def annealed_pack(all_items, sizes_order, low, high, initial_temp=5.0, cooling=0.95):
    """
    每次选组合时，按概率接受非最优组合，增加探索。
    """
    remaining = all_items[:]
    random.shuffle(remaining)
    boxes = []
    temp = initial_temp

    for size in sizes_order:
        while True:
            if len(remaining) < size:
                break
            combos = find_combinations(remaining, size, low, high, max_results=500)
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

            boxes.append((size, list(chosen_combo), total_w / 100.0))
            chosen_set = set(chosen_combo)
            remaining = [item for item in remaining if item[0] not in chosen_set]
            temp *= cooling

    remaining_dict = {id_: data[id_] for id_, _ in remaining}
    return boxes, remaining_dict


# ---------- 后处理：抢救剩余榴莲 ----------
def rescue_remaining(remaining_items, low, high):
    """
    尝试用任何数量的组合（2~9个）对剩余榴莲进行最后抢救。
    """
    if len(remaining_items) < 2:
        return [], remaining_items
    rescued_boxes = []
    # 按数量从多到少尝试
    for size in range(9, 1, -1):
        if len(remaining_items) < size:
            continue
        # 尝试找组合
        combos = find_combinations(remaining_items, size, low, high, max_results=200)
        if combos:
            # 直接选第一个
            chosen_combo, total_w = combos[0]
            rescued_boxes.append((size, list(chosen_combo), total_w / 100.0))
            chosen_set = set(chosen_combo)
            remaining_items = [item for item in remaining_items if item[0] not in chosen_set]
            # 继续尝试同一 size，直到无法组
            while True:
                if len(remaining_items) < size:
                    break
                combos2 = find_combinations(remaining_items, size, low, high, max_results=100)
                if not combos2:
                    break
                chosen2, tw2 = combos2[0]
                rescued_boxes.append((size, list(chosen2), tw2 / 100.0))
                chosen_set2 = set(chosen2)
                remaining_items = [item for item in remaining_items if item[0] not in chosen_set2]
    remaining_dict = {id_: data[id_] for id_, _ in remaining_items}
    return rescued_boxes, remaining_dict


# ---------- 主函数 ----------
def pack_boxes_ultimate(data, low, high, sizes, iterations=25):
    int_data = [(k, f2i(v)) for k, v in data.items()]
    low_int = f2i(low)
    high_int = f2i(high)

    best_remaining = len(data)
    best_boxes = None
    best_unmatched = None

    for it in range(iterations):
        # 调整箱规顺序：保留6优先，其余随机
        cur_sizes = sizes[:]
        if it > 0:
            tail = cur_sizes[1:]
            random.shuffle(tail)
            cur_sizes = [cur_sizes[0]] + tail

        boxes, unmatched = annealed_pack(int_data, cur_sizes, low_int, high_int,
                                         initial_temp=5.0, cooling=0.95)

        # 后处理抢救
        remaining_list = [(k, f2i(v)) for k, v in unmatched.items()]
        rescued, final_unmatched = rescue_remaining(remaining_list, low_int, high_int)
        boxes.extend(rescued)

        if len(final_unmatched) < best_remaining:
            best_remaining = len(final_unmatched)
            best_boxes = boxes
            best_unmatched = final_unmatched
            print(f"迭代 {it+1:2d}: 装箱 {len(boxes)} 个, 剩余 {len(final_unmatched)} 个")
            if best_remaining <= 5:   # 几乎完美
                break

    return best_boxes, best_unmatched


# ---------- 结果输出 ----------
def print_result(boxes, unmatched):
    print("\n" + "="*50)
    print(f"共装箱 {len(boxes)} 个，未匹配榴莲 {len(unmatched)} 个")
    total_weight = 0.0
    for i, (size, ids, weight) in enumerate(boxes):
        total_weight += weight
        print(f"箱 {i+1:3d} ({size}个): {ids}  总重={weight:.2f}kg")
    print("\n未匹配榴莲:")
    unmatched_ids = list(unmatched.keys())
    unmatched_weights = list(unmatched.values())
    print(f"编号: {unmatched_ids}")
    print(f"重量: {unmatched_weights}")
    print(f"未匹配总重: {sum(unmatched_weights):.2f}kg")
    print(f"所有榴莲总重: {sum(data.values()):.2f}kg")
    if boxes:
        util = total_weight / sum(data.values()) * 100
        print(f"装箱利用率: {total_weight:.2f} / {sum(data.values()):.2f} = {util:.1f}%")


# ---------- 执行 ----------
if __name__ == "__main__":
    boxes, unmatched = pack_boxes_ultimate(data, LOW, HIGH, BOX_SIZES, iterations=80)
    print_result(boxes, unmatched)