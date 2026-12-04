---
title: "2812. 找出最安全路径"
problem_id: "2812"
slug: "find-the-safest-path-in-a-grid"
difficulty: "中等"
category: "图论"
tags: ["广度优先搜索", "并查集", "数组", "二分查找", "矩阵", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-safest-path-in-a-grid/"
generated: "2026-12-04"
---

# 2812. 找出最安全路径

> **难度**：中等　**主题**：广度优先搜索 · 并查集 · 数组 · 二分查找 · 矩阵 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-safest-path-in-a-grid/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始、大小为 `n x n` 的二维矩阵 `grid` ，其中 `(r, c)` 表示：

- 如果 `grid[r][c] = 1` ，则表示一个存在小偷的单元格

- 如果 `grid[r][c] = 0` ，则表示一个空单元格

你最开始位于单元格 `(0, 0)` 。在一步移动中，你可以移动到矩阵中的任一相邻单元格，包括存在小偷的单元格。

矩阵中路径的 <strong>安全系数</strong> 定义为：从路径中任一单元格到矩阵中任一小偷所在单元格的 <strong>最小</strong> 曼哈顿距离。

返回所有通向单元格<em></em>`(n - 1, n - 1)` 的路径中的 <strong>最大安全系数</strong> 。

单元格 `(r, c)` 的某个 <strong>相邻</strong> 单元格，是指在矩阵中存在的 `(r, c + 1)`、`(r, c - 1)`、`(r + 1, c)` 和 `(r - 1, c)` 之一。

两个单元格 `(a, b)` 和 `(x, y)` 之间的 <strong>曼哈顿距离</strong> 等于 `| a - x | + | b - y |` ，其中 `|val|` 表示 `val` 的绝对值。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/07/02/example1.png)

```
输入：grid = [[1,0,0],[0,0,0],[0,0,1]]
输出：0
解释：从 (0, 0) 到 (n - 1, n - 1) 的每条路径都经过存在小偷的单元格 (0, 0) 和 (n - 1, n - 1) 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/07/02/example2.png)

```
输入：grid = [[0,0,1],[0,0,0],[0,0,0]]
输出：2
解释：
上图所示路径的安全系数为 2：
- 该路径上距离小偷所在单元格（0，2）最近的单元格是（0，0）。它们之间的曼哈顿距离为 | 0 - 0 | + | 0 - 2 | = 2 。
可以证明，不存在安全系数更高的其他路径。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/07/02/example3.png)

```
输入：grid = [[0,0,0,1],[0,0,0,0],[0,0,0,0],[1,0,0,0]]
输出：2
解释：
上图所示路径的安全系数为 2：
- 该路径上距离小偷所在单元格（0，3）最近的单元格是（1，2）。它们之间的曼哈顿距离为 | 0 - 1 | + | 3 - 2 | = 2 。
- 该路径上距离小偷所在单元格（3，0）最近的单元格是（3，2）。它们之间的曼哈顿距离为 | 3 - 3 | + | 0 - 2 | = 2 。
可以证明，不存在安全系数更高的其他路径。
```

<strong>提示：</strong>

- `1 <= grid.length == n <= 400`

- `grid[i].length == n`

- `grid[i][j]` 为 `0` 或 `1`

- `grid` 至少存在一个小偷

## 二、思考过程

先抓住题目的对象与目标：**找出最安全路径**。它被标记为「广度优先搜索、并查集、数组、二分查找」，难度为「中等」。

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
import heapq
from collections import deque

class Solution:
    def maximumSafenessFactor(self, grid: List[List[int]]) -> int:
        n = len(grid)
        dist = [[-1] * n for _ in range(n)]
        q = deque()
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    dist[r][c] = 0
                    q.append((r, c))
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while q:
            r, c = q.popleft()
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr, nc))
        safe = [[-1] * n for _ in range(n)]
        safe[0][0] = dist[0][0]
        pq = [(-safe[0][0], 0, 0)]
        while pq:
            d, r, c = heapq.heappop(pq)
            d = -d
            if d < safe[r][c]:
                continue
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n:
                    ns = min(d, dist[nr][nc])
                    if ns > safe[nr][nc]:
                        safe[nr][nc] = ns
                        heapq.heappush(pq, (-ns, nr, nc))
        return safe[n - 1][n - 1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 7 行：`dist = [[-1] * n for _ in range(n)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；堆维护候选顺序；队列控制搜索顺序 |
| 返回 | 第 37 行 `return safe[n - 1][n - 1]` |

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
    A["读题：找出最安全路径"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

