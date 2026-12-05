---
title: "3218. 切蛋糕的最小总开销 I"
problem_id: "3218"
slug: "minimum-cost-for-cutting-cake-i"
difficulty: "中等"
category: "动态规划"
tags: ["贪心", "数组", "双指针", "动态规划", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-for-cutting-cake-i/"
generated: "2026-12-05"
---

# 3218. 切蛋糕的最小总开销 I

> **难度**：中等　**主题**：贪心 · 数组 · 双指针 · 动态规划 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-for-cutting-cake-i/)

## 一、题意与约束

有一个 `m x n` 大小的矩形蛋糕，需要切成 `1 x 1` 的小块。

给你整数 `m` ，`n` 和两个数组：

- `horizontalCut` 的大小为 `m - 1` ，其中 `horizontalCut[i]` 表示沿着水平线 `i` 切蛋糕的开销。

- `verticalCut` 的大小为 `n - 1` ，其中 `verticalCut[j]` 表示沿着垂直线 `j` 切蛋糕的开销。

一次操作中，你可以选择任意不是 `1 x 1` 大小的矩形蛋糕并执行以下操作之一：

- 沿着水平线 `i` 切开蛋糕，开销为 `horizontalCut[i]` 。

- 沿着垂直线 `j` 切开蛋糕，开销为 `verticalCut[j]` 。

每次操作后，这块蛋糕都被切成两个独立的小蛋糕。

每次操作的开销都为最开始对应切割线的开销，并且不会改变。

请你返回将蛋糕全部切成 `1 x 1` 的蛋糕块的 <strong>最小</strong> 总开销。

<strong>示例 1：</strong>

<strong>输入：</strong>m = 3, n = 2, horizontalCut = [1,3], verticalCut = [5]

<strong>输出：</strong>13

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/04/ezgifcom-animated-gif-maker-1.gif)

- 沿着垂直线 0 切开蛋糕，开销为 5 。

- 沿着水平线 0 切开 `3 x 1` 的蛋糕块，开销为 1 。

- 沿着水平线 0 切开 `3 x 1` 的蛋糕块，开销为 1 。

- 沿着水平线 1 切开 `2 x 1` 的蛋糕块，开销为 3 。

- 沿着水平线 1 切开 `2 x 1` 的蛋糕块，开销为 3 。

总开销为 `5 + 1 + 1 + 3 + 3 = 13` 。

<strong>示例 2：</strong>

<strong>输入：</strong>m = 2, n = 2, horizontalCut = [7], verticalCut = [4]

<strong>输出：</strong>15

<strong>解释：</strong>

- 沿着水平线 0 切开蛋糕，开销为 7 。

- 沿着垂直线 0 切开 `1 x 2` 的蛋糕块，开销为 4 。

- 沿着垂直线 0 切开 `1 x 2` 的蛋糕块，开销为 4 。

总开销为 `7 + 4 + 4 = 15` 。

<strong>提示：</strong>

- `1 <= m, n <= 20`

- `horizontalCut.length == m - 1`

- `verticalCut.length == n - 1`

- `1 <= horizontalCut[i], verticalCut[i] <= 10³`

## 二、思考过程

先抓住题目的对象与目标：**切蛋糕的最小总开销 I**。它被标记为「贪心、数组、双指针、动态规划」，难度为「中等」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
from typing import List

class Solution:
    def minimumCost(self, m: int, n: int, horizontalCut: List[int], verticalCut: List[int]) -> int:
        h = sorted(horizontalCut, reverse=True)
        v = sorted(verticalCut, reverse=True)
        i = j = 0
        hc = vc = 1
        ans = 0
        while i < len(h) and j < len(v):
            if h[i] >= v[j]:
                ans += h[i] * vc
                hc += 1
                i += 1
            else:
                ans += v[j] * hc
                vc += 1
                j += 1
        while i < len(h):
            ans += h[i] * vc
            i += 1
        while j < len(v):
            ans += v[j] * hc
            j += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 10 行：`while i < len(h) and j < len(v):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 25 行 `return ans` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：切蛋糕的最小总开销 I"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

