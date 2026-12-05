---
title: "3286. 穿越网格图的安全路径"
problem_id: "3286"
slug: "find-a-safe-walk-through-a-grid"
difficulty: "中等"
category: "图论"
tags: ["广度优先搜索", "图", "数组", "矩阵", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-a-safe-walk-through-a-grid/"
generated: "2026-12-05"
---

# 3286. 穿越网格图的安全路径

> **难度**：中等　**主题**：广度优先搜索 · 图 · 数组 · 矩阵 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-a-safe-walk-through-a-grid/)

## 一、题意与约束

给你一个 `m x n` 的二进制矩形 `grid` 和一个整数 `health` 表示你的健康值。

你开始于矩形的左上角 `(0, 0)` ，你的目标是矩形的右下角 `(m - 1, n - 1)` 。

你可以在矩形中往上下左右相邻格子移动，但前提是你的健康值始终是 <strong>正数</strong> 。

对于格子 `(i, j)` ，如果 `grid[i][j] = 1` ，那么这个格子视为 <strong>不安全</strong> 的，会使你的健康值减少 1 。

如果你可以到达最终的格子，请你返回 `true` ，否则返回 `false` 。

<strong>注意</strong> ，当你在最终格子的时候，你的健康值也必须为<strong>正数</strong> 。

<strong>示例 1：</strong>

<strong>输入：</strong>grid = [[0,1,0,0,0],[0,1,0,1,0],[0,0,0,1,0]], health = 1

<strong>输出：</strong>true

<strong>解释：</strong>

沿着下图中灰色格子走，可以安全到达最终的格子。

![题面示意图](https://assets.leetcode.com/uploads/2024/08/04/3868_examples_1drawio.png)

<strong>示例 2：</strong>

<strong>输入：</strong>grid = [[0,1,1,0,0,0],[1,0,1,0,0,0],[0,1,1,1,0,1],[0,0,1,0,1,0]], health = 3

<strong>输出：</strong>false

<strong>解释：</strong>

健康值最少为 4 才能安全到达最后的格子。

![题面示意图](https://assets.leetcode.com/uploads/2024/08/04/3868_examples_2drawio.png)

<strong>示例 3：</strong>

<strong>输入：</strong>grid = [[1,1,1],[1,0,1],[1,1,1]], health = 5

<strong>输出：</strong>true

<strong>解释：</strong>

沿着下图中灰色格子走，可以安全到达最终的格子。

![题面示意图](https://assets.leetcode.com/uploads/2024/08/04/3868_examples_3drawio.png)

任何不经过格子 `(1, 1)` 的路径都是不安全的，因为你的健康值到达最终格子时，都会小于等于 0 。

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m, n <= 50`

- `2 <= m * n`

- `1 <= health <= m + n`

- `grid[i][j]` 要么是 0 ，要么是 1 。

## 二、思考过程

先抓住题目的对象与目标：**穿越网格图的安全路径**。它被标记为「广度优先搜索、图、数组、矩阵」，难度为「中等」。

第一层思考：把元素间关系写成边，问题就从“枚举组合”转为“在图上传播信息”。先确认是有向/无向、带权/无权，再选择遍历、最短路或连通性工具。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **图论**。形式化建模如下：

图 $G=(V,E)$，边权 $w:E\to\mathbb{R}$。BFS 按层扩展，满足
$$dist[v]=dist[u]+1,\quad (u,v)\in E,$$
得到无权图最短路；带权非负边使用 Dijkstra 的松弛
$$dist[v]=\min(dist[v],dist[u]+w(u,v)).$$
连通分量则等价于顶点集上的等价关系。

![图论结构示意图](../assets/diagrams/graph.svg)

*图：图模型：顶点是对象，边是关系或代价。*

## 四、算法设计

1. 建图并确定边权
2. 选择 BFS/DFS/最短路
3. 维护距离或访问标记
4. 汇总连通块或目标点

## 五、代码实现

```python3
from typing import List
from collections import deque

class Solution:
    def findSafeWalk(self, grid: List[List[int]], health: int) -> bool:
        m, n = len(grid), len(grid[0])
        INF = 10 ** 9
        dist = [[INF] * n for _ in range(m)]
        dist[0][0] = grid[0][0]
        q = deque([(0, 0)])
        while q:
            x, y = q.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < m and 0 <= ny < n:
                    nd = dist[x][y] + grid[nx][ny]
                    if nd < dist[nx][ny]:
                        dist[nx][ny] = nd
                        if grid[nx][ny] == 0:
                            q.appendleft((nx, ny))
                        else:
                            q.append((nx, ny))
        return dist[m - 1][n - 1] < health

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`dist = [[INF] * n for _ in range(m)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；队列控制搜索顺序 |
| 返回 | 第 23 行 `return dist[m - 1][n - 1] < health` |

代码的骨架是“维护 图论 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

BFS 按距离分层，首次到达即最短；Dijkstra 每次取出当前最小未确定点，非负边保证其距离不再被改进。

## 八、复杂度分析

- **时间**：O(|V| + |E|)（BFS/DFS）或 O(|E| log |V|)（最短路）
- **空间**：O(|V| + |E|)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 重边与自环
- 节点编号 0/1 基准
- 非连通图

## 十、算法地图

```mermaid
flowchart LR
    A["读题：穿越网格图的安全路径"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

