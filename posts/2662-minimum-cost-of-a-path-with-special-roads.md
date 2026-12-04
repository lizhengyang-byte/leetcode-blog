---
title: "2662. 前往目标的最小代价"
problem_id: "2662"
slug: "minimum-cost-of-a-path-with-special-roads"
difficulty: "中等"
category: "图论"
tags: ["图", "数组", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-of-a-path-with-special-roads/"
generated: "2026-12-04"
---

# 2662. 前往目标的最小代价

> **难度**：中等　**主题**：图 · 数组 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-of-a-path-with-special-roads/)

## 一、题意与约束

给你一个数组 `start` ，其中 `start = [startX, startY]` 表示你的初始位置位于二维空间上的 `(startX, startY)` 。另给你一个数组 `target` ，其中 `target = [targetX, targetY]` 表示你的目标位置 `(targetX, targetY)` 。

从位置 `(x1, y1)` 到空间中任一其他位置 `(x2, y2)` 的 <strong>代价</strong> 是 `|x2 - x1| + |y2 - y1|` 。

给你一个二维数组 `specialRoads` ，表示空间中存在的一些 <strong>特殊路径</strong>。其中 `specialRoads[i] = [x1<sub>i</sub>, y1<sub>i</sub>, x2<sub>i</sub>, y2<sub>i</sub>, cost<sub>i</sub>]` 表示第 `i` 条特殊路径可以从 `(x1<sub>i</sub>, y1<sub>i</sub>)` 到 `(x2<sub>i</sub>, y2<sub>i</sub>)` ，但成本等于 `cost<sub>i</sub>` 。你可以使用每条特殊路径任意次数。

返回从 `(startX, startY)` 到 `(targetX, targetY)` 所需的 <strong>最小</strong> 代价。

<strong>示例 1：</strong>

<strong>输入：</strong>start = [1,1], target = [4,5], specialRoads = [[1,2,3,3,2],[3,4,4,5,1]]

<strong>输出：</strong>5

<strong>解释：</strong>

- (1,1) 到 (1,2) 花费为 |1 - 1| + |2 - 1| = 1。

- (1,2) 到 (3,3)。使用 `specialRoads[0]` 花费为 2。

- (3,3) 到 (3,4) 花费为 |3 - 3| + |4 - 3| = 1。

- (3,4) 到 (4,5)。使用 `specialRoads[1]` 花费为 1。

所以总花费是 1 + 2 + 1 + 1 = 5。

<strong>示例 2：</strong>

<strong>输入：</strong>start = [3,2], target = [5,7], specialRoads = [[5,7,3,2,1],[3,2,3,4,4],[3,3,5,5,5],[3,4,5,6,6]]

<strong>输出：</strong>7

<strong>解释：</strong>

不使用任何特殊路径，直接从开始到结束位置是最优的，花费为 |5 - 3| + |7 - 2| = 7。

注意 `specialRoads[0]` 直接从 (5,7) 到 (3,2)。

<strong>示例 3：</strong>

<strong>输入：</strong>start = [1,1], target = [10,4], specialRoads = [[4,2,1,1,3],[1,2,7,4,4],[10,3,6,1,2],[6,1,1,2,3]]

<strong>输出：</strong>8

<strong>解释：</strong>

- (1,1) 到 (1,2) 花费为 |1 - 1| + |2 - 1| = 1。

- (1,2) 到 (7,4)。使用 `specialRoads[1]` 花费为 4。

- (7,4) 到 (10,4) 花费为 |10 - 7| + |4 - 4| = 3。

<strong>提示：</strong>

- `start.length == target.length == 2`

- `1 <= startX <= targetX <= 10⁵`

- `1 <= startY <= targetY <= 10⁵`

- `1 <= specialRoads.length <= 200`

- `specialRoads[i].length == 5`

- `startX <= x1<sub>i</sub>, x2<sub>i</sub><= targetX`

- `startY <= y1<sub>i</sub>, y2<sub>i</sub><= targetY`

- `1 <= cost<sub>i</sub><= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**前往目标的最小代价**。它被标记为「图、数组、最短路、堆」，难度为「中等」。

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
    def minimumCost(self, start: List[int], target: List[int], specialRoads: List[List[int]]) -> int:
        pts = [tuple(start), tuple(target)]
        for r in specialRoads:
            pts.append((r[0], r[1]))
            pts.append((r[2], r[3]))
        pts = list(dict.fromkeys(pts))
        idx = {p: i for i, p in enumerate(pts)}
        si, ti = idx[tuple(start)], idx[tuple(target)]
        m = len(pts)
        adj = [[] for _ in range(m)]
        for i in range(m):
            for j in range(m):
                adj[i].append((j, abs(pts[i][0] - pts[j][0]) + abs(pts[i][1] - pts[j][1])))
        for x1, y1, x2, y2, c in specialRoads:
            adj[idx[(x1, y1)]].append((idx[(x2, y2)], c))
        dist = [10**18] * m
        dist[si] = 0
        pq = [(0, si)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))
        return dist[ti]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 6 行：`for r in specialRoads:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 31 行 `return dist[ti]` |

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
    A["读题：前往目标的最小代价"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

