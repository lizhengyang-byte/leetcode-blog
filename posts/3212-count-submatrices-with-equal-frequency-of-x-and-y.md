---
title: "3212. 统计 X 和 Y 频数相等的子矩阵数量"
problem_id: "3212"
slug: "count-submatrices-with-equal-frequency-of-x-and-y"
difficulty: "中等"
category: "矩阵与网格"
tags: ["数组", "矩阵", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-submatrices-with-equal-frequency-of-x-and-y/"
generated: "2026-12-05"
---

# 3212. 统计 X 和 Y 频数相等的子矩阵数量

> **难度**：中等　**主题**：数组 · 矩阵 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-submatrices-with-equal-frequency-of-x-and-y/)

## 一、题意与约束

给你一个二维字符矩阵 `grid`，其中 `grid[i][j]` 可能是 `'X'`、`'Y'` 或 `'.'`，返回满足以下条件的子矩阵数量：

- 包含 `grid[0][0]`

- `'X'` 和 `'Y'` 的频数相等。

- 至少包含一个 `'X'`。

<strong>示例 1：</strong>

<strong>输入：</strong> grid = [["X","Y","."],["Y",".","."]]

<strong>输出：</strong> 3

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/07/examplems.png)

</strong>

<strong>示例 2：</strong>

<strong>输入：</strong> grid = [["X","X"],["X","Y"]]

<strong>输出：</strong> 0

<strong>解释：</strong>

不存在满足 `'X'` 和 `'Y'` 频数相等的子矩阵。

<strong>示例 3：</strong>

<strong>输入：</strong> grid = [[".","."],[".","."]]

<strong>输出：</strong> 0

<strong>解释：</strong>

不存在满足至少包含一个 `'X'` 的子矩阵。

<strong>提示：</strong>

- `1 <= grid.length, grid[i].length <= 1000`

- `grid[i][j]` 可能是 `'X'`、`'Y'` 或 `'.'`.

## 二、思考过程

先抓住题目的对象与目标：**统计 X 和 Y 频数相等的子矩阵数量**。它被标记为「数组、矩阵、前缀和」，难度为「中等」。

第一层思考：网格是隐式图：每个格子是顶点，上下左右是边。方向数组把邻居枚举标准化，访问标记防止重复。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **矩阵与网格**。形式化建模如下：

网格 $G$ 的顶点为 $(i,j)$，边连接四邻域：
$$(i,j)\sim(i\pm1,j),\quad(i,j)\sim(i,j\pm1).$$
对每个格子做常数次转移，总代价 $O(mn)$；方向数组把邻居枚举写成统一形式。

![矩阵与网格结构示意图](../assets/diagrams/matrix.svg)

*图：网格是隐式图，方向数组枚举四邻。*

## 四、算法设计

1. 定义方向数组
2. 遍历每个格子
3. 向合法邻居转移
4. 汇总目标格

## 五、代码实现

```python3
from typing import List

class Solution:
    def numberOfSubmatrices(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        px = [[0] * (n + 1) for _ in range(m + 1)]
        py = [[0] * (n + 1) for _ in range(m + 1)]
        ans = 0
        for i in range(m):
            for j in range(n):
                px[i + 1][j + 1] = px[i + 1][j] + px[i][j + 1] - px[i][j] + (grid[i][j] == 'X')
                py[i + 1][j + 1] = py[i + 1][j] + py[i][j + 1] - py[i][j] + (grid[i][j] == 'Y')
                x, y = px[i + 1][j + 1], py[i + 1][j + 1]
                if x == y and x > 0:
                    ans += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`px = [[0] * (n + 1) for _ in range(m + 1)]` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `return ans` |

代码的骨架是“维护 矩阵与网格 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个格子只由邻居转移一次，访问标记保证不重复；按拓扑顺序（行优先或 BFS 层）递推不漏状态。

## 八、复杂度分析

- **时间**：O(mn)（每个格子常数次访问）
- **空间**：O(mn) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 边界越界
- 起点/终点是否为障碍
- 重复访问

## 十、算法地图

```mermaid
flowchart LR
    A["读题：统计 X 和 Y 频数相等的子矩阵数量"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

