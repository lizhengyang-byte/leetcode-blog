---
title: "3835. 开销小于等于 K 的子数组数目"
problem_id: "3835"
slug: "count-subarrays-with-cost-less-than-or-equal-to-k"
difficulty: "中等"
category: "堆与有序集合"
tags: ["队列", "数组", "Monotonic Queue"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-subarrays-with-cost-less-than-or-equal-to-k/"
generated: "2026-12-05"
---

# 3835. 开销小于等于 K 的子数组数目

> **难度**：中等　**主题**：队列 · 数组 · Monotonic Queue　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-subarrays-with-cost-less-than-or-equal-to-k/)

## 一、题意与约束

给你一个整数数组 `nums`，和一个整数 `k`。

对于任意子数组 `nums[l..r]`，其 <strong>开销</strong> 定义为：

`cost = (max(nums[l..r]) - min(nums[l..r])) * (r - l + 1)`。

返回一个整数，表示 `nums` 中开销 <strong>小于或等于</strong> `k` 的子数组数量。

<strong>子数组</strong> 是数组中连续的 <strong>非空</strong> 元素序列。

<strong>示例 1:</strong>

<strong>输入：</strong> nums = [1,3,2], k = 4

<strong>输出：</strong> 5

<strong>解释：</strong>

考虑 `nums` 的所有子数组：

- `nums[0..0]`: `cost = (1 - 1) * 1 = 0`

- `nums[0..1]`: `cost = (3 - 1) * 2 = 4`

- `nums[0..2]`: `cost = (3 - 1) * 3 = 6`

- `nums[1..1]`: `cost = (3 - 3) * 1 = 0`

- `nums[1..2]`: `cost = (3 - 2) * 2 = 2`

- `nums[2..2]`: `cost = (2 - 2) * 1 = 0`

共有 5 个子数组的开销小于或等于 4。

<strong>示例 2:</strong>

<strong>输入：</strong> nums = [5,5,5,5], k = 0

<strong>输出：</strong> 10

<strong>解释：</strong>

对于 `nums` 的任何子数组，最大值和最小值都相同，因此开销始终为 0。

因此，`nums` 的每个子数组的开销都小于或等于 0。

对于长度为 4 的数组，子数组的总数为 `(4 * 5) / 2 = 10`。

<strong>示例 3:</strong>

<strong>输入：</strong> nums = [1,2,3], k = 0

<strong>输出：</strong> 3

<strong>解释：</strong>

`nums` 中开销为 0 的子数组仅包含单元素子数组，共有 3 个。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `0 <= k <= 10¹⁵`

## 二、思考过程

先抓住题目的对象与目标：**开销小于等于 K 的子数组数目**。它被标记为「队列、数组、Monotonic Queue」，难度为「中等」。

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
from typing import List
from collections import deque

class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        n = len(nums)
        maxd = deque()
        mind = deque()
        l = 0
        ans = 0
        for r in range(n):
            while maxd and nums[maxd[-1]] <= nums[r]:
                maxd.pop()
            maxd.append(r)
            while mind and nums[mind[-1]] >= nums[r]:
                mind.pop()
            mind.append(r)
            while (nums[maxd[0]] - nums[mind[0]]) * (r - l + 1) > k:
                l += 1
                while maxd and maxd[0] < l:
                    maxd.popleft()
                while mind and mind[0] < l:
                    mind.popleft()
            ans += r - l + 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 11 行：`for r in range(n):` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 25 行 `return ans` |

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
    A["读题：开销小于等于 K 的子数组数目"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

