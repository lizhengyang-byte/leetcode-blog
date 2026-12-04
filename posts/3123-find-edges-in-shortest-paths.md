---
title: "3123. 最短路径中的边"
problem_id: "3123"
slug: "find-edges-in-shortest-paths"
difficulty: "困难"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "图", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-edges-in-shortest-paths/"
generated: "2026-12-04"
---

# 3123. 最短路径中的边

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 图 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-edges-in-shortest-paths/)

## 一、题意与约束

给你一个 `n` 个节点的无向带权图，节点编号为 `0` 到 `n - 1` 。图中总共有 `m` 条边，用二维数组 `edges` 表示，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>, w<sub>i</sub>]` 表示节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间有一条边权为 `w<sub>i</sub>` 的边。

对于节点 `0` 为出发点，节点 `n - 1` 为结束点的所有最短路，你需要返回一个长度为 `m` 的 <strong>boolean</strong> 数组 `answer` ，如果 `edges[i]` <strong>至少</strong> 在其中一条最短路上，那么 `answer[i]` 为 `true` ，否则 `answer[i]` 为 `false` 。

请你返回数组 `answer` 。

<strong>注意</strong>，图可能不连通。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/03/05/graph35drawio-1.png)

<strong>输入：</strong>n = 6, edges = [[0,1,4],[0,2,1],[1,3,2],[1,4,3],[1,5,1],[2,3,1],[3,5,3],[4,5,2]]

<strong>输出：</strong>[true,true,true,false,true,true,true,false]

<strong>解释：</strong>

以下为节点 0 出发到达节点 5 的 <strong>所有</strong> 最短路：

- 路径 `0 -> 1 -> 5` ：边权和为 `4 + 1 = 5` 。

- 路径 `0 -> 2 -> 3 -> 5` ：边权和为 `1 + 1 + 3 = 5` 。

- 路径 `0 -> 2 -> 3 -> 1 -> 5` ：边权和为 `1 + 1 + 2 + 1 = 5` 。

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/03/05/graphhhh.png)

<strong>输入：</strong>n = 4, edges = [[2,0,1],[0,1,1],[0,3,4],[3,2,2]]

<strong>输出：</strong>[true,false,false,true]

<strong>解释：</strong>

只有一条从节点 0 出发到达节点 3 的最短路 `0 -> 2 -> 3` ，边权和为 `1 + 2 = 3` 。

<strong>提示：</strong>

- `2 <= n <= 5 * 10⁴`

- `m == edges.length`

- `1 <= m <= min(5 * 10⁴, n * (n - 1) / 2)`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `a<sub>i</sub>!= b<sub>i</sub>`

- `1 <= w<sub>i</sub><= 10⁵`

- 图中没有重边。

## 二、思考过程

先抓住题目的对象与目标：**最短路径中的边**。它被标记为「深度优先搜索、广度优先搜索、图、最短路」，难度为「困难」。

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
    def findAnswer(self, n: int, edges: List[List[int]]) -> List[bool]:
        import heapq
        adj = [[] for _ in range(n)]
        for idx, (a, b, w) in enumerate(edges):
            adj[a].append((b, w))
            adj[b].append((a, w))
        INF = 10**18
        def dij(src):
            d = [INF] * n
            d[src] = 0
            pq = [(0, src)]
            while pq:
                du, u = heapq.heappop(pq)
                if du != d[u]:
                    continue
                for v, w in adj[u]:
                    nd = du + w
                    if nd < d[v]:
                        d[v] = nd
                        heapq.heappush(pq, (nd, v))
            return d
        d0 = dij(0)
        dn = dij(n - 1)
        D = d0[n - 1]
        res = []
        for a, b, w in edges:
            ok = False
            if d0[a] + w + dn[b] == D or d0[b] + w + dn[a] == D:
                ok = True
            res.append(ok)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`adj = [[] for _ in range(n)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 23 行 `return d`；第 33 行 `return res` |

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
    A["读题：最短路径中的边"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

