---
title: "3605. 数组的最小稳定性因子"
problem_id: "3605"
slug: "minimum-stability-factor-of-array"
difficulty: "困难"
category: "二分查找"
tags: ["贪心", "线段树", "数组", "数学", "二分查找", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-stability-factor-of-array/"
generated: "2026-12-05"
---

# 3605. 数组的最小稳定性因子

> **难度**：困难　**主题**：贪心 · 线段树 · 数组 · 数学 · 二分查找 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-stability-factor-of-array/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `maxC`。

如果一个 <strong>子数组</strong>的所有元素的最大公因数（简称 HCF） <strong>大于或等于</strong> 2，则称该子数组是<strong>稳定的</strong>。

一个数组的 <strong>稳定性因子</strong>定义为其 <strong>最长</strong>稳定子数组的长度。

你 <strong>最多</strong> 可以修改数组中的 `maxC` 个元素为任意整数。

在最多 `maxC` 次修改后，返回数组的 <strong>最小</strong>可能稳定性因子。如果没有稳定的子数组，则返回 0。

<strong>注意:</strong>

- <strong>子数组</strong>是数组中连续的元素序列。

- 数组的 <strong>最大公因数（HCF）</strong>是能同时整除数组中所有元素的最大整数。

- 如果长度为 1 的 <strong>子数组</strong> 中唯一元素大于等于 2，那么它是稳定的，因为 `HCF([x]) = x`。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [3,5,10], maxC = 1

<strong>输出：</strong>1

<strong>解释：</strong>

- 稳定的子数组 `[5, 10]` 的 `HCF = 5`，其稳定性因子为 2。

- 由于 `maxC = 1`，一个最优策略是将 `nums[1]` 改为 `7`，得到 `nums = [3, 7, 10]`。

- 现在，没有长度大于 1 的子数组的 `HCF >= 2`。因此，最小可能稳定性因子是 1。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [2,6,8], maxC = 2

<strong>输出：</strong>1

<strong>解释：</strong>

- 子数组 `[2, 6, 8]` 的 `HCF = 2`，其稳定性因子为 3。

- 由于 `maxC = 2`，一个最优策略是将 `nums[1]` 改为 3，并将 `nums[2]` 改为 5，得到 `nums = [2, 3, 5]`。

- 现在，没有长度大于 1 的子数组的 `HCF >= 2`。因此，最小可能稳定性因子是 1。

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [2,4,9,6], maxC = 1

<strong>输出：</strong>2

<strong>解释：</strong>

- 稳定的子数组有：

- `[2, 4]` 的 `HCF = 2`，稳定性因子为 2。

- `[9, 6]` 的 `HCF = 3`，稳定性因子为 2。

- 由于 `maxC = 1`，由于存在两个独立的稳定子数组，稳定性因子 2 无法被进一步降低。因此，最小可能稳定性因子是 2。

<strong>提示:</strong>

- `1 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `0 <= maxC <= n`

## 二、思考过程

先抓住题目的对象与目标：**数组的最小稳定性因子**。它被标记为「贪心、线段树、数组、数学」，难度为「困难」。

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
from math import gcd

class Solution:
    def minStable(self, nums: List[int], maxC: int) -> int:
        n = len(nums)
        logs = [0] * (n + 1)
        for i in range(2, n + 1):
            logs[i] = logs[i // 2] + 1
        st = [nums[:]]
        k = 1
        while (1 << k) <= n:
            prev = st[-1]
            half = 1 << (k - 1)
            cur = [0] * (n - (1 << k) + 1)
            for i in range(len(cur)):
                cur[i] = gcd(prev[i], prev[i + half])
            st.append(cur)
            k += 1

        def query(l, r):
            j = logs[r - l + 1]
            return gcd(st[j][l], st[j][r - (1 << j) + 1])

        def can(lim):
            used = 0
            i = 0
            while i + lim < n:
                if query(i, i + lim) >= 2:
                    used += 1
                    if used > maxC:
                        return False
                    i += lim + 1
                else:
                    i += 1
            return True

        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if can(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 8 行：`for i in range(2, n + 1):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 23 行 `return gcd(st[j][l], st[j][r - (1 << j) + 1])`；第 32 行 `return False` |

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
    A["读题：数组的最小稳定性因子"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

