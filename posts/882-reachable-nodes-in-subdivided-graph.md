---
title: "882. 细分图中的可到达节点"
problem_id: "882"
slug: "reachable-nodes-in-subdivided-graph"
difficulty: "困难"
category: "图论"
tags: ["图", "最短路", "Dijkstra 算法", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/reachable-nodes-in-subdivided-graph/"
generated: "2026-12-04"
---

# 882. 细分图中的可到达节点

> **难度**：困难　**主题**：图 · 最短路 · Dijkstra 算法 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/reachable-nodes-in-subdivided-graph/)

## 一、题意与约束

给你一个无向图（<strong>原始图</strong>），图中有 `n` 个节点，编号从 `0` 到 `n - 1` 。你决定将图中的每条边 <strong>细分</strong> 为一条节点链，每条边之间的新节点数各不相同。

图用由边组成的二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, cnt<sub>i</sub>]` 表示原始图中节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间存在一条边，`cnt<sub>i</sub>` 是将边 <strong>细分</strong> 后的新节点总数。注意，`cnt<sub>i</sub>== 0` 表示边不可细分。

要 <strong>细分</strong> 边 `[ui, vi]` ，需要将其替换为 `(cnt<sub>i</sub>+ 1)` 条新边，和 `cnt<sub>i</sub>` 个新节点。新节点为 `x<sub>1</sub>`, `x<sub>2</sub>`, ..., `x<sub>cnti</sub>` ，新边为 `[u<sub>i</sub>, x<sub>1</sub>]`, `[x<sub>1</sub>, x<sub>2</sub>]`, `[x<sub>2</sub>, x<sub>3</sub>]`, ..., `[x<sub>cnti-1</sub>, x<sub>cnti</sub>]`, `[x<sub>cnti</sub>, v<sub>i</sub>]` 。

现在得到一个 <strong>新的细分图</strong> ，请你计算从节点 `0` 出发，可以到达多少个节点？如果节点间距离是 `maxMoves` 或更少，则视为 <strong>可以到达</strong> 。

给你原始图和 `maxMoves` ，返回 <em>新的细分图中从节点`0`出发</em><strong>可到达的节点数</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://s3-lc-upload.s3.amazonaws.com/uploads/2018/08/01/origfinal.png)

```
输入：edges = [[0,1,10],[0,2,1],[1,2,2]], maxMoves = 6, n = 3
输出：13
解释：边的细分情况如上图所示。
可以到达的节点已经用黄色标注出来。
```

<strong>示例 2：</strong>

```
输入：edges = [[0,1,4],[1,2,6],[0,2,8],[1,3,1]], maxMoves = 10, n = 4
输出：23
```

<strong>示例 3：</strong>

```
输入：edges = [[1,2,4],[1,4,5],[1,3,1],[2,3,4],[3,4,5]], maxMoves = 17, n = 5
输出：1
解释：节点 0 与图的其余部分没有连通，所以只有节点 0 可以到达。
```

<strong>提示：</strong>

- `0 <= edges.length <= min(n * (n - 1) / 2, 10⁴)`

- `edges[i].length == 3`

- `0 <= u<sub>i</sub>< v<sub>i</sub>< n`

- 图中 <strong>不存在平行边</strong>

- `0 <= cnt<sub>i</sub><= 10⁴`

- `0 <= maxMoves <= 10⁹`

- `1 <= n <= 3000`

## 二、思考过程

先抓住题目的对象与目标：**细分图中的可到达节点**。它被标记为「图、最短路、Dijkstra 算法、堆」，难度为「困难」。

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
    def reachableNodes(self, edges, maxMoves, n):
        import heapq
        g = [[] for _ in range(n)]
        for u, v, c in edges:
            g[u].append((v, c + 1))
            g[v].append((u, c + 1))
        dist = [float('inf')] * n
        dist[0] = 0
        pq = [(0, 0)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            for v, w in g[u]:
                nd = d + w
                if nd <= maxMoves and nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))
        ans = sum(1 for d in dist if d <= maxMoves)
        for u, v, c in edges:
            lu = maxMoves - dist[u] if dist[u] <= maxMoves else 0
            lv = maxMoves - dist[v] if dist[v] <= maxMoves else 0
            ans += min(c, lu + lv)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 4 行：`g = [[] for _ in range(n)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；堆维护候选顺序 |
| 返回 | 第 25 行 `return ans` |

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
    A["读题：细分图中的可到达节点"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

