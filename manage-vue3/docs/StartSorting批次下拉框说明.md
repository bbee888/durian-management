# StartSorting 页面批次下拉框功能说明

## 功能概述

将"当前批次"文本显示改为下拉框选择，支持查看所有已完成的批次数据，默认显示第一个完成的批次。

## 修改内容

### 1. UI 修改

**原代码**（第59行）：
```vue
<div class="text-gray-600">当前批次：{{ packingResult.batch_no || '未选择' }}</div>
```

**新代码**：
```vue
<el-select
  v-model="selectedViewBatch"
  placeholder="选择批次查看"
  size="default"
  style="width: 400px"
  @change="handleViewBatchChange"
  clearable
>
  <el-option
    v-for="item in viewBatchOptions"
    :key="item.value"
    :label="item.label"
    :value="item.value"
  >
    <div class="flex items-center justify-between w-full">
      <span>{{ item.label }}</span>
      <el-tag
        :type="item.status === 2 ? 'success' : 'warning'"
        size="small"
      >
        {{ item.status === 2 ? '已完成' : '进行中' }}
      </el-tag>
    </div>
  </el-option>
</el-select>
```

### 2. 数据结构

#### 新增响应式变量

```typescript
// 用于查看结果的批次（已完成）
const selectedViewBatch = ref<number | null>(null)

// 可查看的批次列表（已完成）
const viewBatchOptions = ref<{ value: number; label: string; status: number }[]>([])
```

#### 保留原有变量

```typescript
// 用于装箱的批次（进行中）- 在算法配置区
const selectedBatch = ref<number | null>(null)
const batchOptions = ref<{ value: number; label: string }[]>([])
```

### 3. API 调用

#### 新增方法

```typescript
// 获取已完成的批次列表（status=2）
const fetchViewBatchList = async () => {
  const res: any = await batchApi.getBatchList({ page: 1, size: 100, status: 2 })
  if (res.code === 200) {
    viewBatchOptions.value = (res.data.list || []).map((batch: any) => ({
      value: batch.id,
      label: `${batch.batch_no} - ${batch.fruit_type}果 - ${batch.origin || '未知产地'} (${batch.total_count}个)`,
      status: batch.status
    }))

    // 默认选择第一个
    if (viewBatchOptions.value.length > 0 && !selectedViewBatch.value) {
      selectedViewBatch.value = viewBatchOptions.value[0].value
      await fetchPackingResult(selectedViewBatch.value)
    }
  }
}
```

#### 修改的方法

```typescript
// 切换查看批次
const handleViewBatchChange = async (batchId: number | null) => {
  if (batchId) {
    await fetchPackingResult(batchId)
  } else {
    // 清空选择时重置数据
    packingResult.value = {
      batch_no: '',
      fruit_type: '',
      origin: '',
      total_boxes: 0,
      average_weight: 0,
      match_rate: 0,
      unmatched_count: 0,
      boxes: []
    }
  }
}
```

#### 修改装箱成功后的逻辑

```typescript
if (res.ok && data.code === 200) {
  ElMessage.success(`匹配成功，共生成 ${data.data?.box_count || 0} 箱`)

  // 刷新批次列表
  await Promise.all([
    fetchBatchList(),      // 刷新可装箱的批次列表
    fetchViewBatchList()   // 刷新可查看的批次列表
  ])

  // 刷新装箱结果
  await fetchPackingResult(selectedBatch.value)

  // 切换到新完成的批次
  selectedViewBatch.value = selectedBatch.value
}
```

### 4. 组件挂载

```typescript
onMounted(async () => {
  console.log('StartSorting 组件已挂载')
  await Promise.all([
    fetchBatchList(),      // 获取可装箱的批次（进行中）
    fetchViewBatchList()   // 获取可查看的批次（已完成）
  ])
})
```

## 功能特点

### 1. 两个独立的批次选择器

**算法配置区**（可折叠面板）：
- 用于选择"进行中"的批次进行装箱
- 只显示 status=1 的批次
- 装箱完成后，批次会从列表中移出

**查看结果区**（标题下方）：
- 用于选择"已完成"的批次查看装箱结果
- 只显示 status=2 的批次
- 显示批次状态标签（已完成/进行中）
- 支持清空选择

### 2. 批次状态显示

下拉框选项中显示批次状态标签：
- 绿色标签："已完成"（status=2）
- 橙色标签："进行中"（status=1）

### 3. 自动选择

- 页面加载时自动选择第一个已完成的批次
- 装箱成功后自动切换到新完成的批次

### 4. 数据联动

切换批次时，所有统计数据和装箱数据会自动更新：
- 总装箱数
- 平均重量
- 匹配成功率
- 未匹配数量
- 箱子列表（格子/列表视图）

## 用户体验

### 页面加载流程

```
1. 组件挂载
   ↓
2. 并行获取两个批次列表
   - 进行中的批次（用于装箱）
   - 已完成的批次（用于查看）
   ↓
3. 自动选择第一个已完成的批次
   ↓
4. 加载该批次的装箱结果
   ↓
5. 显示统计数据和箱子列表
```

### 装箱流程

```
1. 在算法配置区选择进行中的批次
   ↓
2. 选择果型大小
   ↓
3. 点击"开始装箱"
   ↓
4. 算法计算并生成分组
   ↓
5. 批次状态更新为已完成（status=2）
   ↓
6. 刷新两个批次列表
   - 进行中的批次列表（移除已完成的）
   - 已完成的批次列表（添加新的）
   ↓
7. 自动切换到新完成的批次
   ↓
8. 显示装箱结果
```

### 查看历史批次

```
1. 在查看结果区点击下拉框
   ↓
2. 选择要查看的批次
   ↓
3. 页面自动加载该批次的装箱结果
   ↓
4. 显示统计数据和箱子列表
   ↓
5. 可以切换格子/列表视图
```

## 注意事项

1. **两个选择器独立**：
   - 算法配置区的选择器用于装箱
   - 查看结果区的选择器用于查看
   - 它们是独立的，互不影响

2. **批次列表实时更新**：
   - 装箱完成后会刷新两个列表
   - 确保列表数据始终是最新的

3. **清空选择**：
   - 支持清空查看批次选择
   - 清空后会重置所有数据

4. **状态标签**：
   - 使用 Element Plus 的 Tag 组件
   - 根据批次状态显示不同颜色

## 测试场景

### 场景1：首次加载页面
- 预期：显示第一个已完成的批次及其装箱结果

### 场景2：执行装箱
- 预期：装箱完成后自动切换到新完成的批次

### 场景3：查看历史批次
- 预期：切换批次后正确显示对应的数据

### 场景4：清空选择
- 预期：数据重置，显示空状态

### 场景5：批次列表为空
- 预期：下拉框显示占位符"选择批次查看"

## 相关文件

- `manage-vue3/src/views/StartSorting.vue` - 装箱结果页面（已修改）
- `fastapi/app/routers/packing.py` - 装箱API路由（已修改批次状态更新）
- `fastapi/app/routers/batch.py` - 批次管理API
