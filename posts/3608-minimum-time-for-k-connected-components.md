---
title: "3608. 包含 K 个连通分量需要的最小时间"
problem_id: "3608"
slug: "minimum-time-for-k-connected-components"
difficulty: "中等"
category: "图论"
tags: ["并查集", "图", "二分查找", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-time-for-k-connected-components/"
generated: "2026-12-05"
---

# 3608. 包含 K 个连通分量需要的最小时间

> **难度**：中等　**主题**：并查集 · 图 · 二分查找 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-time-for-k-connected-components/)

## 一、题意与约束

给你一个整数 `n`，表示一个包含 `n` 个节点（从 0 到 `n - 1` 编号）的无向图。该图由一个二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, time<sub>i</sub>]` 表示一条连接节点 `u<sub>i</sub>` 和节点 `v<sub>i</sub>` 的无向边，该边会在时间 `time<sub>i</sub>` 被移除。

同时，另给你一个整数 `k`。

最初，图可能是连通的，也可能是非连通的。你的任务是找到一个 <strong>最小</strong>的时间 `t`，使得在移除所有满足条件 `time <= t` 的边之后，该图包含 <strong>至少</strong> `k` 个连通分量。

返回这个 <strong>最小</strong>时间 `t`。

<strong>连通分量</strong>是图的一个子图，其中任意两个顶点之间都存在路径，且子图中的任意顶点均不与子图外的顶点共享边。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 2, edges = [[0,1,3]], k = 2

<strong>输出：</strong> 3

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/05/31/screenshot-2025-06-01-at-022724.png)

- 最初，图中有一个连通分量 `{0, 1}`。

- 在 `time = 1` 或 `2` 时，图保持不变。

- 在 `time = 3` 时，边 `[0, 1]` 被移除，图中形成 `k = 2` 个连通分量：`{0}` 和 `{1}`。因此，答案是 3。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1,2],[1,2,4]], k = 3

<strong>输出：</strong> 4

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/05/31/screenshot-2025-06-01-at-022812.png)

- 最初，图中有一个连通分量 `{0, 1, 2}`。

- 在 `time = 2` 时，边 `[0, 1]` 被移除，图中形成两个连通分量：`{0}` 和 `{1, 2}`。

- 在 `time = 4` 时，边 `[1, 2]` 被移除，图中形成 `k = 3` 个连通分量：`{0}`、`{1}` 和 `{2}`。因此，答案是 4。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 3, edges = [[0,2,5]], k = 2

<strong>输出：</strong> 0

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/05/31/screenshot-2025-06-01-at-022930.png)

- 由于图中已经存在 `k = 2` 个连通分量 `{1}` 和 `{0, 2}`，无需移除任何边。因此，答案是 0。

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `0 <= edges.length <= 10⁵`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, time<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< n`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `1 <= time<sub>i</sub><= 10⁹`

- `1 <= k <= n`

- 不存在重复的边。

## 二、思考过程

先抓住题目的对象与目标：**包含 K 个连通分量需要的最小时间**。它被标记为「并查集、图、二分查找、排序」，难度为「中等」。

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
    def minTime(self, n: int, edges: List[List[int]], k: int) -> int:
        parent = list(range(n))
        size = [1] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return False
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
            return True

        def comps(th):
            for i in range(n):
                parent[i] = i
                size[i] = 1
            c = n
            for u, v, t in edges:
                if t > th and union(u, v):
                    c -= 1
            return c

        if comps(0) >= k:
            return 0
        lo, hi = 0, 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            if comps(mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 9 行：`while parent[x] != x:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return x`；第 17 行 `return False` |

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
    A["读题：包含 K 个连通分量需要的最小时间"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

