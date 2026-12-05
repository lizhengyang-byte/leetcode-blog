---
title: "3197. 包含所有 1 的最小矩形面积 II"
problem_id: "3197"
slug: "find-the-minimum-area-to-cover-all-ones-ii"
difficulty: "困难"
category: "回溯与搜索"
tags: ["数组", "枚举", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-minimum-area-to-cover-all-ones-ii/"
generated: "2026-12-05"
---

# 3197. 包含所有 1 的最小矩形面积 II

> **难度**：困难　**主题**：数组 · 枚举 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-minimum-area-to-cover-all-ones-ii/)

## 一、题意与约束

给你一个二维 <strong>二进制</strong>数组 `grid`。你需要找到 3 个<strong>不重叠</strong>、面积 <strong>非零</strong> 、边在水平方向和竖直方向上的矩形，并且满足 `grid` 中所有的 1 都在这些矩形的内部。

返回这些矩形面积之和的<strong>最小</strong>可能值。

<strong>注意</strong>，这些矩形可以相接。

<strong>示例 1：</strong>

<strong>输入：</strong> grid = [[1,0,1],[1,1,1]]

<strong>输出：</strong> 5

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/05/14/example0rect21.png)

- 位于 `(0, 0)` 和 `(1, 0)` 的 1 被一个面积为 2 的矩形覆盖。

- 位于 `(0, 2)` 和 `(1, 2)` 的 1 被一个面积为 2 的矩形覆盖。

- 位于 `(1, 1)` 的 1 被一个面积为 1 的矩形覆盖。

<strong>示例 2：</strong>

<strong>输入：</strong> grid = [[1,0,1,0],[0,1,0,1]]

<strong>输出：</strong> 5

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/05/14/example1rect2.png)

- 位于 `(0, 0)` 和 `(0, 2)` 的 1 被一个面积为 3 的矩形覆盖。

- 位于 `(1, 1)` 的 1 被一个面积为 1 的矩形覆盖。

- 位于 `(1, 3)` 的 1 被一个面积为 1 的矩形覆盖。

<strong>提示：</strong>

- `1 <= grid.length, grid[i].length <= 30`

- `grid[i][j]` 是 0 或 1。

- 输入保证 `grid` 中至少有三个 1 。

## 二、思考过程

先抓住题目的对象与目标：**包含所有 1 的最小矩形面积 II**。它被标记为「数组、枚举、矩阵」，难度为「困难」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3
from typing import List

class Solution:
    def minimumSum(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        INF = 10**9

        def area(r1, r2, c1, c2):
            if r1 > r2 or c1 > c2:
                return 0
            mnr, mxr, mnc, mxc = n, -1, m, -1
            for i in range(r1, r2 + 1):
                row = grid[i]
                for j in range(c1, c2 + 1):
                    if row[j]:
                        if i < mnr: mnr = i
                        if i > mxr: mxr = i
                        if j < mnc: mnc = j
                        if j > mxc: mxc = j
            if mxr < 0:
                return 0
            return (mxr - mnr + 1) * (mxc - mnc + 1)

        ans = INF
        # two horizontal cuts
        for r1 in range(n - 2):
            for r2 in range(r1 + 1, n - 1):
                ans = min(ans, area(0, r1, 0, m - 1) + area(r1 + 1, r2, 0, m - 1) + area(r2 + 1, n - 1, 0, m - 1))
        # two vertical cuts
        for c1 in range(m - 2):
            for c2 in range(c1 + 1, m - 1):
                ans = min(ans, area(0, n - 1, 0, c1) + area(0, n - 1, c1 + 1, c2) + area(0, n - 1, c2 + 1, m - 1))
        # full-width strip + split remaining
        for r in range(n - 1):
            for c in range(m - 1):
                ans = min(ans, area(0, r, 0, m - 1) + area(r + 1, n - 1, 0, c) + area(r + 1, n - 1, c + 1, m - 1))
                ans = min(ans, area(r + 1, n - 1, 0, m - 1) + area(0, r, 0, c) + area(0, r, c + 1, m - 1))
        # full-height strip + split remaining
        for c in range(m - 1):
            for r in range(n - 1):
                ans = min(ans, area(0, n - 1, 0, c) + area(0, r, c + 1, m - 1) + area(r + 1, n - 1, c + 1, m - 1))
                ans = min(ans, area(0, n - 1, c + 1, m - 1) + area(0, r, 0, c) + area(r + 1, n - 1, 0, c))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 12 行：`for i in range(r1, r2 + 1):` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return 0`；第 21 行 `return 0` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：包含所有 1 的最小矩形面积 II"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

