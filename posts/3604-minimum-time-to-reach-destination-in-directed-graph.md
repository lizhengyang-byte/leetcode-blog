---
title: "3604. 有向图中到达终点的最少时间"
problem_id: "3604"
slug: "minimum-time-to-reach-destination-in-directed-graph"
difficulty: "中等"
category: "图论"
tags: ["图", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-time-to-reach-destination-in-directed-graph/"
generated: "2026-12-04"
---

# 3604. 有向图中到达终点的最少时间

> **难度**：中等　**主题**：图 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-time-to-reach-destination-in-directed-graph/)

## 一、题意与约束

给你一个整数 `n` 和一个 <strong>有向</strong>图，图中有 `n` 个节点，编号从 0 到 `n - 1`。图由一个二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, start<sub>i</sub>, end<sub>i</sub>]` 表示从节点 `u<sub>i</sub>` 到 `v<sub>i</sub>` 的一条边，该边 <strong>只能</strong>在满足 `start<sub>i</sub><= t <= end<sub>i</sub>` 的整数时间 `t` 使用。

你在时间 0 从在节点 0 出发。

在一个时间单位内，你可以：

- 停留在当前节点不动，或者

- 如果当前时间 `t` 满足 `start<sub>i</sub><= t <= end<sub>i</sub>`，则从当前节点沿着出边的方向移动。

返回到达节点 `n - 1` 所需的 <strong>最小</strong>时间。如果不可能，返回 `-1`。

<strong>示例 1：</strong>

<strong>输入：</strong>n = 3, edges = [[0,1,0,1],[1,2,2,5]]

<strong>输出：</strong>3

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/06/05/screenshot-2025-06-06-at-004535.png)

最佳路径为：

- 在时间 `t = 0`，走边 `(0 → 1)`，该边在 0 到 1 的时间段内可用。你在时间 `t = 1` 到达节点 1，然后等待直到 `t = 2`。

- 在时间 `t =2`，走边 `(1 → 2)`，该边在 2 到 5 的时间段内可用。你在时间 3 到达节点 2。

因此，到达节点 2 的最小时间是 3。

<strong>示例 2:</strong>

<strong>输入:</strong> n = 4, edges = [[0,1,0,3],[1,3,7,8],[0,2,1,5],[2,3,4,7]]

<strong>输出:</strong> 5

<strong>解释:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/06/05/screenshot-2025-06-06-at-004757.png)

最佳路径为：

- 在节点 0 等待直到时间 `t = 1`，然后走边 `(0 → 2)`，该边在 1 到 5 的时间段内可用。你在 `t = 2` 到达节点 2。

- 在节点 2 等待直到时间 `t = 4`，然后走边 `(2 → 3)`，该边在 4 到 7 的时间段内可用。你在 `t = 5` 到达节点 3。

因此，到达节点 3 的最小时间是 5。

<strong>示例 3:</strong>

<strong>输入:</strong> n = 3, edges = [[1,0,1,3],[1,2,3,5]]

<strong>输出:</strong> -1

<strong>解释:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/06/05/screenshot-2025-06-06-at-004914.png)

- 由于节点 0 没有出边，因此无法到达节点 2。输出为 -1。

<strong>提示:</strong>

- `1 <= n <= 10⁵`

- `0 <= edges.length <= 10⁵`

- `edges[i] == [u<sub>i</sub>, v<sub>i</sub>, start<sub>i</sub>, end<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `0 <= start<sub>i</sub><= end<sub>i</sub><= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**有向图中到达终点的最少时间**。它被标记为「图、最短路、堆」，难度为「中等」。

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
    def minTime(self, n: int, edges: List[List[int]]) -> int:
        g = [[] for _ in range(n)]
        for u, v, s, e in edges:
            g[u].append((v, s, e))
        INF = 10 ** 18
        dist = [INF] * n
        dist[0] = 0
        pq = [(0, 0)]
        while pq:
            t, u = heapq.heappop(pq)
            if t > dist[u]:
                continue
            if u == n - 1:
                return t
            for v, s, e in g[u]:
                nt = max(t, s) + 1 if t <= e else None
                if nt is not None and nt < dist[v]:
                    dist[v] = nt
                    heapq.heappush(pq, (nt, v))
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 4 行：`g = [[] for _ in range(n)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；堆维护候选顺序 |
| 返回 | 第 16 行 `return t`；第 22 行 `return -1` |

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
    A["读题：有向图中到达终点的最少时间"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

