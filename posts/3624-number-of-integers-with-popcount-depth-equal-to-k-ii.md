---
title: "3624. 位计数深度为 K 的整数数目 II"
problem_id: "3624"
slug: "number-of-integers-with-popcount-depth-equal-to-k-ii"
difficulty: "困难"
category: "二分查找"
tags: ["树状数组", "线段树", "数组", "分治"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-integers-with-popcount-depth-equal-to-k-ii/"
generated: "2026-12-05"
---

# 3624. 位计数深度为 K 的整数数目 II

> **难度**：困难　**主题**：树状数组 · 线段树 · 数组 · 分治　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-integers-with-popcount-depth-equal-to-k-ii/)

## 一、题意与约束

给你一个整数数组 `nums`。

对于任意正整数 `x`，定义以下序列：

- `p<sub>0</sub>= x`

- `p<sub>i+1</sub>= popcount(p<sub>i</sub>)`，对于所有 `i >= 0`，其中 `popcount(y)` 表示整数 `y` 的二进制表示中 1 的个数。

这个序列最终会收敛到值 1。

<strong>popcount-depth</strong>（位计数深度）定义为满足 `p<sub>d</sub>= 1` 的最小整数 `d >= 0`。

例如，当 `x = 7`（二进制表示为 `"111"`）时，该序列为：`7 → 3 → 2 → 1`，因此 7 的 popcount-depth 为 3。

此外，给定一个二维整数数组 `queries`，其中每个 `queries[i]` 可以是以下两种类型之一：

- `[1, l, r, k]` - <strong>计算</strong>在区间 `[l, r]` 中，满足 `nums[j]` 的 <strong>popcount-depth</strong> 等于 `k` 的索引 `j` 的数量。

- `[2, idx, val]` - <strong>将</strong> `nums[idx]` 更新为 `val`。

返回一个整数数组 `answer`，其中 `answer[i]` 表示第 `i` 个类型为 `[1, l, r, k]` 的查询的结果。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [2,4], queries = [[1,0,1,1],[2,1,1],[1,0,1,0]]

<strong>输出：</strong> [2,1]

<strong>解释：</strong>

| i | queries[i] | nums | binary( nums ) | popcount- depth | [l, r] | k | 有效 nums[j] | 更新后的 nums | 答案 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | [1,0,1,1] | [2,4] | [10, 100] | [1, 1] | [0, 1] | 1 | [0, 1] | — | 2 |
| 1 | [2,1,1] | [2,4] | [10, 100] | [1, 1] | — | — | — | [2,1] | — |
| 2 | [1,0,1,0] | [2,1] | [10, 1] | [1, 0] | [0, 1] | 0 | [1] | — | 1 |

因此，最终 `answer` 为 `[2, 1]`。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [3,5,6], queries = [[1,0,2,2],[2,1,4],[1,1,2,1],[1,0,1,0]]

<strong>输出：</strong>[3,1,0]

<strong>解释：</strong>

| i | queries[i] | nums | binary( nums ) | popcount- depth | [l, r] | k | 有效 nums[j] | 更新后的 nums | 答案 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | [1,0,2,2] | [3, 5, 6] | [11, 101, 110] | [2, 2, 2] | [0, 2] | 2 | [0, 1, 2] | — | 3 |
| 1 | [2,1,4] | [3, 5, 6] | [11, 101, 110] | [2, 2, 2] | — | — | — | [3, 4, 6] | — |
| 2 | [1,1,2,1] | [3, 4, 6] | [11, 100, 110] | [2, 1, 2] | [1, 2] | 1 | [1] | — | 1 |
| 3 | [1,0,1,0] | [3, 4, 6] | [11, 100, 110] | [2, 1, 2] | [0, 1] | 0 | [] | — | 0 |

因此，最终 `answer` 为 `[3, 1, 0]` 。

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [1,2], queries = [[1,0,1,1],[2,0,3],[1,0,0,1],[1,0,0,2]]

<strong>输出：</strong>[1,0,1]

<strong>解释：</strong>

| i | queries[i] | nums | binary( nums ) | popcount- depth | [l, r] | k | 有效 nums[j] | 更新后的 nums | 答案 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | [1,0,1,1] | [1, 2] | [1, 10] | [0, 1] | [0, 1] | 1 | [1] | — | 1 |
| 1 | [2,0,3] | [1, 2] | [1, 10] | [0, 1] | — | — | — | [3, 2] | |
| 2 | [1,0,0,1] | [3, 2] | [11, 10] | [2, 1] | [0, 0] | 1 | [] | — | 0 |
| 3 | [1,0,0,2] | [3, 2] | [11, 10] | [2, 1] | [0, 0] | 2 | [0] | — | 1 |

因此，最终 `answer` 为 `[1, 0, 1]` 。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10¹⁵`

- `1 <= queries.length <= 10⁵`

- `queries[i].length == 3` 或 `4`

- `queries[i] == [1, l, r, k]` 或

- `queries[i] == [2, idx, val]`

- `0 <= l <= r <= n - 1`

- `0 <= k <= 5`

- `0 <= idx <= n - 1`

- `1 <= val <= 10¹⁵`

## 二、思考过程

先抓住题目的对象与目标：**位计数深度为 K 的整数数目 II**。它被标记为「树状数组、线段树、数组、分治」，难度为「困难」。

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
    def popcountDepth(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        def dep(x):
            d = 0
            while x != 1:
                x = x.bit_count()
                d += 1
            return d
        K = 6
        bits = [[0] * (n + 1) for _ in range(K)]
        def add(b, i, v):
            i += 1
            tr = bits[b]
            while i <= n:
                tr[i] += v
                i += i & -i
        def pre(b, i):
            tr = bits[b]
            s = 0
            while i > 0:
                s += tr[i]
                i -= i & -i
            return s
        for i, x in enumerate(nums):
            add(dep(x), i, 1)
        ans = []
        for q in queries:
            if q[0] == 1:
                _, l, r, k = q
                if k >= K:
                    ans.append(0)
                else:
                    ans.append(pre(k, r + 1) - pre(k, l))
            else:
                _, idx, val = q
                old = dep(nums[idx])
                new = dep(val)
                nums[idx] = val
                if old != new:
                    add(old, idx, -1)
                    add(new, idx, 1)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 8 行：`while x != 1:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return d`；第 26 行 `return s` |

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
    A["读题：位计数深度为 K 的整数数目 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

