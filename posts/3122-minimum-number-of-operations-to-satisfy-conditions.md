---
title: "3122. 使矩阵满足条件的最少操作次数"
problem_id: "3122"
slug: "minimum-number-of-operations-to-satisfy-conditions"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-number-of-operations-to-satisfy-conditions/"
generated: "2026-12-05"
---

# 3122. 使矩阵满足条件的最少操作次数

> **难度**：中等　**主题**：数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-number-of-operations-to-satisfy-conditions/)

## 一、题意与约束

给你一个大小为 `m x n` 的二维矩形 `grid` 。每次 <strong>操作</strong> 中，你可以将 <strong>任一</strong> 格子的值修改为 <strong>任意</strong> 非负整数。完成所有操作后，你需要确保每个格子 `grid[i][j]` 的值满足：

- 如果下面相邻格子存在的话，它们的值相等，也就是 `grid[i][j] == grid[i + 1][j]`（如果存在）。

- 如果右边相邻格子存在的话，它们的值不相等，也就是 `grid[i][j] != grid[i][j + 1]`（如果存在）。

请你返回需要的 <strong>最少</strong> 操作数目。

<strong>示例 1：</strong>

<strong>输入：</strong>grid = [[1,0,2],[1,0,2]]

<strong>输出：</strong>0

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/04/15/examplechanged.png)

</strong>

矩阵中所有格子已经满足要求。

<strong>示例 2：</strong>

<strong>输入：</strong>grid = [[1,1,1],[0,0,0]]

<strong>输出：</strong>3

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/03/27/example21.png)

</strong>

将矩阵变成 `[[1,0,1],[1,0,1]]` ，它满足所有要求，需要 3 次操作：

- 将 `grid[1][0]` 变为 1 。

- 将 `grid[0][1]` 变为 0 。

- 将 `grid[1][2]` 变为 1 。

<strong>示例 3：</strong>

<strong>输入：</strong>grid = [[1],[2],[3]]

<strong>输出：</strong>2

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/03/31/changed.png)

这个矩阵只有一列，我们可以通过 2 次操作将所有格子里的值变为 1 。

<strong>提示：</strong>

- `1 <= n, m <= 1000`

- `0 <= grid[i][j] <= 9`

## 二、思考过程

先抓住题目的对象与目标：**使矩阵满足条件的最少操作次数**。它被标记为「数组、动态规划、矩阵」，难度为「中等」。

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
from collections import Counter
from typing import List


class Solution:
    def minimumOperations(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        cols = []
        for j in range(n):
            cnt = Counter(grid[i][j] for i in range(m))
            cols.append([m - cnt.get(d, 0) for d in range(10)])
        dp = cols[0][:]
        for j in range(1, n):
            ndp = [10 ** 9] * 10
            for d in range(10):
                best = 10 ** 9
                for p in range(10):
                    if p != d:
                        best = min(best, dp[p])
                ndp[d] = cols[j][d] + best
            dp = ndp
        return min(dp)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 10 行：`for j in range(n):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 23 行 `return min(dp)` |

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
    A["读题：使矩阵满足条件的最少操作次数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

