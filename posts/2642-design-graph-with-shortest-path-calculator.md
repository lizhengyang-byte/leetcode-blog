---
title: "2642. 设计可以求最短路径的图类"
problem_id: "2642"
slug: "design-graph-with-shortest-path-calculator"
difficulty: "困难"
category: "图论"
tags: ["图", "设计", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-graph-with-shortest-path-calculator/"
generated: "2026-12-04"
---

# 2642. 设计可以求最短路径的图类

> **难度**：困难　**主题**：图 · 设计 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-graph-with-shortest-path-calculator/)

## 一、题意与约束

给你一个有 `n` 个节点的 <strong>有向带权</strong> 图，节点编号为 `0` 到 `n - 1` 。图中的初始边用数组 `edges` 表示，其中 `edges[i] = [from<sub>i</sub>, to<sub>i</sub>, edgeCost<sub>i</sub>]` 表示从 `from<sub>i</sub>` 到 `to<sub>i</sub>` 有一条代价为 `edgeCost<sub>i</sub>` 的边。

请你实现一个 `Graph` 类：

- `Graph(int n, int[][] edges)` 初始化图有 `n` 个节点，并输入初始边。

- `addEdge(int[] edge)` 向边集中添加一条边，其中<strong></strong>`edge = [from, to, edgeCost]` 。数据保证添加这条边之前对应的两个节点之间没有有向边。

- `int shortestPath(int node1, int node2)` 返回从节点 `node1` 到 `node2` 的路径<strong>最小</strong> 代价。如果路径不存在，返回 `-1` 。一条路径的代价是路径中所有边代价之和。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/01/11/graph3drawio-2.png)

```
输入：
["Graph", "shortestPath", "shortestPath", "addEdge", "shortestPath"]
[[4, [[0, 2, 5], [0, 1, 2], [1, 2, 1], [3, 0, 3]]], [3, 2], [0, 3], [[1, 3, 4]], [0, 3]]
输出：
[null, 6, -1, null, 6]

解释：
Graph g = new Graph(4, [[0, 2, 5], [0, 1, 2], [1, 2, 1], [3, 0, 3]]);
g.shortestPath(3, 2); // 返回 6 。从 3 到 2 的最短路径如第一幅图所示：3 -> 0 -> 1 -> 2 ，总代价为 3 + 2 + 1 = 6 。
g.shortestPath(0, 3); // 返回 -1 。没有从 0 到 3 的路径。
g.addEdge([1, 3, 4]); // 添加一条节点 1 到节点 3 的边，得到第二幅图。
g.shortestPath(0, 3); // 返回 6 。从 0 到 3 的最短路径为 0 -> 1 -> 3 ，总代价为 2 + 4 = 6 。
```

<strong>提示：</strong>

- `1 <= n <= 100`

- `0 <= edges.length <= n * (n - 1)`

- `edges[i].length == edge.length == 3`

- `0 <= from<sub>i</sub>, to<sub>i</sub>, from, to, node1, node2 <= n - 1`

- `1 <= edgeCost<sub>i</sub>, edgeCost <= 10⁶`

- 图中任何时候都不会有重边和自环。

- 调用 `addEdge` 至多 `100` 次。

- 调用 `shortestPath` 至多 `100` 次。

## 二、思考过程

先抓住题目的对象与目标：**设计可以求最短路径的图类**。它被标记为「图、设计、最短路、堆」，难度为「困难」。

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

class Graph:
    def __init__(self, n, edges):
        self.adj=[[] for _ in range(n)]
        for u,v,w in edges: self.adj[u].append((v,w))

    def addEdge(self, edge):
        u,v,w=edge; self.adj[u].append((v,w))

    def shortestPath(self, node1, node2):
        d={node1:0}; h=[(0,node1)]
        while h:
            du,u=heapq.heappop(h)
            if u==node2: return du
            if du>d.get(u,1<<60): continue
            for v,w in self.adj[u]:
                nd=du+w
                if nd<d.get(v,1<<60):
                    d[v]=nd; heapq.heappush(h,(nd,v))
        return -1
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`self.adj=[[] for _ in range(n)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 15 行 `if u==node2: return du`；第 21 行 `return -1` |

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
    A["读题：设计可以求最短路径的图类"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

