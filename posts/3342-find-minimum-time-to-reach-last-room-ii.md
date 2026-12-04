---
title: "3342. 到达最后一个房间的最少时间 II"
problem_id: "3342"
slug: "find-minimum-time-to-reach-last-room-ii"
difficulty: "中等"
category: "图论"
tags: ["图", "数组", "矩阵", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-minimum-time-to-reach-last-room-ii/"
generated: "2026-12-04"
---

# 3342. 到达最后一个房间的最少时间 II

> **难度**：中等　**主题**：图 · 数组 · 矩阵 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-minimum-time-to-reach-last-room-ii/)

## 一、题意与约束

有一个地窖，地窖中有 `n x m` 个房间，它们呈网格状排布。

给你一个大小为 `n x m` 的二维数组 `moveTime` ，其中 `moveTime[i][j]` 表示在这个时刻 <strong>以后</strong> 你才可以 <strong>开始</strong> 往这个房间 <strong>移动</strong> 。你在时刻 `t = 0` 时从房间 `(0, 0)` 出发，每次可以移动到 <strong>相邻</strong> 的一个房间。在 <strong>相邻</strong> 房间之间移动需要的时间为：第一次花费 1 秒，第二次花费 2 秒，第三次花费 1 秒，第四次花费 2 秒……如此 <strong>往复</strong> 。

请你返回到达房间 `(n - 1, m - 1)` 所需要的 <strong>最少</strong> 时间。

如果两个房间有一条公共边（可以是水平的也可以是竖直的），那么我们称这两个房间是 <strong>相邻</strong> 的。

<strong>示例 1：</strong>

<strong>输入：</strong>moveTime = [[0,4],[4,4]]

<strong>输出：</strong>7

<strong>解释：</strong>

需要花费的最少时间为 7 秒。

- 在时刻 `t == 4` ，从房间 `(0, 0)` 移动到房间 `(1, 0)` ，花费 1 秒。

- 在时刻 `t == 5` ，从房间 `(1, 0)` 移动到房间 `(1, 1)` ，花费 2 秒。

<strong>示例 2：</strong>

<strong>输入：</strong>moveTime = [[0,0,0,0],[0,0,0,0]]

<strong>输出：</strong>6

<strong>解释：</strong>

需要花费的最少时间为 6 秒。

- 在时刻 `t == 0` ，从房间 `(0, 0)` 移动到房间 `(1, 0)` ，花费 1 秒。

- 在时刻 `t == 1` ，从房间 `(1, 0)` 移动到房间 `(1, 1)` ，花费 2 秒。

- 在时刻 `t == 3` ，从房间 `(1, 1)` 移动到房间 `(1, 2)` ，花费 1 秒。

- 在时刻 `t == 4` ，从房间 `(1, 2)` 移动到房间 `(1, 3)` ，花费 2 秒。

<strong>示例 3：</strong>

<strong>输入：</strong>moveTime = [[0,1],[1,2]]

<strong>输出：</strong>4

<strong>提示：</strong>

- `2 <= n == moveTime.length <= 750`

- `2 <= m == moveTime[i].length <= 750`

- `0 <= moveTime[i][j] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**到达最后一个房间的最少时间 II**。它被标记为「图、数组、矩阵、最短路」，难度为「中等」。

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
    def minTimeToReach(self, moveTime: List[List[int]]) -> int:
        n = len(moveTime)
        m = len(moveTime[0])
        INF = 10**18
        dist = [[INF] * m for _ in range(n)]
        dist[0][0] = 0
        h = [(0, 0, 0)]
        while h:
            t, i, j = heapq.heappop(h)
            if t > dist[i][j]:
                continue
            if i == n - 1 and j == m - 1:
                return t
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ni, nj = i + di, j + dj
                if 0 <= ni < n and 0 <= nj < m:
                    cost = 1 if (ni + nj) % 2 == 1 else 2
                    nt = max(t, moveTime[ni][nj]) + cost
                    if nt < dist[ni][nj]:
                        dist[ni][nj] = nt
                        heapq.heappush(h, (nt, ni, nj))
        return dist[n - 1][m - 1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 7 行：`dist = [[INF] * m for _ in range(n)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；堆维护候选顺序 |
| 返回 | 第 15 行 `return t`；第 24 行 `return dist[n - 1][m - 1]` |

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
    A["读题：到达最后一个房间的最少时间 II"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

