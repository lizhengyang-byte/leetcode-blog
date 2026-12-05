---
title: "3742. 网格中得分最大的路径"
problem_id: "3742"
slug: "maximum-path-score-in-a-grid"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "动态规划", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-path-score-in-a-grid/"
generated: "2026-12-05"
---

# 3742. 网格中得分最大的路径

> **难度**：中等　**主题**：数组 · 动态规划 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-path-score-in-a-grid/)

## 一、题意与约束

给你一个 `m x n` 的网格 `grid`，其中每个单元格包含以下值之一：`0`、`1` 或 `2`。另给你一个整数 `k`。

你从左上角 `(0, 0)` 出发，目标是到达右下角 `(m - 1, n - 1)`，只能向 <strong>右</strong>或 <strong>下</strong>移动。

每个单元格根据其值对路径有以下贡献：

- 值为 `0` 的单元格：分数增加 `0`，花费 `0`。

- 值为 `1` 的单元格：分数增加 `1`，花费 `1`。

- 值为 `2` 的单元格：分数增加 `2`，花费 `1`。

返回在总花费不超过 `k` 的情况下可以获得的 <strong>最大分数</strong>，如果不存在有效路径，则返回 `-1`。

<strong>注意：</strong> 如果到达最后一个单元格时总花费超过 `k`，则该路径无效。

<strong>示例 1：</strong>

<strong>输入：</strong> grid = [[0, 1],[2, 0]], k = 1

<strong>输出：</strong> 2

<strong>解释：</strong>

最佳路径为：

| 单元格 | grid[i][j] | 当前分数 | 累计分数 | 当前花费 | 累计花费 |
| --- | --- | --- | --- | --- | --- |
| (0, 0) | 0 | 0 | 0 | 0 | 0 |
| (1, 0) | 2 | 2 | 2 | 1 | 1 |
| (1, 1) | 0 | 0 | 2 | 0 | 1 |

因此，可获得的最大分数为 2。

<strong>示例 2：</strong>

<strong>输入：</strong> grid = [[0, 1],[1, 2]], k = 1

<strong>输出：</strong> -1

<strong>解释：</strong>

不存在在总花费不超过 `k` 的情况下到达单元格 `(1, 1)` 的路径，因此答案是 -1。

<strong>提示：</strong>

- `1 <= m, n <= 200`

- `0 <= k <= 10³`

- `<sup>​​​​​​​</sup>grid[0][0] == 0`

- `0 <= grid[i][j] <= 2`

## 二、思考过程

先抓住题目的对象与目标：**网格中得分最大的路径**。它被标记为「数组、动态规划、矩阵」，难度为「中等」。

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
    def maxPathScore(self, grid: List[List[int]], k: int) -> int:
        m = len(grid)
        n = len(grid[0])
        NEG = -10**18

        def cell(v):
            return (0 if v == 0 else 1, v)

        prev = [[NEG] * (k + 1) for _ in range(n)]
        cc, sc = cell(grid[0][0])
        if cc <= k:
            prev[0][cc] = sc
        for i in range(m):
            cur = [[NEG] * (k + 1) for _ in range(n)]
            for j in range(n):
                if i == 0 and j == 0:
                    cur[0] = prev[0][:]
                    continue
                v = grid[i][j]
                cc, sc = cell(v)
                best = cur[j]
                cands = []
                if i > 0:
                    cands.append(prev[j])
                if j > 0:
                    cands.append(cur[j - 1])
                for src in cands:
                    for c0 in range(k + 1 - cc):
                        if src[c0] != NEG:
                            c = c0 + cc
                            val = src[c0] + sc
                            if val > best[c]:
                                best[c] = val
            prev = cur
        ans = max(prev[n - 1])
        return ans if ans >= 0 else -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 12 行：`prev = [[NEG] * (k + 1) for _ in range(n)]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return (0 if v == 0 else 1, v)`；第 39 行 `return ans if ans >= 0 else -1` |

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
    A["读题：网格中得分最大的路径"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

