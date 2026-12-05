---
title: "2132. 用邮票贴满网格图"
problem_id: "2132"
slug: "stamping-the-grid"
difficulty: "困难"
category: "矩阵与网格"
tags: ["贪心", "数组", "矩阵", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/stamping-the-grid/"
generated: "2026-12-05"
---

# 2132. 用邮票贴满网格图

> **难度**：困难　**主题**：贪心 · 数组 · 矩阵 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/stamping-the-grid/)

## 一、题意与约束

给你一个 `m x n` 的二进制矩阵 `grid` ，每个格子要么为 `0` （空）要么为 `1` （被占据）。

给你邮票的尺寸为 `stampHeight x stampWidth` 。我们想将邮票贴进二进制矩阵中，且满足以下 <strong>限制</strong> 和 <strong>要求</strong> ：

- 覆盖所有 <strong>空</strong> 格子。

- 不覆盖任何 <strong>被占据</strong>的格子。

- 我们可以放入任意数目的邮票。

- 邮票可以相互有 <strong>重叠</strong> 部分。

- 邮票不允许 <strong>旋转</strong> 。

- 邮票必须完全在矩阵 <strong>内</strong> 。

如果在满足上述要求的前提下，可以放入邮票，请返回 `true` ，否则返回<em></em>`false` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/11/03/ex1.png)

```
输入：grid = [[1,0,0,0],[1,0,0,0],[1,0,0,0],[1,0,0,0],[1,0,0,0]], stampHeight = 4, stampWidth = 3
输出：true
解释：我们放入两个有重叠部分的邮票（图中标号为 1 和 2），它们能覆盖所有与空格子。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/11/03/ex2.png)

```
输入：grid = [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]], stampHeight = 2, stampWidth = 2 
输出：false 
解释：没办法放入邮票覆盖所有的空格子，且邮票不超出网格图以外。
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[r].length`

- `1 <= m, n <= 10⁵`

- `1 <= m * n <= 2 * 10⁵`

- `grid[r][c]` 要么是 `0` ，要么是 `1` 。

- `1 <= stampHeight, stampWidth <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**用邮票贴满网格图**。它被标记为「贪心、数组、矩阵、前缀和」，难度为「困难」。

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
    def possibleToStamp(self, grid: List[List[int]], stampHeight: int, stampWidth: int) -> bool:
        m, n = len(grid), len(grid[0])
        H, W = stampHeight, stampWidth
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            for j in range(n):
                pref[i + 1][j + 1] = pref[i + 1][j] + pref[i][j + 1] - pref[i][j] + grid[i][j]

        def blocked(r1, c1, r2, c2):
            return pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1]

        diff = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m - H + 1):
            for j in range(n - W + 1):
                if blocked(i, j, i + H - 1, j + W - 1) == 0:
                    diff[i][j] += 1
                    diff[i + H][j] -= 1
                    diff[i][j + W] -= 1
                    diff[i + H][j + W] += 1

        for i in range(m):
            for j in range(n):
                if i > 0:
                    diff[i][j] += diff[i - 1][j]
                if j > 0:
                    diff[i][j] += diff[i][j - 1]
                if i > 0 and j > 0:
                    diff[i][j] -= diff[i - 1][j - 1]
                if grid[i][j] == 0 and diff[i][j] == 0:
                    return False
        return True

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 8 行：`pref = [[0] * (n + 1) for _ in range(m + 1)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 14 行 `return pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1`；第 34 行 `return False` |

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
    A["读题：用邮票贴满网格图"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **矩阵与网格** 的迁移训练。深读要把网格写成图：点集 $V$ 是格子，边集 $E$ 是相邻关系。BFS 的最短步数来自边权为 1；若有权重，需换 Dijkstra。方向数组的顺序不影响正确性，但会影响常数与调试可读性。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
