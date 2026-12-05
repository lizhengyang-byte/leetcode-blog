---
title: "3721. 最长平衡子数组 II"
problem_id: "3721"
slug: "longest-balanced-subarray-ii"
difficulty: "困难"
category: "二分查找"
tags: ["线段树", "数组", "哈希表", "分治", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-balanced-subarray-ii/"
generated: "2026-12-05"
---

# 3721. 最长平衡子数组 II

> **难度**：困难　**主题**：线段树 · 数组 · 哈希表 · 分治 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-balanced-subarray-ii/)

## 一、题意与约束

给你一个整数数组 `nums`。

如果子数组中 <strong>不同偶数</strong>的数量等于 <strong>不同奇数</strong>的数量，则称该 <strong>子数组</strong>是 <strong>平衡的</strong>。

返回 <strong>最长</strong>平衡子数组的长度。

<strong>子数组</strong>是数组中连续且<strong></strong><strong>非空</strong>的一段元素序列。

<strong>示例 1:</strong>

<strong>输入:</strong> nums = [2,5,4,3]

<strong>输出:</strong> 4

<strong>解释:</strong>

- 最长平衡子数组是 `[2, 5, 4, 3]`。

- 它有 2 个不同的偶数 `[2, 4]` 和 2 个不同的奇数 `[5, 3]`。因此，答案是 4 。

<strong>示例 2:</strong>

<strong>输入:</strong> nums = [3,2,2,5,4]

<strong>输出:</strong> 5

<strong>解释:</strong>

- 最长平衡子数组是 `[3, 2, 2, 5, 4]` 。

- 它有 2 个不同的偶数 `[2, 4]` 和 2 个不同的奇数 `[3, 5]`。因此，答案是 5。

<strong>示例 3:</strong>

<strong>输入:</strong> nums = [1,2,3,2]

<strong>输出:</strong> 3

<strong>解释:</strong>

- 最长平衡子数组是 `[2, 3, 2]`。

- 它有 1 个不同的偶数 `[2]` 和 1 个不同的奇数 `[3]`。因此，答案是 3。

<strong>提示:</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**最长平衡子数组 II**。它被标记为「线段树、数组、哈希表、分治」，难度为「困难」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
from typing import List

class Solution:
    def longestBalanced(self, nums: List[int]) -> int:
        N = len(nums)
        size = 4 * (N + 1) + 5
        mn = [0] * size
        mx = [0] * size
        lazy = [0] * size
        def apply(o, v):
            mn[o] += v; mx[o] += v; lazy[o] += v
        def push(o):
            if lazy[o]:
                v = lazy[o]
                apply(o * 2, v); apply(o * 2 + 1, v)
                lazy[o] = 0
        def update(o, l, r, ql, qr, v):
            if ql <= l and r <= qr:
                apply(o, v); return
            push(o)
            mid = (l + r) // 2
            if ql <= mid: update(o * 2, l, mid, ql, qr, v)
            if qr > mid: update(o * 2 + 1, mid + 1, r, ql, qr, v)
            mn[o] = min(mn[o * 2], mn[o * 2 + 1])
            mx[o] = max(mx[o * 2], mx[o * 2 + 1])
        def find_left(o, l, r, ql, qr, target):
            if qr < l or r < ql or mn[o] > target or mx[o] < target:
                return -1
            if l == r:
                return l
            push(o)
            mid = (l + r) // 2
            res = find_left(o * 2, l, mid, ql, qr, target)
            if res != -1:
                return res
            return find_left(o * 2 + 1, mid + 1, r, ql, qr, target)
        last = {}
        d = 0
        ans = 0
        for r, x in enumerate(nums):
            c = 1 if x % 2 == 0 else -1
            p = last.get(x)
            if p is not None:
                update(1, 0, N, p + 1, N, -c)
            else:
                d += c
            update(1, 0, N, r + 1, N, c)
            last[x] = r
            i = find_left(1, 0, N, 0, r, d)
            if i != -1:
                ans = max(ans, r + 1 - i)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 40 行：`for r, x in enumerate(nums):` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 19 行 `apply(o, v); return`；第 28 行 `return -1` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：最长平衡子数组 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

