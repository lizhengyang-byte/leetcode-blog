---
title: "2435. 矩阵中和能被 K 整除的路径"
problem_id: "2435"
slug: "paths-in-matrix-whose-sum-is-divisible-by-k"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/paths-in-matrix-whose-sum-is-divisible-by-k/"
generated: "2026-12-05"
---

# 2435. 矩阵中和能被 K 整除的路径

> **难度**：困难　**主题**：数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/paths-in-matrix-whose-sum-is-divisible-by-k/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的 `m x n` 整数矩阵 `grid` 和一个整数 `k` 。你从起点 `(0, 0)` 出发，每一步只能往 <strong>下</strong> 或者往 <strong>右</strong> ，你想要到达终点 `(m - 1, n - 1)` 。

请你返回路径和能被 `k` 整除的路径数目，由于答案可能很大，返回答案对 `10⁹+ 7` <strong>取余</strong> 的结果。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/08/13/image-20220813183124-1.png)

```
输入：grid = [[5,2,4],[3,0,5],[0,7,2]], k = 3
输出：2
解释：有两条路径满足路径上元素的和能被 k 整除。
第一条路径为上图中用红色标注的路径，和为 5 + 2 + 4 + 5 + 2 = 18 ，能被 3 整除。
第二条路径为上图中用蓝色标注的路径，和为 5 + 3 + 0 + 5 + 2 = 15 ，能被 3 整除。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/08/17/image-20220817112930-3.png)

```
输入：grid = [[0,0]], k = 5
输出：1
解释：红色标注的路径和为 0 + 0 = 0 ，能被 5 整除。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/08/12/image-20220812224605-3.png)

```
输入：grid = [[7,3,4,9],[2,3,6,2],[2,3,7,0]], k = 1
输出：10
解释：每个数字都能被 1 整除，所以每一条路径的和都能被 k 整除。
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m, n <= 5 * 10⁴`

- `1 <= m * n <= 5 * 10⁴`

- `0 <= grid[i][j] <= 100`

- `1 <= k <= 50`

## 二、思考过程

先抓住题目的对象与目标：**矩阵中和能被 K 整除的路径**。它被标记为「数组、动态规划、矩阵」，难度为「困难」。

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
    def numberOfPaths(self, grid: list[list[int]], k: int) -> int:
        MOD = 10 ** 9 + 7
        m = len(grid)
        n = len(grid[0])
        dp = [[0] * k for _ in range(n)]
        dp[0][grid[0][0] % k] = 1
        for j in range(1, n):
            r = grid[0][j] % k
            for t in range(k):
                if dp[j - 1][t]:
                    dp[j][(t + r) % k] = (dp[j][(t + r) % k] + dp[j - 1][t]) % MOD
        for i in range(1, m):
            r = grid[i][0] % k
            nd = [[0] * k for _ in range(n)]
            for t in range(k):
                if dp[0][t]:
                    nd[0][(t + r) % k] = dp[0][t]
            for j in range(1, n):
                r = grid[i][j] % k
                up = dp[j]
                left = nd[j - 1]
                row = nd[j]
                for t in range(k):
                    v = up[t] + left[t]
                    if v:
                        row[(t + r) % k] = (row[(t + r) % k] + v) % MOD
            dp = nd
        return dp[n - 1][0] % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 7 行：`dp = [[0] * k for _ in range(n)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 30 行 `return dp[n - 1][0] % MOD` |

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
    A["读题：矩阵中和能被 K 整除的路径"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

