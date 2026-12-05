---
title: "3882. 网格图中最小异或路径"
problem_id: "3882"
slug: "minimum-xor-path-in-a-grid"
difficulty: "中等"
category: "动态规划"
tags: ["位运算", "数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-xor-path-in-a-grid/"
generated: "2026-12-05"
---

# 3882. 网格图中最小异或路径

> **难度**：中等　**主题**：位运算 · 数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-xor-path-in-a-grid/)

## 一、题意与约束

给你一个大小为 `m * n` 的二维整数数组 `grid`。

你从 <strong>左上角</strong> 的单元格 `(0, 0)` 出发，想要到达 <strong>右下角</strong> 的单元格 `(m - 1, n - 1)`。

在每一步中，你 <strong>可以</strong> <strong>向右或向下</strong> 移动。

路径的 <strong>代价</strong> 定义为该路径上所有单元格（<strong>包括</strong> 起点和终点）的值的 <strong>按位异或</strong>。

返回从 `(0, 0)` 到 `(m - 1, n - 1)` 的所有有效路径中 <strong>最小</strong> 的可能异或值。

<strong>示例 1：</strong>

<strong>输入：</strong> grid = [[1,2],[3,4]]

<strong>输出：</strong> 6

<strong>解释：</strong>

有两条有效路径：

- `(0, 0) → (0, 1) → (1, 1)`，异或值为：`1 XOR 2 XOR 4 = 7`

- `(0, 0) → (1, 0) → (1, 1)`，异或值为：`1 XOR 3 XOR 4 = 6`

所有有效路径中的最小异或值为 6。

<strong>示例 2：</strong>

<strong>输入：</strong> grid = [[6,7],[5,8]]

<strong>输出：</strong> 9

<strong>解释：</strong>

有两条有效路径：

- `(0, 0) → (0, 1) → (1, 1)`，异或值为：`6 XOR 7 XOR 8 = 9`

- `(0, 0) → (1, 0) → (1, 1)`，异或值为：`6 XOR 5 XOR 8 = 11`

所有有效路径中的最小异或值为 9。

<strong>示例 3：</strong>

<strong>输入：</strong> grid = [[2,7,5]]

<strong>输出：</strong> 0

<strong>解释：</strong>

只有一条有效路径：

- `(0, 0) → (0, 1) → (0, 2)`，异或值为：`2 XOR 7 XOR 5 = 0`

这条路径的异或值为 0，这是可能达到的最小值。

<strong>提示：</strong>

- `1 <= m == grid.length <= 1000`

- `1 <= n == grid[i].length <= 1000`

- `m * n <= 1000`

- `0 <= grid[i][j] <= 1023​`

## 二、思考过程

先抓住题目的对象与目标：**网格图中最小异或路径**。它被标记为「位运算、数组、动态规划、矩阵」，难度为「中等」。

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
    def minCost(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [[set() for _ in range(n)] for _ in range(m)]
        dp[0][0].add(grid[0][0])
        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue
                s = set()
                if i:
                    s |= {x ^ grid[i][j] for x in dp[i - 1][j]}
                if j:
                    s |= {x ^ grid[i][j] for x in dp[i][j - 1]}
                dp[i][j] = s
        return min(dp[m - 1][n - 1])

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`dp = [[set() for _ in range(n)] for _ in range(m)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 18 行 `return min(dp[m - 1][n - 1])` |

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
    A["读题：网格图中最小异或路径"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

