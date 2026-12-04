---
title: "3690. 拆分合并数组"
problem_id: "3690"
slug: "split-and-merge-array-transformation"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/split-and-merge-array-transformation/"
generated: "2026-12-04"
---

# 3690. 拆分合并数组

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/split-and-merge-array-transformation/)

## 一、题意与约束

给你两个长度为 `n` 的整数数组 `nums1` 和 `nums2`。你可以对 `nums1` 执行任意次下述的 <strong>拆分合并操作</strong>：

- 选择一个子数组 `nums1[L..R]`。

- 移除该子数组，留下前缀 `nums1[0..L-1]`（如果 `L = 0` 则为空）和后缀 `nums1[R+1..n-1]`（如果 `R = n - 1` 则为空）。

- 将移除的子数组（按原顺序）重新插入到剩余数组的 <strong>任意</strong> 位置（即，在任意两个元素之间、最开始或最后面）。

返回将 `nums1` 转换为 `nums2` 所需的 <strong>最少</strong><strong>拆分合并操作</strong> 次数。

<strong>示例 1:</strong>

<strong>输入:</strong> nums1 = [3,1,2], nums2 = [1,2,3]

<strong>输出:</strong> 1

<strong>解释:</strong>

- 拆分出子数组 `[3]` (`L = 0`, `R = 0`)；剩余数组为 `[1,2]`。

- 将 `[3]` 插入到末尾；数组变为 `[1,2,3]`。

<strong>示例 2:</strong>

<strong>输入:</strong> nums1 = [1,1,2,3,4,5], nums2 = [5,4,3,2,1,1]

<strong>输出:</strong>3

<strong>解释:</strong>

- 移除下标 `0 - 2` 处的 `[1,1,2]`；剩余 `[3,4,5]`；将 `[1,1,2]` 插入到位置 `2`，得到 `[3,4,1,1,2,5]`。

- 移除下标 `1 - 3` 处的 `[4,1,1]`；剩余 `[3,2,5]`；将 `[4,1,1]` 插入到位置 `3`，得到 `[3,2,5,4,1,1]`。

- 移除下标 `0 - 1` 处的 `[3,2]`；剩余 `[5,4,1,1]`；将 `[3,2]` 插入到位置 `2`，得到 `[5,4,3,2,1,1]`。

<strong>提示:</strong>

- `2 <= n == nums1.length == nums2.length <= 6`

- `-10⁵<= nums1[i], nums2[i] <= 10⁵`

- `nums2` 是 `nums1` 的一个 <strong>排列</strong>。

## 二、思考过程

先抓住题目的对象与目标：**拆分合并数组**。它被标记为「基础算法」，难度为「中等」。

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
from typing import List
from collections import deque
class Solution:
    def minSplitMerge(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)
        target = tuple(nums2)
        start = tuple(nums1)
        if start == target:
            return 0
        def nbrs(a):
            out = []
            for L in range(n):
                for R in range(L, n):
                    seg = a[L:R + 1]
                    rest = a[:L] + a[R + 1:]
                    for pos in range(len(rest) + 1):
                        b = rest[:pos] + seg + rest[pos:]
                        if b != a:
                            out.append(b)
            return out
        seen = {start}
        q = deque([(start, 0)])
        while q:
            cur, d = q.popleft()
            for b in nbrs(cur):
                if b == target:
                    return d + 1
                if b not in seen:
                    seen.add(b)
                    q.append((b, d + 1))
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 12 行：`for L in range(n):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 9 行 `return 0`；第 20 行 `return out` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n²) 或更高（存在嵌套扫描）
- **空间**：O(n) 或 O(n²)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：拆分合并数组"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

