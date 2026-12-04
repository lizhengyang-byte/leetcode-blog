---
title: "3112. 访问消失节点的最少时间"
problem_id: "3112"
slug: "minimum-time-to-visit-disappearing-nodes"
difficulty: "中等"
category: "图论"
tags: ["图", "数组", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-time-to-visit-disappearing-nodes/"
generated: "2026-12-04"
---

# 3112. 访问消失节点的最少时间

> **难度**：中等　**主题**：图 · 数组 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-time-to-visit-disappearing-nodes/)

## 一、题意与约束

给你一个二维数组 `edges` 表示一个 `n` 个点的无向图，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, length<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和节点 `v<sub>i</sub>` 之间有一条需要 `length<sub>i</sub>` 单位时间通过的无向边。

同时给你一个数组 `disappear` ，其中 `disappear[i]` 表示节点 `i` 从图中消失的时间点，在那一刻及以后，你无法再访问这个节点。

<strong>注意</strong>，图有可能一开始是不连通的，两个节点之间也可能有多条边。

请你返回数组 `answer` ，`answer[i]` 表示从节点 `0` 到节点 `i` 需要的 <strong>最少</strong> 单位时间。如果从节点 `0` 出发 <strong>无法</strong> 到达节点 `i` ，那么 `answer[i]` 为 `-1` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/03/09/example1.png)

<strong>输入：</strong>n = 3, edges = [[0,1,2],[1,2,1],[0,2,4]], disappear = [1,1,5]

<strong>输出：</strong>[0,-1,4]

<strong>解释：</strong>

我们从节点 0 出发，目的是用最少的时间在其他节点消失之前到达它们。

- 对于节点 0 ，我们不需要任何时间，因为它就是我们的起点。

- 对于节点 1 ，我们需要至少 2 单位时间，通过 `edges[0]` 到达。但当我们到达的时候，它已经消失了，所以我们无法到达它。

- 对于节点 2 ，我们需要至少 4 单位时间，通过 `edges[2]` 到达。

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/03/09/example2.png)

<strong>输入：</strong>n = 3, edges = [[0,1,2],[1,2,1],[0,2,4]], disappear = [1,3,5]

<strong>输出：</strong>[0,2,3]

<strong>解释：</strong>

我们从节点 0 出发，目的是用最少的时间在其他节点消失之前到达它们。

- 对于节点 0 ，我们不需要任何时间，因为它就是我们的起点。

- 对于节点 1 ，我们需要至少 2 单位时间，通过 `edges[0]` 到达。

- 对于节点 2 ，我们需要至少 3 单位时间，通过 `edges[0]` 和 `edges[1]` 到达。

<strong>示例 3：</strong>

<strong>输入：</strong>n = 2, edges = [[0,1,1]], disappear = [1,1]

<strong>输出：</strong>[0,-1]

<strong>解释：</strong>

当我们到达节点 1 的时候，它恰好消失，所以我们无法到达节点 1 。

<strong>提示：</strong>

- `1 <= n <= 5 * 10⁴`

- `0 <= edges.length <= 10⁵`

- `edges[i] == [u<sub>i</sub>, v<sub>i</sub>, length<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `1 <= length<sub>i</sub><= 10⁵`

- `disappear.length == n`

- `1 <= disappear[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**访问消失节点的最少时间**。它被标记为「图、数组、最短路、堆」，难度为「中等」。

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
from collections import defaultdict
from typing import List


class Solution:
    def minimumTime(self, n: int, edges: List[List[int]], disappear: List[int]) -> List[int]:
        adj = defaultdict(list)
        for u, v, l in edges:
            adj[u].append((v, l))
            adj[v].append((u, l))
        dist = [-1] * n
        dist[0] = 0
        pq = [(0, 0)]
        while pq:
            d, u = heapq.heappop(pq)
            if d != dist[u]:
                continue
            for v, l in adj[u]:
                nd = d + l
                if nd < disappear[v] and (dist[v] == -1 or nd < dist[v]):
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))
        return dist

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 6 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 9 行：`for u, v, l in edges:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 24 行 `return dist` |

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
    A["读题：访问消失节点的最少时间"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

