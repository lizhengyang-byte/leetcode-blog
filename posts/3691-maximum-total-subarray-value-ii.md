---
title: "3691. 最大子数组总值 II"
problem_id: "3691"
slug: "maximum-total-subarray-value-ii"
difficulty: "困难"
category: "树与递归"
tags: ["贪心", "线段树", "数组", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-total-subarray-value-ii/"
generated: "2026-12-05"
---

# 3691. 最大子数组总值 II

> **难度**：困难　**主题**：贪心 · 线段树 · 数组 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-total-subarray-value-ii/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `k`。

你必须从 `nums` 中选择 <strong>恰好</strong> `k` 个 <strong>不同</strong> 的 子数组 `nums[l..r]`。子数组可以重叠，但同一个子数组（相同的 `l` 和 `r`）<strong>不能</strong> 被选择超过一次。

子数组 `nums[l..r]` 的 <strong>值</strong> 定义为：`max(nums[l..r]) - min(nums[l..r])`。

<strong>总值</strong> 是所有被选子数组的 <strong>值</strong> 之和。

返回你能实现的 <strong>最大</strong> 可能总值。

<strong>子数组</strong> 是数组中连续的 <strong>非空</strong> 元素序列。

<strong>示例 1:</strong>

<strong>输入:</strong> nums = [1,3,2], k = 2

<strong>输出:</strong> 4

<strong>解释:</strong>

一种最优的方法是：

- 选择 `nums[0..1] = [1, 3]`。最大值为 3，最小值为 1，得到的值为 `3 - 1 = 2`。

- 选择 `nums[0..2] = [1, 3, 2]`。最大值仍为 3，最小值仍为 1，所以值也是 `3 - 1 = 2`。

将它们相加得到 `2 + 2 = 4`。

<strong>示例 2:</strong>

<strong>输入:</strong> nums = [4,2,5,1], k = 3

<strong>输出:</strong> 12

<strong>解释:</strong>

一种最优的方法是：

- 选择 `nums[0..3] = [4, 2, 5, 1]`。最大值为 5，最小值为 1，得到的值为 `5 - 1 = 4`。

- 选择 `nums[1..3] = [2, 5, 1]`。最大值为 5，最小值为 1，所以值也是 `4`。

- 选择 `nums[2..3] = [5, 1]`。最大值为 5，最小值为 1，所以值同样是 `4`。

将它们相加得到 `4 + 4 + 4 = 12`。

<strong>提示:</strong>

- `1 <= n == nums.length <= 5 * 10⁴`

- `0 <= nums[i] <= 10⁹`

- `1 <= k <= min(10⁵, n * (n + 1) / 2)`

## 二、思考过程

先抓住题目的对象与目标：**最大子数组总值 II**。它被标记为「贪心、线段树、数组、堆」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3
from typing import List
import heapq

class Solution:
    def maxTotalValue(self, nums: List[int], k: int) -> int:
        n = len(nums)
        LOG = n.bit_length()
        mx = [nums[:]]
        mn = [nums[:]]
        for j in range(1, LOG):
            half = 1 << (j - 1)
            pmx = mx[-1]; pmn = mn[-1]
            amx = [0] * (n - (1 << j) + 1)
            amn = [0] * (n - (1 << j) + 1)
            for i in range(len(amx)):
                a = pmx[i]; b = pmx[i + half]
                amx[i] = a if a > b else b
                a = pmn[i]; b = pmn[i + half]
                amn[i] = a if a < b else b
            mx.append(amx); mn.append(amn)
        lg = [0] * (n + 1)
        for i in range(2, n + 1):
            lg[i] = lg[i >> 1] + 1
        def qmax(l, r):
            j = lg[r - l + 1]
            a = mx[j][l]; b = mx[j][r - (1 << j) + 1]
            return a if a > b else b
        def qmin(l, r):
            j = lg[r - l + 1]
            a = mn[j][l]; b = mn[j][r - (1 << j) + 1]
            return a if a < b else b
        heap = []
        for l in range(n):
            v = qmax(l, n - 1) - qmin(l, n - 1)
            heap.append((-v, l, n - 1))
        heapq.heapify(heap)
        ans = 0
        for _ in range(k):
            nv, l, r = heapq.heappop(heap)
            ans -= nv
            if r > l:
                r -= 1
                v = qmax(l, r) - qmin(l, r)
                heapq.heappush(heap, (-v, l, r))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 10 行：`for j in range(1, LOG):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 27 行 `return a if a > b else b`；第 31 行 `return a if a < b else b` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：最大子数组总值 II"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

