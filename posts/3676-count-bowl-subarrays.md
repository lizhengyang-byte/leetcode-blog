---
title: "3676. 碗子数组的数目"
problem_id: "3676"
slug: "count-bowl-subarrays"
difficulty: "中等"
category: "堆与有序集合"
tags: ["栈", "数组", "单调栈"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-bowl-subarrays/"
generated: "2026-12-04"
---

# 3676. 碗子数组的数目

> **难度**：中等　**主题**：栈 · 数组 · 单调栈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-bowl-subarrays/)

## 一、题意与约束

给你一个整数数组 `nums`，包含 <strong>互不相同</strong> 的元素。

`nums` 的一个子数组 `nums[l...r]` 被称为 <strong>碗（bowl）</strong>，如果它满足以下条件：

- 子数组的长度至少为 3。也就是说，`r - l + 1 >= 3`。

- 其两端元素的 <strong>最小值</strong> <strong>严格大于</strong> 中间所有元素的 <strong>最大值</strong>。也就是说，`min(nums[l], nums[r]) > max(nums[l + 1], ..., nums[r - 1])`。

返回 `nums` 中 <strong>碗</strong> 子数组的数量。

<strong>子数组</strong> 是数组中连续的元素序列。

<strong>示例 1:</strong>

<strong>输入:</strong> nums = [2,5,3,1,4]

<strong>输出:</strong> 2

<strong>解释:</strong>

碗子数组是 `[3, 1, 4]` 和 `[5, 3, 1, 4]`。

- `[3, 1, 4]` 是一个碗，因为 `min(3, 4) = 3 > max(1) = 1`。

- `[5, 3, 1, 4]` 是一个碗，因为 `min(5, 4) = 4 > max(3, 1) = 3`。

<strong>示例 2:</strong>

<strong>输入:</strong> nums = [5,1,2,3,4]

<strong>输出:</strong> 3

<strong>解释:</strong>

碗子数组是 `[5, 1, 2]`、`[5, 1, 2, 3]` 和 `[5, 1, 2, 3, 4]`。

<strong>示例 3:</strong>

<strong>输入:</strong> nums = [1000000000,999999999,999999998]

<strong>输出:</strong> 0

<strong>解释:</strong>

没有子数组是碗。

<strong>提示:</strong>

- `3 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `nums` 由不同的元素组成。

## 二、思考过程

先抓住题目的对象与目标：**碗子数组的数目**。它被标记为「栈、数组、单调栈」，难度为「中等」。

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
class Solution:
    def bowlSubarrays(self, nums: List[int]) -> int:
        n = len(nums)
        LOG = max(1, n.bit_length())
        nge = [-1] * n
        st = []
        for i in range(n - 1, -1, -1):
            while st and nums[st[-1]] < nums[i]:
                st.pop()
            nge[i] = st[-1] if st else -1
            st.append(i)
        depth = [0] * n
        up = [[-1] * n for _ in range(LOG)]
        for i in range(n - 1, -1, -1):
            j = nge[i]
            up[0][i] = j
            depth[i] = 1 + (depth[j] if j != -1 else 0)
        for k in range(1, LOG):
            row = up[k]
            prev = up[k - 1]
            for i in range(n):
                j = prev[i]
                row[i] = prev[j] if j != -1 else -1
        ans = 0
        for l in range(n - 1):
            m = nge[l] if nge[l] != -1 else n - 1
            start = l + 1
            last = start
            for k in range(LOG - 1, -1, -1):
                nxt = up[k][last]
                if nxt != -1 and nxt <= m:
                    last = nxt
            cnt = depth[start] - depth[last] + 1
            if cnt > 1:
                ans += cnt - 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 8 行：`for i in range(n - 1, -1, -1):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 37 行 `return ans` |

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
    A["读题：碗子数组的数目"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

