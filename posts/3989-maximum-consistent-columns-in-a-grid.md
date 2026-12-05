---
title: "3989. 网格中保持一致的最大列数"
problem_id: "3989"
slug: "maximum-consistent-columns-in-a-grid"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-consistent-columns-in-a-grid/"
generated: "2026-12-05"
---

# 3989. 网格中保持一致的最大列数

> **难度**：困难　**主题**：数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-consistent-columns-in-a-grid/)

## 一、题意与约束

给你一个大小为 `m x n` 的二维整数数组 `grid`，和一个整数 `limit`。

你可以从网格中移除零个或多个列，但必须至少保留一列。剩余列的 <strong>相对</strong> 顺序必须保持不变。

如果对于每一行 `i`，以及每一对相邻的剩余列 `a` 和 `b`（其中 `a < b`），都满足 `|grid[i][b] - grid[i][a]| <= limit`，则称该网格是 <strong>一致的</strong>。

返回网格成为 <strong>一致的</strong> 所能保留的 <strong>最大</strong> 列数。

<strong>示例 1：</strong>

<strong>输入：</strong> grid = [[-2,0,3]], limit = 2

<strong>输出：</strong> 2

<strong>解释：</strong>

- 移除列 2 并保留列 0 和列 1，得到 `|grid[0][1] − grid[0][0]| = |0 − (−2)| = 2 <= limit`。

- 因此，最多可以保留 2 列。

<strong>示例 2：</strong>

<strong>输入：</strong> grid = [[1,-1,1],[2,2,2]], limit = 1

<strong>输出：</strong> 2

<strong>解释：</strong>

- 移除列 1 并保留列 0 和列 2，得到

- `|grid[0][2] − grid[0][0]| = |1 − 1| = 0 <= limit` 且

- `|grid[1][2] − grid[1][0]| = |2 − 2| = 0 <= limit`。

- 因此，最多可以保留 2 列。

<strong>示例 3：</strong>

<strong>输入：</strong> grid = [[-5,5]], limit = 9

<strong>输出：</strong> 1

<strong>解释：</strong>

- 移除列 0 或列 1 之一，因为 `|grid[0][1] − grid[0][0]| = |5 − (−5)| = 10 > limit`。

- 因此，最多可以保留 1 列。

<strong>提示：</strong>

- `1 <= m == grid.length <= 250`

- `1 <= n == grid[i].length <= 250`

- `-10⁵<= grid[i][j] <= 10⁵`

- `0 <= limit <= 10⁵​​`

## 二、思考过程

先抓住题目的对象与目标：**网格中保持一致的最大列数**。它被标记为「数组、动态规划、矩阵」，难度为「困难」。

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
    def maxConsistentColumns(self, grid: List[List[int]], limit: int) -> int:
        m = len(grid)
        n = len(grid[0])
        rows_vals = grid
        dp = [1] * n
        best = 1
        for j in range(n):
            gj = [rows_vals[r][j] for r in range(m)]
            dj = 1
            for i in range(j):
                gi = [rows_vals[r][i] for r in range(m)]
                ok = True
                for r in range(m):
                    d = gj[r] - gi[r]
                    if d > limit or d < -limit:
                        ok = False
                        break
                if ok:
                    v = dp[i] + 1
                    if v > dj:
                        dj = v
            dp[j] = dj
            if dj > best:
                best = dj
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 9 行：`for j in range(n):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 27 行 `return best` |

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
    A["读题：网格中保持一致的最大列数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

