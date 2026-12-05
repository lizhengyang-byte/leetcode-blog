---
title: "3650. 边反转的最小路径总成本"
problem_id: "3650"
slug: "minimum-cost-path-with-edge-reversals"
difficulty: "中等"
category: "图论"
tags: ["图", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-path-with-edge-reversals/"
generated: "2026-12-05"
---

# 3650. 边反转的最小路径总成本

> **难度**：中等　**主题**：图 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-path-with-edge-reversals/)

## 一、题意与约束

给你一个包含 `n` 个节点的有向带权图，节点编号从 `0` 到 `n - 1`。同时给你一个数组 `edges`，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]` 表示一条从节点 `u<sub>i</sub>` 到节点 `v<sub>i</sub>` 的有向边，其成本为 `w<sub>i</sub>`。

每个节点 `u<sub>i</sub>` 都有一个 <strong>最多可使用一次</strong> 的开关：当你到达 `u<sub>i</sub>` 且尚未使用其开关时，你可以对其一条入边 `v<sub>i</sub>` → `u<sub>i</sub>` 激活开关，将该边反转为 `u<sub>i</sub>` → `v<sub>i</sub>` 并 <strong>立即</strong>穿过它。

反转仅对那一次移动有效，使用反转边的成本为 `2 * w<sub>i</sub>`。

返回从节点 `0` 到达节点 `n - 1` 的 <strong>最小</strong>总成本。如果无法到达，则返回 -1。

<strong>示例 1:</strong>

<strong>输入:</strong> n = 4, edges = [[0,1,3],[3,1,1],[2,3,4],[0,2,2]]

<strong>输出:</strong> 5

<strong>解释:</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/05/07/e1drawio.png)

</strong>

- 使用路径 `0 → 1` (成本 3)。

- 在节点 1，将原始边 `3 → 1` 反转为 `1 → 3` 并穿过它，成本为 `2 * 1 = 2`。

- 总成本为 `3 + 2 = 5`。

<strong>示例 2:</strong>

<strong>输入:</strong> n = 4, edges = [[0,2,1],[2,1,1],[1,3,1],[2,3,3]]

<strong>输出:</strong> 3

<strong>解释:</strong>

- 不需要反转。走路径 `0 → 2` (成本 1)，然后 `2 → 1` (成本 1)，再然后 `1 → 3` (成本 1)。

- 总成本为 `1 + 1 + 1 = 3`。

<strong>提示:</strong>

- `2 <= n <= 5 * 10⁴`

- `1 <= edges.length <= 10⁵`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `1 <= w<sub>i</sub><= 1000`

## 二、思考过程

先抓住题目的对象与目标：**边反转的最小路径总成本**。它被标记为「图、最短路、堆」，难度为「中等」。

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
from typing import List

class Solution:
    def minCost(self, n: int, edges: List[List[int]]) -> int:
        g = [[] for _ in range(n)]
        for u, v, w in edges:
            g[u].append((v, w))
            g[v].append((u, 2 * w))
        INF = 10**18
        dist = [INF] * n
        dist[0] = 0
        pq = [(0, 0)]
        while pq:
            d, u = heapq.heappop(pq)
            if d != dist[u]:
                continue
            for v, w in g[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))
        return -1 if dist[n - 1] == INF else dist[n - 1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`g = [[] for _ in range(n)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；堆维护候选顺序 |
| 返回 | 第 23 行 `return -1 if dist[n - 1] == INF else dist[n - 1]` |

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
    A["读题：边反转的最小路径总成本"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

