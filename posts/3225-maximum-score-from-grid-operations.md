---
title: "3225. 网格图操作后的最大分数"
problem_id: "3225"
slug: "maximum-score-from-grid-operations"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划", "矩阵", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-score-from-grid-operations/"
generated: "2026-12-05"
---

# 3225. 网格图操作后的最大分数

> **难度**：困难　**主题**：数组 · 动态规划 · 矩阵 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-score-from-grid-operations/)

## 一、题意与约束

给你一个大小为 `n x n` 的二维矩阵 `grid` ，一开始所有格子都是白色的。一次操作中，你可以选择任意下标为 `(i, j)` 的格子，并将第 `j` 列中从最上面到第 `i` 行所有格子改成黑色。

如果格子 `(i, j)` 为白色，且左边或者右边的格子至少一个格子为黑色，那么我们将 `grid[i][j]` 加到最后网格图的总分中去。

请你返回执行任意次操作以后，最终网格图的 <strong>最大</strong> 总分数。

<strong>示例 1：</strong>

<strong>输入：</strong>grid = [[0,0,0,0,0],[0,0,3,0,0],[0,1,0,0,0],[5,0,0,3,0],[0,0,0,0,2]]

<strong>输出：</strong>11

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/05/11/one.png)

第一次操作中，我们将第 1 列中，最上面的格子到第 3 行的格子染成黑色。第二次操作中，我们将第 4 列中，最上面的格子到最后一行的格子染成黑色。最后网格图总分为 `grid[3][0] + grid[1][2] + grid[3][3]` 等于 11 。

<strong>示例 2：</strong>

<strong>输入：</strong>grid = [[10,9,0,0,15],[7,1,0,8,0],[5,20,0,11,0],[0,0,0,1,2],[8,12,1,10,3]]

<strong>输出：</strong>94

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/05/11/two-1.png)

我们对第 1 ，2 ，3 列分别从上往下染黑色到第 1 ，4， 0 行。最后网格图总分为 `grid[0][0] + grid[1][0] + grid[2][1] + grid[4][1] + grid[1][3] + grid[2][3] + grid[3][3] + grid[4][3] + grid[0][4]` 等于 94 。

<strong>提示：</strong>

- `1 <= n == grid.length <= 100`

- `n == grid[i].length`

- `0 <= grid[i][j] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**网格图操作后的最大分数**。它被标记为「数组、动态规划、矩阵、前缀和」，难度为「困难」。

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
    def maximumScore(self, grid: list[list[int]]) -> int:
        n = len(grid)
        prefix = [[0] * (n + 1) for _ in range(n)]
        for j in range(n):
            p = prefix[j]
            for i in range(n):
                p[i + 1] = p[i] + grid[i][j]
        prevPick = [0] * (n + 1)
        prevSkip = [0] * (n + 1)
        for j in range(1, n):
            currPick = [0] * (n + 1)
            currSkip = [0] * (n + 1)
            pj = prefix[j]
            pjm = prefix[j - 1]
            pp = prevPick
            ps = prevSkip
            for curr in range(n + 1):
                cp = 0
                cs = 0
                for prev in range(n + 1):
                    if curr > prev:
                        score = pjm[curr] - pjm[prev]
                        t = ps[prev] + score
                        if t > cp: cp = t
                        if t > cs: cs = t
                    else:
                        score = pj[prev] - pj[curr]
                        t = pp[prev] + score
                        if t > cp: cp = t
                        if pp[prev] > cs: cs = pp[prev]
                currPick[curr] = cp
                currSkip[curr] = cs
            prevPick = currPick
            prevSkip = currSkip
        return max(prevPick)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 4 行：`prefix = [[0] * (n + 1) for _ in range(n)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 36 行 `return max(prevPick)` |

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
    A["读题：网格图操作后的最大分数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

