---
title: "2203. 包含要求路径的最小带权子图"
problem_id: "2203"
slug: "minimum-weighted-subgraph-with-the-required-paths"
difficulty: "困难"
category: "图论"
tags: ["图", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-weighted-subgraph-with-the-required-paths/"
generated: "2026-12-05"
---

# 2203. 包含要求路径的最小带权子图

> **难度**：困难　**主题**：图 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-weighted-subgraph-with-the-required-paths/)

## 一、题意与约束

给你一个整数 `n` ，它表示一个 <strong>带权有向</strong> 图的节点数，节点编号为 `0` 到 `n - 1` 。

同时给你一个二维整数数组 `edges` ，其中 `edges[i] = [from<sub>i</sub>, to<sub>i</sub>, weight<sub>i</sub>]` ，表示从 `from<sub>i</sub>` 到 `to<sub>i</sub>` 有一条边权为 `weight<sub>i</sub>` 的 <strong>有向</strong> 边。

最后，给你三个 <strong>互不相同</strong> 的整数 `src1` ，`src2` 和 `dest` ，表示图中三个不同的点。

请你从图中选出一个 <strong>边权和最小</strong> 的子图，使得从 `src1` 和 `src2` 出发，在这个子图中，都 <strong>可以</strong> 到达 `dest` 。如果这样的子图不存在，请返回 `-1` 。

<strong>子图</strong> 中的点和边都应该属于原图的一部分。子图的边权和定义为它所包含的所有边的权值之和。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/02/17/example1drawio.png)

```
输入：n = 6, edges = [[0,2,2],[0,5,6],[1,0,3],[1,4,5],[2,1,1],[2,3,3],[2,3,4],[3,4,2],[4,5,1]], src1 = 0, src2 = 1, dest = 5
输出：9
解释：
上图为输入的图。
蓝色边为最优子图之一。
注意，子图 [[1,0,3],[0,5,6]] 也能得到最优解，但无法在满足所有限制的前提下，得到更优解。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/02/17/example2-1drawio.png)

```
输入：n = 3, edges = [[0,1,1],[2,1,1]], src1 = 0, src2 = 1, dest = 2
输出：-1
解释：
上图为输入的图。
可以看到，不存在从节点 1 到节点 2 的路径，所以不存在任何子图满足所有限制。
```

<strong>提示：</strong>

- `3 <= n <= 10⁵`

- `0 <= edges.length <= 10⁵`

- `edges[i].length == 3`

- `0 <= from<sub>i</sub>, to<sub>i</sub>, src1, src2, dest <= n - 1`

- `from<sub>i</sub>!= to<sub>i</sub>`

- `src1` ，`src2` 和 `dest` 两两不同。

- `1 <= weight[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**包含要求路径的最小带权子图**。它被标记为「图、最短路、堆」，难度为「困难」。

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

class Solution:
    def minimumWeight(self, n: int, edges: list[list[int]], src1: int, src2: int, dest: int) -> int:
        adj = [[] for _ in range(n)]
        radj = [[] for _ in range(n)]
        for u, v, w in edges:
            adj[u].append((v, w))
            radj[v].append((u, w))
        INF = float('inf')

        def dij(g, s):
            d = [INF] * n
            d[s] = 0
            h = [(0, s)]
            while h:
                du, u = heapq.heappop(h)
                if du > d[u]:
                    continue
                for v, w in g[u]:
                    nd = du + w
                    if nd < d[v]:
                        d[v] = nd
                        heapq.heappush(h, (nd, v))
            return d

        d1 = dij(adj, src1)
        d2 = dij(adj, src2)
        d3 = dij(radj, dest)
        ans = INF
        for i in range(n):
            t = d1[i] + d2[i] + d3[i]
            if t < ans:
                ans = t
        return -1 if ans == INF else ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 6 行：`adj = [[] for _ in range(n)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 26 行 `return d`；第 36 行 `return -1 if ans == INF else ans` |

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
    A["读题：包含要求路径的最小带权子图"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

