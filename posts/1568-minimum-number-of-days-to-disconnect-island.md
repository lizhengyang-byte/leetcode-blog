---
title: "1568. 使陆地分离的最少天数"
problem_id: "1568"
slug: "minimum-number-of-days-to-disconnect-island"
difficulty: "困难"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "数组", "矩阵", "割点", "强连通分量"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-number-of-days-to-disconnect-island/"
generated: "2026-12-04"
---

# 1568. 使陆地分离的最少天数

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 数组 · 矩阵 · 割点 · 强连通分量　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-number-of-days-to-disconnect-island/)

## 一、题意与约束

给你一个大小为 `m x n` ，由若干 `0` 和 `1` 组成的二维网格 `grid` ，其中 `1` 表示陆地， `0` 表示水。<strong>岛屿</strong> 由水平方向或竖直方向上相邻的 `1` （陆地）连接形成。

如果 <strong>恰好只有一座岛屿</strong>，则认为陆地是 <strong>连通的</strong> ；否则，陆地就是 <strong>分离的</strong> 。

一天内，可以将 <strong>任何单个</strong> 陆地单元（`1`）更改为水单元（`0`）。

返回使陆地分离的最少天数。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/24/land1.jpg)

```
输入：grid = [[0,1,1,0],[0,1,1,0],[0,0,0,0]]
输出：2
解释：至少需要 2 天才能得到分离的陆地。
将陆地 grid[1][1] 和 grid[0][2] 更改为水，得到两个分离的岛屿。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/12/24/land2.jpg)

```
输入：grid = [[1,1]]
输出：2
解释：如果网格中都是水，也认为是分离的 ([[1,1]] -> [[0,0]])，0 岛屿。
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m, n <= 30`

- `grid[i][j]` 为 `0` 或 `1`

## 二、思考过程

先抓住题目的对象与目标：**使陆地分离的最少天数**。它被标记为「深度优先搜索、广度优先搜索、数组、矩阵」，难度为「困难」。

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
class Solution:
    def minDays(self, grid):
        m = len(grid)
        n = len(grid[0])
        def count_islands(g):
            seen = [[False] * n for _ in range(m)]
            cnt = 0
            for i in range(m):
                for j in range(n):
                    if g[i][j] == 1 and not seen[i][j]:
                        cnt += 1
                        stack = [(i, j)]
                        seen[i][j] = True
                        while stack:
                            x, y = stack.pop()
                            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                                nx, ny = x + dx, y + dy
                                if 0 <= nx < m and 0 <= ny < n and g[nx][ny] == 1 and not seen[nx][ny]:
                                    seen[nx][ny] = True
                                    stack.append((nx, ny))
            return cnt
        if count_islands(grid) != 1:
            return 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    grid[i][j] = 0
                    if count_islands(grid) != 1:
                        grid[i][j] = 1
                        return 1
                    grid[i][j] = 1
        return 2

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 6 行：`seen = [[False] * n for _ in range(m)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 栈保存待处理状态 |
| 返回 | 第 21 行 `return cnt`；第 23 行 `return 0` |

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
    A["读题：使陆地分离的最少天数"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

