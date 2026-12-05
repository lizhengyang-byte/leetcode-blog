---
title: "3603. 交替方向的最小路径代价 II"
problem_id: "3603"
slug: "minimum-cost-path-with-alternating-directions-ii"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-path-with-alternating-directions-ii/"
generated: "2026-12-05"
---

# 3603. 交替方向的最小路径代价 II

> **难度**：中等　**主题**：数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-path-with-alternating-directions-ii/)

## 一、题意与约束

给你两个整数 `m` 和 `n`，分别表示网格的行数和列数。

进入单元格 `(i, j)` 的成本定义为 `(i + 1) * (j + 1)`。

另外给你一个二维整数数组 `waitCost`，其中 `waitCost[i][j]` 定义了在该单元格 <strong>等待</strong>的成本。

路径始终从第 1 步进入单元格 `(0, 0)` 并支付入场花费开始。

每一步，你都遵循交替模式：

- 在 <strong>奇数秒</strong>，你必须向 <strong>右</strong>或向 <strong>下</strong>移动到 <strong>相邻</strong>的单元格，并支付其进入成本。

- 在 <strong>偶数秒</strong>，你必须原地 <strong>等待</strong><strong>恰好</strong> 1 秒并在 1 秒期间支付 `waitCost[i][j]`。

返回到达 `(m - 1, n - 1)` 所需的 <strong>最小</strong>总成本。

<strong>示例 1：</strong>

<strong>输入：</strong>m = 1, n = 2, waitCost = [[1,2]]

<strong>输出：</strong>3

<strong>解释：</strong>

最佳路径为：

- 从第 1 秒开始在单元格 `(0, 0)`，进入成本为 `(0 + 1) * (0 + 1) = 1`。

- <strong>第 1 秒</strong>：向右移动到单元格 `(0, 1)`，进入成本为 `(0 + 1) * (1 + 1) = 2`。

因此，总成本为 `1 + 2 = 3`。

<strong>示例 2：</strong>

<strong>输入：</strong>m = 2, n = 2, waitCost = [[3,5],[2,4]]

<strong>输出：</strong>9

<strong>解释：</strong>

最佳路径为：

- 从第 1 秒开始在单元格 `(0, 0)`，进入成本为 `(0 + 1) * (0 + 1) = 1`。

- <strong>第 1 秒</strong>：向下移动到单元格 `(1, 0)`，进入成本为 `(1 + 1) * (0 + 1) = 2`。

- <strong>第 2 秒</strong>：在单元格 `(1, 0)` 等待，支付 `waitCost[1][0] = 2`。

- <strong>第 3 秒</strong>：向右移动到单元格 `(1, 1)`，进入成本为 `(1 + 1) * (1 + 1) = 4`。

因此，总成本为 `1 + 2 + 2 + 4 = 9`。

<strong>示例 3：</strong>

<strong>输入：</strong>m = 2, n = 3, waitCost = [[6,1,4],[3,2,5]]

<strong>输出：</strong>16

<strong>解释：</strong>

最佳路径为：

- 从第 1 秒开始在单元格 `(0, 0)`，进入成本为 `(0 + 1) * (0 + 1) = 1`。

- <strong>第 1 秒</strong>：向右移动到单元格 `(0, 1)`，进入成本为 `(0 + 1) * (1 + 1) = 2`。

- <strong>第 2 秒</strong>：在单元格 `(0, 1)` 等待，支付 `waitCost[0][1] = 1`。

- <strong>第 3 秒</strong>：向下移动到单元格 `(1, 1)`，进入成本为 `(1 + 1) * (1 + 1) = 4`。

- <strong>第 4 秒</strong>：在单元格 `(1, 1)` 等待，支付 `waitCost[1][1] = 2`。

- <strong>第 5 秒</strong>：向右移动到单元格 `(1, 2)`，进入成本为 `(1 + 1) * (2 + 1) = 6`。

因此，总成本为 `1 + 2 + 1 + 4 + 2 + 6 = 16`。

<strong>提示：</strong>

- `1 <= m, n <= 10⁵`

- `2 <= m * n <= 10⁵`

- `waitCost.length == m`

- `waitCost[0].length == n`

- `0 <= waitCost[i][j] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**交替方向的最小路径代价 II**。它被标记为「数组、动态规划、矩阵」，难度为「中等」。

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
    def minCost(self, m: int, n: int, waitCost: List[List[int]]) -> int:
        INF = 10**18
        dp = [[INF] * n for _ in range(m)]
        dp[0][0] = 1
        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue
                best = INF
                if i > 0:
                    best = min(best, dp[i - 1][j])
                if j > 0:
                    best = min(best, dp[i][j - 1])
                entry = (i + 1) * (j + 1)
                w = 0 if (i == m - 1 and j == n - 1) else waitCost[i][j]
                dp[i][j] = best + entry + w
        return dp[m - 1][n - 1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`dp = [[INF] * n for _ in range(m)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 20 行 `return dp[m - 1][n - 1]` |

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
    A["读题：交替方向的最小路径代价 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

