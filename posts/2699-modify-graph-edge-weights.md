---
title: "2699. 修改图中的边权"
problem_id: "2699"
slug: "modify-graph-edge-weights"
difficulty: "困难"
category: "图论"
tags: ["图", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/modify-graph-edge-weights/"
generated: "2026-12-05"
---

# 2699. 修改图中的边权

> **难度**：困难　**主题**：图 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/modify-graph-edge-weights/)

## 一、题意与约束

给你一个 `n` 个节点的 <strong>无向带权连通</strong> 图，节点编号为 `0` 到 `n - 1` ，再给你一个整数数组 `edges` ，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>, w<sub>i</sub>]` 表示节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间有一条边权为 `w<sub>i</sub>` 的边。

部分边的边权为 `-1`（`w<sub>i</sub>= -1`），其他边的边权都为 <strong>正</strong> 数（`w<sub>i</sub>> 0`）。

你需要将所有边权为 `-1` 的边都修改为范围 `[1, 2 * 10⁹]` 中的 <strong>正整数</strong> ，使得从节点 `source` 到节点 `destination` 的 <strong>最短距离</strong> 为整数 `target` 。如果有 <strong>多种</strong> 修改方案可以使 `source` 和 `destination` 之间的最短距离等于 `target` ，你可以返回任意一种方案。

如果存在使 `source` 到 `destination` 最短距离为 `target` 的方案，请你按任意顺序返回包含所有边的数组（包括未修改边权的边）。如果不存在这样的方案，请你返回一个 <strong>空数组</strong> 。

<strong>注意：</strong>你不能修改一开始边权为正数的边。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/04/18/graph.png)

</strong>

```
输入：n = 5, edges = [[4,1,-1],[2,0,-1],[0,3,-1],[4,3,-1]], source = 0, destination = 1, target = 5
输出：[[4,1,1],[2,0,1],[0,3,3],[4,3,1]]
解释：上图展示了一个满足题意的修改方案，从 0 到 1 的最短距离为 5 。
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/04/18/graph-2.png)

</strong>

```
输入：n = 3, edges = [[0,1,-1],[0,2,5]], source = 0, destination = 2, target = 6
输出：[]
解释：上图是一开始的图。没有办法通过修改边权为 -1 的边，使得 0 到 2 的最短距离等于 6 ，所以返回一个空数组。
```

<strong>示例 3：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/04/19/graph-3.png)

</strong>

```
输入：n = 4, edges = [[1,0,4],[1,2,3],[2,3,5],[0,3,-1]], source = 0, destination = 2, target = 6
输出：[[1,0,4],[1,2,3],[2,3,5],[0,3,1]]
解释：上图展示了一个满足题意的修改方案，从 0 到 2 的最短距离为 6 。
```

<strong>提示：</strong>

- `1 <= n <= 100`

- `1 <= edges.length <= n * (n - 1) / 2`

- `edges[i].length == 3`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `w<sub>i</sub>= -1` 或者 `1 <= w<sub>i</sub><= 10⁷`

- `a<sub>i</sub>!= b<sub>i</sub>`

- `0 <= source, destination < n`

- `source != destination`

- `1 <= target <= 10⁹`

- 输入的图是连通图，且没有自环和重边。

## 二、思考过程

先抓住题目的对象与目标：**修改图中的边权**。它被标记为「图、最短路、堆」，难度为「困难」。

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
    def modifiedGraphEdges(self, n: int, edges: List[List[int]], source: int, destination: int, target: int) -> List[List[int]]:
        BIG = 2 * 10 ** 9
        w = [e[2] for e in edges]
        unk = [k for k in range(len(edges)) if w[k] == -1]

        def dijkstra(start, want_par=False):
            g = [[] for _ in range(n)]
            for k, e in enumerate(edges):
                ww = w[k]
                if ww > 0:
                    g[e[0]].append((e[1], ww, k))
                    g[e[1]].append((e[0], ww, k))
            INF = float('inf')
            dist = [INF] * n
            par = [-1] * n
            dist[start] = 0
            h = [(0, start)]
            while h:
                d, u = heapq.heappop(h)
                if d > dist[u]:
                    continue
                for v, ww, k in g[u]:
                    nd = d + ww
                    if nd < dist[v]:
                        dist[v] = nd
                        par[v] = k
                        heapq.heappush(h, (nd, v))
            return (dist, par) if want_par else dist

        for k in unk:
            w[k] = 1
        dmin = dijkstra(source)
        if dmin[destination] > target:
            return []
        for k in unk:
            w[k] = BIG
        dmax = dijkstra(source)
        if dmax[destination] < target:
            return []
        for k in unk:
            w[k] = 1
        for _ in range(len(unk) + 3):
            dist, par = dijkstra(source, True)
            if dist[destination] == target:
                break
            if dist[destination] > target:
                return []
            delta = target - dist[destination]
            u = destination
            chosen = -1
            while u != source:
                k = par[u]
                if k < 0:
                    break
                if edges[k][2] == -1:
                    chosen = k
                    break
                a, b = edges[k][0], edges[k][1]
                u = b if a == u else a
            if chosen < 0:
                return []
            w[chosen] += delta
        dist = dijkstra(source)
        if dist[destination] != target:
            return []
        out = []
        for k, e in enumerate(edges):
            out.append([e[0], e[1], w[k]])
        return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 12 处循环；首个循环在第 5 行：`w = [e[2] for e in edges]` |
| 分支 | 14 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；堆维护候选顺序 |
| 返回 | 第 30 行 `return (dist, par) if want_par else dist`；第 36 行 `return []` |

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
    A["读题：修改图中的边权"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

