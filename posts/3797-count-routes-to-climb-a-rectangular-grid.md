---
title: "3797. 统计在矩形格子里移动的路径数目"
problem_id: "3797"
slug: "count-routes-to-climb-a-rectangular-grid"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划", "矩阵", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-routes-to-climb-a-rectangular-grid/"
generated: "2026-12-05"
---

# 3797. 统计在矩形格子里移动的路径数目

> **难度**：困难　**主题**：数组 · 动态规划 · 矩阵 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-routes-to-climb-a-rectangular-grid/)

## 一、题意与约束

给你一个大小为 `n` 的字符串数组 `grid`，其中每个字符串 `grid[i]` 的长度为 `m`。字符 `grid[i][j]` 是以下符号之一：

- `'.'`：该单元格可用。

- `'#'`：该单元格被阻塞。

你想计算攀爬 `grid` 的不同路径数量。每条路径必须从最后一行（第 `n - 1` 行）的任何一个格子开始，并在第一行（第 0 行）结束。

但是，路径受到以下限制：

- 你只能从一个可用单元格移动到 <strong>另一个</strong> 可用单元格。

- 每次移动的 <strong>欧几里得距离至多</strong> 为 `d`，其中 `d` 是给定的整数参数。两个单元格 `(r1, c1)` 和 `(r2, c2)` 之间的欧几里得距离为 `sqrt((r1 - r2)²+ (c1 - c2)²)`。

- 每次移动要么留在同一行，要么移动到正上方的一行（从第 `r` 行到第 `r - 1` 行）。

- 你不能连续两次移动都留在同一行。如果你在一次移动中留在同一行（且该移动不是最后一次移动），你的下一次移动必须进入上一行。

返回一个整数，表示此类路径的数量。由于答案可能很大，请将其对 `10⁹+ 7` <strong>取余</strong>后返回。

<strong>示例 1:</strong>

<strong>输入:</strong> grid = ["..","#."], d = 1

<strong>输出:</strong> 2

<strong>解释:</strong>

我们按顺序标记路径中访问的单元格，从 1 开始。两条路径分别是：

```
.2
#1 
```

```
32
#1 
```

我们可以从单元格 (1, 1) 移动到单元格 (0, 1)，因为欧几里得距离为 `sqrt((1 - 0)²+ (1 - 1)²) = sqrt(1) <= d`。

但是，我们不能从单元格 (1, 1) 移动到单元格 (0, 0)，因为欧几里得距离为 `sqrt((1 - 0)²+ (1 - 0)²) = sqrt(2) > d`。

<strong>示例 2:</strong>

<strong>输入:</strong> grid = ["..","#."], d = 2

<strong>输出:</strong> 4

<strong>解释:</strong>

示例 1 中的两条路径也符合条件。另外两条路径是：

```
2.
#1 
```

```
23
#1 
```

注意，我们可以从 (1, 1) 移动到 (0, 0)，因为欧几里得距离 `sqrt(2) <= d`。

<strong>示例 3:</strong>

<strong>输入:</strong> grid = ["#"], d = 750

<strong>输出:</strong> 0

<strong>解释:</strong>

我们无法选择任何单元格作为起始单元格。因此，不存在路径。

<strong>示例 4:</strong>

<strong>输入:</strong> grid = [".."], d = 1

<strong>输出:</strong> 4

<strong>解释:</strong>

可能的路径为：

```
.1 
```

```
1. 
```

```
12 
```

```
21 
```

<strong>提示:</strong>

- `1 <= n == grid.length <= 750`

- `1 <= m == grid[i].length <= 750`

- `grid[i][j]` 为 `'.'` 或 `'#'`。

- `1 <= d <= 750`

## 二、思考过程

先抓住题目的对象与目标：**统计在矩形格子里移动的路径数目**。它被标记为「数组、动态规划、矩阵、前缀和」，难度为「困难」。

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
    def numberOfRoutes(self, grid: List[str], d: int) -> int:
        MOD = 10**9 + 7
        n, m = len(grid), len(grid[0])
        hmax = int((d * d - 1) ** 0.5) if d >= 1 else 0
        while (hmax + 1) ** 2 + 1 <= d * d:
            hmax += 1
        while hmax ** 2 + 1 > d * d:
            hmax -= 1

        base = [0] * m
        for j in range(m):
            if grid[n - 1][j] == '.':
                base[j] = 1

        def horiz(arr, lim):
            out = [0] * m
            pre = [0] * (m + 1)
            for j in range(m):
                pre[j + 1] = (pre[j] + arr[j]) % MOD
            for j in range(m):
                l = j - lim
                if l < 0:
                    l = 0
                r = j + lim
                if r >= m:
                    r = m - 1
                out[j] = (pre[r + 1] - pre[l] - arr[j]) % MOD
            return out

        side = horiz(base, d)
        for j in range(m):
            if grid[n - 1][j] == '#':
                side[j] = 0

        for i in range(n - 2, -1, -1):
            below = [(base[j] + side[j]) % MOD for j in range(m)]
            pre = [0] * (m + 1)
            for j in range(m):
                pre[j + 1] = (pre[j] + below[j]) % MOD
            nb = [0] * m
            for j in range(m):
                if grid[i][j] == '#':
                    continue
                l = j - hmax
                if l < 0:
                    l = 0
                r = j + hmax
                if r >= m:
                    r = m - 1
                if l <= r:
                    nb[j] = (pre[r + 1] - pre[l]) % MOD
            ns = horiz(nb, d)
            for j in range(m):
                if grid[i][j] == '#':
                    ns[j] = 0
            base, side = nb, ns

        return (sum(base) + sum(side)) % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 8 行：`while (hmax + 1) ** 2 + 1 <= d * d:` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 31 行 `return out`；第 61 行 `return (sum(base) + sum(side)) % MOD` |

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
    A["读题：统计在矩形格子里移动的路径数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

