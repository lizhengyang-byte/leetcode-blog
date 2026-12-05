---
title: "4003. 交替方向的最小路径代价 III"
problem_id: "4003"
slug: "minimum-cost-path-with-alternating-directions-iii"
difficulty: "困难"
category: "图论"
tags: ["图", "数组", "矩阵", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-path-with-alternating-directions-iii/"
generated: "2026-12-05"
---

# 4003. 交替方向的最小路径代价 III

> **难度**：困难　**主题**：图 · 数组 · 矩阵 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-path-with-alternating-directions-iii/)

## 一、题意与约束

给你两个整数 `m` 和 `n`，表示一个网格的行数和列数。你的目标是到达单元格 `(m - 1, n - 1)`。同时给你一个二维整数数组 `penalty`。

进入单元格 `(i, j)` 的代价为 `(i + 1) * (j + 1)`。

你从单元格 `(0, 0)` 开始，最初需要支付其入口代价。进入 `(0, 0)` 后执行的行动从 1 开始编号。

在每次行动中，你可以移动到一个 <strong>相邻</strong>的单元格，或者在当前单元格等待。如果满足以下条件，则移动遵循奇偶性规则：

- 在 <strong>奇数编号</strong>的行动中，你向 <strong>右</strong>或向 <strong>下</strong>移动。

- 在 <strong>偶数编号</strong>的行动中，你向 <strong>左</strong>或向 <strong>上</strong>移动。

行动的代价由以下方式决定：

- 如果你遵循奇偶性规则移动，只需支付目标单元格的入口代价。

- 如果你在 <strong>违反</strong>奇偶性规则的方向上移动，支付目标单元格的入口代价加上 `penalty[i][j]`，其中 `(i, j)` 是你移动前所在的单元格。

- 如果你在单元格 `(i, j)` 中<strong>等待</strong>，支付 `penalty[i][j]`。

在每次移动或等待之后，行动编号增加 1。因此，无论是否支付了惩罚代价，所需遵循的奇偶性规则在每次行动后都会交替改变。

返回到达 `(m - 1, n - 1)` 所需的 <strong>最小</strong>总代价。

<strong>示例 1：</strong>

<strong>输入：</strong> m = 2, n = 2, penalty = [[5,3],[1,4]]

<strong>输出：</strong> 8

<strong>解释：</strong>

最优路径为：

- 从单元格 `(0, 0)` 开始，入口代价为 `(0 + 1) * (0 + 1) = 1`。

- <strong>行动 1</strong>：向下移动到单元格 `(1, 0)`，入口代价为 `(1 + 1) * (0 + 1) = 2`。

- <strong>行动 2</strong>：向右移动到单元格 `(1, 1)`，入口代价为 `(1 + 1) * (1 + 1) = 4`，因为违反了偶数奇偶性规则，额外代价为 `penalty[1][0] = 1`。

因此，总代价为 `1 + 2 + 4 + 1 = 8`。

<strong>示例 2：</strong>

<strong>输入：</strong> m = 2, n = 2, penalty = [[0,7],[3,2]]

<strong>输出：</strong> 7

<strong>解释：</strong>

最优路径为：

- 从单元格 `(0, 0)` 开始，入口代价为 `(0 + 1) * (0 + 1) = 1`。

- <strong>行动 1</strong>：在单元格 `(0, 0)` 等待，额外代价为 `penalty[0][0] = 0`，将奇偶性翻转为偶数。

- <strong>行动 2</strong>：向右移动到单元格 `(0, 1)`，入口代价为 `(0 + 1) * (1 + 1) = 2`，因为违反了偶数奇偶性规则，额外代价为 `penalty[0][0] = 0`。

- <strong>行动 3</strong>：向下移动到单元格 `(1, 1)`，入口代价为 `(1 + 1) * (1 + 1) = 4`。

因此，总代价为 `1 + 0 + 2 + 0 + 4 = 7`。

<strong>示例 3：</strong>

<strong>输入：</strong> m = 2, n = 3, penalty = [[8,0,9],[7,4,1]]

<strong>输出：</strong> 12

<strong>解释：</strong>

最优路径为：

- 从单元格 `(0, 0)` 开始，入口代价为 `(0 + 1) * (0 + 1) = 1`。

- <strong>行动 1</strong>：向右移动到单元格 `(0, 1)`，入口代价为 `(0 + 1) * (1 + 1) = 2`。

- <strong>行动 2</strong>：向右移动到单元格 `(0, 2)`，入口代价为 `(0 + 1) * (2 + 1) = 3`，因为违反了偶数奇偶性规则，额外代价为 `penalty[0][1] = 0`。

- <strong>行动 3</strong>：向下移动到单元格 `(1, 2)`，入口代价为 `(1 + 1) * (2 + 1) = 6`。

因此，总代价为 `1 + 2 + 3 + 0 + 6 = 12`。

<strong>提示：</strong>

- `1 <= m, n <= 10⁵`

- `2 <= m * n <= 10⁵`

- `penalty.length == m`

- `penalty[i].length == n`

- `0 <= penalty[i][j] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**交替方向的最小路径代价 III**。它被标记为「图、数组、矩阵、最短路」，难度为「困难」。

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
    def minCost(self, m: int, n: int, penalty: list[list[int]]) -> int:
        import heapq
        INF = float('inf')
        dist = [[[INF, INF] for _ in range(n)] for _ in range(m)]
        dist[0][0][0] = 1
        pq = [(1, 0, 0, 0)]
        while pq:
            d, i, j, p = heapq.heappop(pq)
            if d > dist[i][j][p]:
                continue
            if i == m - 1 and j == n - 1:
                return d
            np_ = 1 - p
            nd = d + penalty[i][j]
            if nd < dist[i][j][np_]:
                dist[i][j][np_] = nd
                heapq.heappush(pq, (nd, i, j, np_))
            for di, dj in ((0, 1), (1, 0), (-1, 0), (0, -1)):
                ni = i + di
                nj = j + dj
                if 0 <= ni < m and 0 <= nj < n:
                    if p == 0:
                        normal = di + dj > 0
                    else:
                        normal = di + dj < 0
                    w = (ni + 1) * (nj + 1) + (0 if normal else penalty[i][j])
                    c = d + w
                    if c < dist[ni][nj][np_]:
                        dist[ni][nj][np_] = c
                        heapq.heappush(pq, (c, ni, nj, np_))
        return min(dist[m - 1][n - 1])

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`dist = [[[INF, INF] for _ in range(n)] for _ in range(m)]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；堆维护候选顺序 |
| 返回 | 第 14 行 `return d`；第 33 行 `return min(dist[m - 1][n - 1])` |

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
    A["读题：交替方向的最小路径代价 III"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

