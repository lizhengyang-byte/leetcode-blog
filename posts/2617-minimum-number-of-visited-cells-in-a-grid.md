---
title: "2617. 网格图中最少访问的格子数"
problem_id: "2617"
slug: "minimum-number-of-visited-cells-in-a-grid"
difficulty: "困难"
category: "动态规划"
tags: ["栈", "广度优先搜索", "并查集", "数组", "动态规划", "矩阵", "单调栈", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-number-of-visited-cells-in-a-grid/"
generated: "2026-12-05"
---

# 2617. 网格图中最少访问的格子数

> **难度**：困难　**主题**：栈 · 广度优先搜索 · 并查集 · 数组 · 动态规划 · 矩阵 · 单调栈 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-number-of-visited-cells-in-a-grid/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的 `m x n` 整数矩阵 `grid` 。你一开始的位置在 <strong>左上角</strong> 格子 `(0, 0)` 。

当你在格子 `(i, j)` 的时候，你可以移动到以下格子之一：

- 满足 `j < k <= grid[i][j] + j` 的格子 `(i, k)` （向右移动），或者

- 满足 `i < k <= grid[i][j] + i` 的格子 `(k, j)` （向下移动）。

请你返回到达 <strong>右下角</strong> 格子 `(m - 1, n - 1)` 需要经过的最少移动格子数，如果无法到达右下角格子，请你返回 `-1` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/01/25/ex1.png)

```
输入：grid = [[3,4,2,1],[4,2,3,1],[2,1,0,0],[2,4,0,0]]
输出：4
解释：上图展示了到达右下角格子经过的 4 个格子。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/01/25/ex2.png)

```
输入：grid = [[3,4,2,1],[4,2,1,1],[2,1,1,0],[3,4,1,0]]
输出：3
解释：上图展示了到达右下角格子经过的 3 个格子。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/01/26/ex3.png)

```
输入：grid = [[2,1,0],[1,0,0]]
输出：-1
解释：无法到达右下角格子。
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m, n <= 10⁵`

- `1 <= m * n <= 10⁵`

- `0 <= grid[i][j] < m * n`

- `grid[m - 1][n - 1] == 0`

## 二、思考过程

先抓住题目的对象与目标：**网格图中最少访问的格子数**。它被标记为「栈、广度优先搜索、并查集、数组」，难度为「困难」。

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

class Solution:
    def minimumVisitedCells(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        pr = [list(range(n + 1)) for _ in range(m)]
        pc = [list(range(m + 1)) for _ in range(n)]

        def find(par, x):
            root = x
            while par[root] != root:
                root = par[root]
            while par[x] != root:
                par[x], x = root, par[x]
            return root

        INF = -1
        dist = [[-1] * n for _ in range(m)]
        dist[0][0] = 1
        # remove (0,0)
        pr[0][0] = 1
        pc[0][0] = 1
        q = [(0, 0)]
        for i, j in q:
            d = dist[i][j]
            g = grid[i][j]
            if g == 0:
                continue
            # row i, columns in (j, min(n-1, j+g)]
            hi = j + g
            if hi >= n:
                hi = n - 1
            par = pr[i]
            x = find(par, j + 1)
            while x <= hi:
                if dist[i][x] == -1:
                    dist[i][x] = d + 1
                    q.append((i, x))
                    pc[x][i] = i + 1 if i + 1 <= m else m
                    if pc[x][i] != i + 1:
                        pass
                par[x] = x + 1
                x = find(par, x + 1)
            # column j, rows in (i, min(m-1, i+g)]
            hi2 = i + g
            if hi2 >= m:
                hi2 = m - 1
            par2 = pc[j]
            y = find(par2, i + 1)
            while y <= hi2:
                if dist[y][j] == -1:
                    dist[y][j] = d + 1
                    q.append((y, j))
                    pr[y][j] = j + 1
                par2[y] = y + 1
                y = find(par2, y + 1)
        return dist[m - 1][n - 1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 5 行：`pr = [list(range(n + 1)) for _ in range(m)]` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 14 行 `return root`；第 56 行 `return dist[m - 1][n - 1]` |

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
    A["读题：网格图中最少访问的格子数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

