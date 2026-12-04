---
title: "2290. 到达角落需要移除障碍物的最小数目"
problem_id: "2290"
slug: "minimum-obstacle-removal-to-reach-corner"
difficulty: "困难"
category: "图论"
tags: ["广度优先搜索", "图", "数组", "矩阵", "最短路", "Dijkstra 算法", "堆", "0-1 BFS"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-obstacle-removal-to-reach-corner/"
generated: "2026-12-04"
---

# 2290. 到达角落需要移除障碍物的最小数目

> **难度**：困难　**主题**：广度优先搜索 · 图 · 数组 · 矩阵 · 最短路 · Dijkstra 算法 · 堆 · 0-1 BFS　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-obstacle-removal-to-reach-corner/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的二维整数数组 `grid` ，数组大小为 `m x n` 。每个单元格都是两个值之一：

- `0` 表示一个 <strong>空</strong> 单元格，

- `1` 表示一个可以移除的 <strong>障碍物</strong> 。

你可以向上、下、左、右移动，从一个空单元格移动到另一个空单元格。

现在你需要从左上角 `(0, 0)` 移动到右下角 `(m - 1, n - 1)` ，返回需要移除的障碍物的 <strong>最小</strong> 数目。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/04/06/example1drawio-1.png)

```
输入：grid = [[0,1,1],[1,1,0],[1,1,0]]
输出：2
解释：可以移除位于 (0, 1) 和 (0, 2) 的障碍物来创建从 (0, 0) 到 (2, 2) 的路径。
可以证明我们至少需要移除两个障碍物，所以返回 2 。
注意，可能存在其他方式来移除 2 个障碍物，创建出可行的路径。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/04/06/example1drawio.png)

```
输入：grid = [[0,1,0,0,0],[0,1,0,1,0],[0,0,0,1,0]]
输出：0
解释：不移除任何障碍物就能从 (0, 0) 到 (2, 4) ，所以返回 0 。
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m, n <= 10⁵`

- `2 <= m * n <= 10⁵`

- `grid[i][j]` 为 `0` <strong>或</strong> `1`

- `grid[0][0] == grid[m - 1][n - 1] == 0`

## 二、思考过程

先抓住题目的对象与目标：**到达角落需要移除障碍物的最小数目**。它被标记为「广度优先搜索、图、数组、矩阵」，难度为「困难」。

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

from collections import deque

class Solution:
    def minimumObstacles(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        INF = 10 ** 9
        d = [[INF] * n for _ in range(m)]
        d[0][0] = 0
        dq = deque([(0, 0)])
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while dq:
            i, j = dq.popleft()
            du = d[i][j]
            for di, dj in dirs:
                x = i + di
                y = j + dj
                if 0 <= x < m and 0 <= y < n:
                    w = grid[x][y]
                    nd = du + w
                    if nd < d[x][y]:
                        d[x][y] = nd
                        if w == 0:
                            dq.appendleft((x, y))
                        else:
                            dq.append((x, y))
        return d[m - 1][n - 1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 9 行：`d = [[INF] * n for _ in range(m)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 28 行 `return d[m - 1][n - 1]` |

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
    A["读题：到达角落需要移除障碍物的最小数目"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

