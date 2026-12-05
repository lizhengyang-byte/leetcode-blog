---
title: "3418. 机器人可以获得的最大金币数"
problem_id: "3418"
slug: "maximum-amount-of-money-robot-can-earn"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-amount-of-money-robot-can-earn/"
generated: "2026-12-05"
---

# 3418. 机器人可以获得的最大金币数

> **难度**：中等　**主题**：数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-amount-of-money-robot-can-earn/)

## 一、题意与约束

给你一个 `m x n` 的网格。一个机器人从网格的左上角 `(0, 0)` 出发，目标是到达网格的右下角 `(m - 1, n - 1)`。在任意时刻，机器人只能向右或向下移动。

网格中的每个单元格包含一个值 `coins[i][j]`：

- 如果 `coins[i][j] >= 0`，机器人可以获得该单元格的金币。

- 如果 `coins[i][j] < 0`，机器人会遇到一个强盗，强盗会抢走该单元格数值的 <strong>绝对值</strong> 的金币。

机器人有一项特殊能力，可以在行程中 <strong>最多感化</strong>2个单元格的强盗，从而防止这些单元格的金币被抢走。

<strong>注意：</strong>机器人的总金币数可以是负数。

返回机器人在路径上可以获得的 <strong>最大金币数</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> coins = [[0,1,-1],[1,-2,3],[2,-3,4]]

<strong>输出：</strong> 8

<strong>解释：</strong>

一个获得最多金币的最优路径如下：

- 从 `(0, 0)` 出发，初始金币为 `0`（总金币 = `0`）。

- 移动到 `(0, 1)`，获得 `1` 枚金币（总金币 = `0 + 1 = 1`）。

- 移动到 `(1, 1)`，遇到强盗抢走 `2` 枚金币。机器人在此处使用一次感化能力，避免被抢（总金币 = `1`）。

- 移动到 `(1, 2)`，获得 `3` 枚金币（总金币 = `1 + 3 = 4`）。

- 移动到 `(2, 2)`，获得 `4` 枚金币（总金币 = `4 + 4 = 8`）。

<strong>示例 2：</strong>

<strong>输入：</strong> coins = [[10,10,10],[10,10,10]]

<strong>输出：</strong> 40

<strong>解释：</strong>

一个获得最多金币的最优路径如下：

- 从 `(0, 0)` 出发，初始金币为 `10`（总金币 = `10`）。

- 移动到 `(0, 1)`，获得 `10` 枚金币（总金币 = `10 + 10 = 20`）。

- 移动到 `(0, 2)`，再获得 `10` 枚金币（总金币 = `20 + 10 = 30`）。

- 移动到 `(1, 2)`，获得 `10` 枚金币（总金币 = `30 + 10 = 40`）。

<strong>提示：</strong>

- `m == coins.length`

- `n == coins[i].length`

- `1 <= m, n <= 500`

- `-1000 <= coins[i][j] <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**机器人可以获得的最大金币数**。它被标记为「数组、动态规划、矩阵」，难度为「中等」。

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
    def maximumAmount(self, coins: List[List[int]]) -> int:
        m = len(coins)
        n = len(coins[0])
        NEG = -10**18
        dp = [[[NEG] * 3 for _ in range(n)] for _ in range(m)]
        v = coins[0][0]
        if v >= 0:
            dp[0][0][0] = v
        else:
            dp[0][0][0] = v
            dp[0][0][1] = 0
        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue
                v = coins[i][j]
                for k in range(3):
                    best = NEG
                    for pi, pj in ((i - 1, j), (i, j - 1)):
                        if pi >= 0 and pj >= 0:
                            if dp[pi][pj][k] > best:
                                best = dp[pi][pj][k]
                            if v < 0 and k > 0 and dp[pi][pj][k - 1] > best:
                                best = dp[pi][pj][k - 1]
                    if best == NEG:
                        continue
                    if v >= 0:
                        dp[i][j][k] = best + v
                    else:
                        take = best + v
                        skip = None
                        if k >= 1:
                            skip = dp[i][j][k - 1] if dp[i][j][k - 1] > NEG else None
                        if k >= 1:
                            prev_best = NEG
                            for pi, pj in ((i - 1, j), (i, j - 1)):
                                if pi >= 0 and pj >= 0 and dp[pi][pj][k - 1] > prev_best:
                                    prev_best = dp[pi][pj][k - 1]
                            dp[i][j][k] = max(take, prev_best)
                        else:
                            dp[i][j][k] = take
        return max(dp[m - 1][n - 1])

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 6 行：`dp = [[[NEG] * 3 for _ in range(n)] for _ in range(m)]` |
| 分支 | 14 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 43 行 `return max(dp[m - 1][n - 1])` |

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
    A["读题：机器人可以获得的最大金币数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

