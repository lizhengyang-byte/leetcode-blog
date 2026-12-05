---
title: "3362. 零数组变换 III"
problem_id: "3362"
slug: "zero-array-transformation-iii"
difficulty: "中等"
category: "堆与有序集合"
tags: ["贪心", "数组", "双指针", "前缀和", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/zero-array-transformation-iii/"
generated: "2026-12-05"
---

# 3362. 零数组变换 III

> **难度**：中等　**主题**：贪心 · 数组 · 双指针 · 前缀和 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/zero-array-transformation-iii/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个二维数组 `queries` ，其中 `queries[i] = [l<sub>i</sub>, r<sub>i</sub>]` 。

每一个 `queries[i]` 表示对于 `nums` 的以下操作：

- 将 `nums` 中下标在范围 `[l<sub>i</sub>, r<sub>i</sub>]` 之间的每一个元素 <strong>最多</strong> 减少<strong></strong>1 。

- 坐标范围内每一个元素减少的值相互 <strong>独立</strong> 。

<strong>零数组</strong> 指的是一个数组里所有元素都等于 0 。

请你返回 <strong>最多</strong> 可以从 `queries` 中删除多少个元素，使得 `queries` 中剩下的元素仍然能将 `nums` 变为一个 <strong>零数组</strong> 。如果无法将 `nums` 变为一个 <strong>零数组</strong> ，返回 -1 。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [2,0,2], queries = [[0,2],[0,2],[1,1]]

<strong>输出：</strong>1

<strong>解释：</strong>

删除 `queries[2]` 后，`nums` 仍然可以变为零数组。

- 对于 `queries[0]` ，将 `nums[0]` 和 `nums[2]` 减少 1 ，将 `nums[1]` 减少 0 。

- 对于 `queries[1]` ，将 `nums[0]` 和 `nums[2]` 减少 1 ，将 `nums[1]` 减少 0 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [1,1,1,1], queries = [[1,3],[0,2],[1,3],[1,2]]

<strong>输出：</strong>2

<strong>解释：</strong>

可以删除 `queries[2]` 和 `queries[3]` 。

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [1,2,3,4], queries = [[0,3]]

<strong>输出：</strong>-1

<strong>解释：</strong>

`nums` 无法通过 `queries` 变成零数组。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `0 <= nums[i] <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `queries[i].length == 2`

- `0 <= l<sub>i</sub><= r<sub>i</sub>< nums.length`

## 二、思考过程

先抓住题目的对象与目标：**零数组变换 III**。它被标记为「贪心、数组、双指针、前缀和」，难度为「中等」。

第一层思考：每次只需要当前最小/最大候选，而不需要完整排序。堆用局部有序性换取更低的维护成本；有序集合则支持排名与前后驱查询。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **堆与有序集合**。形式化建模如下：

堆维护偏序：父节点不大于（或不小于）子节点。插入与删除堆顶的代价为 $O(\log n)$，取极值为 $O(1)$。若只需前 $k$ 个候选，保留大小为 $k$ 的堆即可把空间压到 $O(k)$。

![堆与有序集合结构示意图](../assets/diagrams/heap.svg)

*图：局部堆序：堆顶始终是当前最优候选。*

## 四、算法设计

1. 选择极值方向
2. 维护容量或堆序
3. 弹出无效候选
4. 取堆顶作为答案

## 五、代码实现

```python3
import heapq
class Solution:
    def maxRemoval(self, nums: List[int], queries: List[List[int]]) -> int:
        n = len(nums)
        q = sorted(queries)
        heap = []
        diff = [0] * (n + 1)
        cur = 0
        used = 0
        p = 0
        for i in range(n):
            while p < len(q) and q[p][0] <= i:
                heapq.heappush(heap, -q[p][1])
                p += 1
            cur += diff[i]
            while cur < nums[i]:
                while heap and -heap[0] < i:
                    heapq.heappop(heap)
                if not heap:
                    return -1
                r = -heapq.heappop(heap)
                used += 1
                cur += 1
                diff[r + 1] -= 1
        return len(queries) - used

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 11 行：`for i in range(n):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 20 行 `return -1`；第 25 行 `return len(queries) - used` |

代码的骨架是“维护 堆与有序集合 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

堆序保证堆顶是当前极值；每次弹出后下沉恢复堆序，因此连续取出的序列单调。

## 八、复杂度分析

- **时间**：O(n log n)（堆操作）或 O(n log k)
- **空间**：O(n) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 堆顶为空
- 相同优先级元素的稳定性
- 容量 k 大于元素数

## 十、算法地图

```mermaid
flowchart LR
    A["读题：零数组变换 III"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

