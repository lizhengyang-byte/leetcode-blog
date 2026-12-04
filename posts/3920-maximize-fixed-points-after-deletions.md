---
title: "3920. 删除元素后最大固定点数目"
problem_id: "3920"
slug: "maximize-fixed-points-after-deletions"
difficulty: "困难"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-fixed-points-after-deletions/"
generated: "2026-12-04"
---

# 3920. 删除元素后最大固定点数目

> **难度**：困难　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-fixed-points-after-deletions/)

## 一、题意与约束

给你一个整数数组 `nums`。

如果 `nums[i] == i`，则位置 `i` 被称为 <strong>固定点</strong>。

允许你从数组中删除 <strong>任意</strong> 数量的元素（包括零个）。在每次删除后，剩余元素 <strong>向左移动</strong>，并且下标从 0 开始重新分配。

返回一个整数，表示在执行任意次数的删除操作后，可以获得的 <strong>最大</strong> 固定点数量。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [0,2,1]

<strong>输出：</strong> 2

<strong>解释：</strong>

- 删除 `nums[1] = 2`。数组变为 `[0, 1]`。

- 现在，`nums[0] = 0` 且 `nums[1] = 1`，因此两个下标都是固定点。

- 因此，答案为 2。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [3,1,2]

<strong>输出：</strong> 2

<strong>解释：</strong>

- 不删除任何元素。数组保持为 `[3, 1, 2]`。

- 此时，`nums[1] = 1` 且 `nums[2] = 2`，因此这些下标是固定点。

- 因此，答案为 2。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [1,0,1,2]

<strong>输出：</strong> 3

<strong>解释：</strong>

- 删除 `nums[0] = 1`。数组变为 `[0, 1, 2]`。

- 现在，`nums[0] = 0`，`nums[1] = 1`，且 `nums[2] = 2`，因此所有下标都是固定点。

- 因此，答案为 3。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `0 <= nums[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**删除元素后最大固定点数目**。它被标记为「基础算法」，难度为「困难」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3

class Solution:
    def maxFixedPoints(self, nums: list[int]) -> int:
        n = len(nums)
        ev = {}
        for i, v in enumerate(nums):
            if v <= i:
                ev.setdefault(v, []).append(i - v)
        ds = sorted({d for lst in ev.values() for d in lst})
        idx = {d: i + 1 for i, d in enumerate(ds)}
        size = len(ds) + 1
        bit = [0] * (size + 1)
        ans = 0
        for v in sorted(ev):
            lst = sorted(ev[v], reverse=True)
            for d in lst:
                i = idx[d]
                q = 0
                j = i
                while j > 0:
                    if bit[j] > q:
                        q = bit[j]
                    j -= j & -j
                val = q + 1
                if val > ans:
                    ans = val
                j = i
                while j <= size:
                    if val > bit[j]:
                        bit[j] = val
                    j += j & -j
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 6 行：`for i, v in enumerate(nums):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 32 行 `return ans` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：删除元素后最大固定点数目"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

