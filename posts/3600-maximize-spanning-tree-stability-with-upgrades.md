---
title: "3600. 升级后最大生成树稳定性"
problem_id: "3600"
slug: "maximize-spanning-tree-stability-with-upgrades"
difficulty: "困难"
category: "图论"
tags: ["贪心", "并查集", "图", "二分查找", "最小生成树"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-spanning-tree-stability-with-upgrades/"
generated: "2026-12-05"
---

# 3600. 升级后最大生成树稳定性

> **难度**：困难　**主题**：贪心 · 并查集 · 图 · 二分查找 · 最小生成树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-spanning-tree-stability-with-upgrades/)

## 一、题意与约束

给你一个整数 `n`，表示编号从 0 到 `n - 1` 的 `n` 个节点，以及一个 `edges` 列表，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, s<sub>i</sub>, must<sub>i</sub>]`：

- `u<sub>i</sub>` 和 `v<sub>i</sub>` 表示节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间的一条无向边。

- `s<sub>i</sub>` 是该边的强度。

- `must<sub>i</sub>` 是一个整数（0 或 1）。如果 `must<sub>i</sub>== 1`，则该边 <strong>必须</strong>包含在生成树中，且 <strong>不能</strong><strong>升级</strong>。

你还有一个整数 `k`，表示你可以执行的最多 <strong>升级</strong>次数。每次升级会使边的强度 <strong>翻倍</strong>，且每条可升级边（即 `must<sub>i</sub>== 0`）最多只能升级一次。

一个生成树的 <strong>稳定性</strong>定义为其中所有边的 <strong>最小</strong>强度。

返回任何有效生成树可能达到的 <strong>最大</strong>稳定性。如果无法连接所有节点，返回 `-1`。

<strong>注意：</strong> 图的一个 <strong>生成树</strong>（<strong>spanning tree</strong>）是该图中边的一个子集，它满足以下条件：

- 将所有节点连接在一起（即图是 <strong>连通的</strong>）。

- <strong>不</strong><em></em>形成任何环。

- 包含 <strong>恰好</strong> `n - 1` 条边，其中 `n` 是图中节点的数量。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1,2,1],[1,2,3,0]], k = 1

<strong>输出：</strong> 2

<strong>解释：</strong>

- 边 `[0,1]` 强度为 2，必须包含在生成树中。

- 边 `[1,2]` 是可选的，可以使用一次升级将其强度从 3 提升到 6。

- 最终的生成树包含这两条边，强度分别为 2 和 6。

- 生成树中的最小强度是 2，即最大可能稳定性。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1,4,0],[1,2,3,0],[0,2,1,0]], k = 2

<strong>输出：</strong> 6

<strong>解释：</strong>

- 所有边都是可选的，且最多可以进行 `k = 2` 次升级。

- 将边 `[0,1]` 从 4 升级到 8，将边 `[1,2]` 从 3 升级到 6。

- 生成树包含这两条边，强度分别为 8 和 6。

- 生成树中的最小强度是 6，即最大可能稳定性。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1,1,1],[1,2,1,1],[2,0,1,1]], k = 0

<strong>输出：</strong> -1

<strong>解释：</strong>

- 所有边都是必选的，构成了一个环，这违反了生成树无环的性质。因此返回 -1。

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `1 <= edges.length <= 10⁵`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, s<sub>i</sub>, must<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< n`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `1 <= s<sub>i</sub><= 10⁵`

- `must<sub>i</sub>` 是 `0` 或 `1`。

- `0 <= k <= n`

- 没有重复的边。

## 二、思考过程

先抓住题目的对象与目标：**升级后最大生成树稳定性**。它被标记为「贪心、并查集、图、二分查找」，难度为「困难」。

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
from typing import List

class Solution:
    def maxStability(self, n: int, edges: List[List[int]], k: int) -> int:
        must = [e for e in edges if e[3] == 1]
        opt = [e for e in edges if e[3] == 0]

        parent = list(range(n))
        rank = [0] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return False
            if rank[ra] < rank[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            if rank[ra] == rank[rb]:
                rank[ra] += 1
            return True

        for u, v, s, _ in must:
            if not union(u, v):
                return -1

        def ok(x):
            parent[:] = range(n)
            rank[:] = [0] * n
            for u, v, s, _ in must:
                if s < x:
                    return False
                union(u, v)
            for u, v, s, _ in opt:
                if s >= x:
                    union(u, v)
            used = 0
            for u, v, s, _ in opt:
                if s < x and 2 * s >= x:
                    if union(u, v):
                        used += 1
                        if used > k:
                            return False
            root = find(0)
            return all(find(i) == root for i in range(1, n))

        hi = max((s for _, _, s, _ in edges), default=0) * 2
        if not ok(0):
            return -1
        lo = 0
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if ok(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 5 行：`must = [e for e in edges if e[3] == 1]` |
| 分支 | 14 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return x`；第 20 行 `return False` |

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
    A["读题：升级后最大生成树稳定性"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

