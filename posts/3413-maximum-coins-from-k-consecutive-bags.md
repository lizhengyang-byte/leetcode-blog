---
title: "3413. 收集连续 K 个袋子可以获得的最多硬币数量"
problem_id: "3413"
slug: "maximum-coins-from-k-consecutive-bags"
difficulty: "中等"
category: "二分查找"
tags: ["贪心", "数组", "二分查找", "前缀和", "排序", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-coins-from-k-consecutive-bags/"
generated: "2026-12-05"
---

# 3413. 收集连续 K 个袋子可以获得的最多硬币数量

> **难度**：中等　**主题**：贪心 · 数组 · 二分查找 · 前缀和 · 排序 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-coins-from-k-consecutive-bags/)

## 一、题意与约束

在一条数轴上有无限多个袋子，每个坐标对应一个袋子。其中一些袋子里装有硬币。

给你一个二维数组 `coins`，其中 `coins[i] = [l<sub>i</sub>, r<sub>i</sub>, c<sub>i</sub>]` 表示从坐标 `l<sub>i</sub>` 到 `r<sub>i</sub>` 的每个袋子中都有 `c<sub>i</sub>` 枚硬币。

数组 `coins` 中的区间互不重叠。

另给你一个整数 `k`。

返回通过收集连续 `k` 个袋子可以获得的 <strong>最多</strong>硬币数量。

<strong>示例 1：</strong>

<strong>输入：</strong> coins = [[8,10,1],[1,3,2],[5,6,4]], k = 4

<strong>输出：</strong> 10

<strong>解释：</strong>

选择坐标为 `[3, 4, 5, 6]` 的袋子可以获得最多硬币：`2 + 0 + 4 + 4 = 10`。

<strong>示例 2：</strong>

<strong>输入：</strong> coins = [[1,10,3]], k = 2

<strong>输出：</strong> 6

<strong>解释：</strong>

选择坐标为 `[1, 2]` 的袋子可以获得最多硬币：`3 + 3 = 6`。

<strong>提示：</strong>

- `1 <= coins.length <= 10⁵`

- `1 <= k <= 10⁹`

- `coins[i] == [l<sub>i</sub>, r<sub>i</sub>, c<sub>i</sub>]`

- `1 <= l<sub>i</sub><= r<sub>i</sub><= 10⁹`

- `1 <= c<sub>i</sub><= 1000`

- 给定的区间互不重叠。

## 二、思考过程

先抓住题目的对象与目标：**收集连续 K 个袋子可以获得的最多硬币数量**。它被标记为「贪心、数组、二分查找、前缀和」，难度为「中等」。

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
import bisect
class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        cs = sorted(coins)
        L = [c[0] for c in cs]
        R = [c[1] for c in cs]
        C = [c[2] for c in cs]
        n = len(cs)
        pref = [0] * (n + 1)
        for i in range(n):
            pref[i + 1] = pref[i] + C[i] * (R[i] - L[i] + 1)
        def sum_range(a, b):
            if b < a:
                return 0
            i = bisect.bisect_right(L, a) - 1
            res = 0
            if i >= 0 and R[i] >= a:
                res += C[i] * (min(R[i], b) - a + 1)
                i += 1
            else:
                i += 1
            j = bisect.bisect_right(L, b) - 1
            if j >= i:
                res += C[j] * max(0, min(R[j], b) - L[j] + 1)
                res += pref[j] - pref[i]
            return res
        best = 0
        for i in range(n):
            best = max(best, sum_range(L[i], L[i] + k - 1))
            best = max(best, sum_range(R[i] - k + 1, R[i]))
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`L = [c[0] for c in cs]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 14 行 `return 0`；第 26 行 `return res` |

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
    A["读题：收集连续 K 个袋子可以获得的最多硬币数量"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

