---
title: "3710. 最大划分因子"
problem_id: "3710"
slug: "maximum-partition-factor"
difficulty: "困难"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "图", "数组", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-partition-factor/"
generated: "2026-12-05"
---

# 3710. 最大划分因子

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 图 · 数组 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-partition-factor/)

## 一、题意与约束

给你一个二维整数数组 `points`，其中 `points[i] = [x<sub>i</sub>, y<sub>i</sub>]` 表示笛卡尔平面上第 `i` 个点的坐标。

两个点 `points[i] = [x<sub>i</sub>, y<sub>i</sub>]` 和 `points[j] = [x<sub>j</sub>, y<sub>j</sub>]` 之间的 <strong>曼哈顿距离</strong>是 `|x<sub>i</sub>- x<sub>j</sub>| + |y<sub>i</sub>- y<sub>j</sub>|`。

将这 `n` 个点分成 <strong>恰好两个非空</strong>的组。一个划分的 <strong>划分因子</strong>是位于同一组内的所有无序点对之间 <strong>最小</strong>的曼哈顿距离。

返回所有有效划分中 <strong>最大</strong>可能的 <strong>划分因子</strong>。

注意: 大小为 1 的组不存在任何组内点对。当 `n = 2` 时（两个组大小都为 1），没有组内点对，划分因子为 0。

<strong>示例 1:</strong>

<strong>输入:</strong> points = [[0,0],[0,2],[2,0],[2,2]]

<strong>输出:</strong> 4

<strong>解释:</strong>

我们将点分成两组： `{[0, 0], [2, 2]}` 和 `{[0, 2], [2, 0]}`。

- 

在第一组中，唯一的点对之间的曼哈顿距离是 `|0 - 2| + |0 - 2| = 4`。

- 

在第二组中，唯一的点对之间的曼哈顿距离也是 `|0 - 2| + |2 - 0| = 4`。

此划分的划分因子是 `min(4, 4) = 4`，这是最大值。

<strong>示例 2:</strong>

<strong>输入:</strong> points = [[0,0],[0,1],[10,0]]

<strong>输出:</strong> 11

<strong>解释:</strong>

我们将点分成两组： `{[0, 1], [10, 0]}` 和 `{[0, 0]}`。

- 

在第一组中，唯一的点对之间的曼哈顿距离是 `|0 - 10| + |1 - 0| = 11`。

- 

第二组是单元素组，因此不存在任何点对。

此划分的划分因子是 `11`，这是最大值。

<strong>提示:</strong>

- `2 <= points.length <= 500`

- `points[i] = [x<sub>i</sub>, y<sub>i</sub>]`

- `-10⁸<= x<sub>i</sub>, y<sub>i</sub><= 10⁸`

## 二、思考过程

先抓住题目的对象与目标：**最大划分因子**。它被标记为「深度优先搜索、广度优先搜索、并查集、图」，难度为「困难」。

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
    def maxPartitionFactor(self, points: List[List[int]]) -> int:
        n = len(points)
        if n == 2:
            return 0

        def dist(i, j):
            return abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])

        edges = [(dist(i, j), i, j) for i in range(n) for j in range(i + 1, n)]
        ds = sorted(set(e[0] for e in edges))

        def ok(D):
            adj = [[] for _ in range(n)]
            for dd, i, j in edges:
                if dd < D:
                    adj[i].append(j)
                    adj[j].append(i)
            color = [-1] * n
            for s in range(n):
                if color[s] != -1:
                    continue
                color[s] = 0
                stack = [s]
                while stack:
                    u = stack.pop()
                    for v in adj[u]:
                        if color[v] == -1:
                            color[v] = color[u] ^ 1
                            stack.append(v)
                        elif color[v] == color[u]:
                            return False
            return True

        lo, hi, ans = 0, len(ds) - 1, 0
        while lo <= hi:
            mid = (lo + hi) // 2
            if ok(ds[mid]):
                ans = ds[mid]
                lo = mid + 1
            else:
                hi = mid - 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 12 行：`edges = [(dist(i, j), i, j) for i in range(n) for j in range(i + 1, n)]` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；栈保存待处理状态 |
| 返回 | 第 7 行 `return 0`；第 10 行 `return abs(points[i][0] - points[j][0]) + abs(points[i][1] - poi` |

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
    A["读题：最大划分因子"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

