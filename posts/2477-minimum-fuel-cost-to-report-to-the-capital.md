---
title: "2477. 到达首都的最少油耗"
problem_id: "2477"
slug: "minimum-fuel-cost-to-report-to-the-capital"
difficulty: "中等"
category: "图论"
tags: ["树", "深度优先搜索", "广度优先搜索", "图"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-fuel-cost-to-report-to-the-capital/"
generated: "2026-12-04"
---

# 2477. 到达首都的最少油耗

> **难度**：中等　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-fuel-cost-to-report-to-the-capital/)

## 一、题意与约束

给你一棵 `n` 个节点的树（一个无向、连通、无环图），每个节点表示一个城市，编号从 `0` 到 `n - 1` ，且恰好有 `n - 1` 条路。`0` 是首都。给你一个二维整数数组 `roads` ，其中 `roads[i] = [a<sub>i</sub>, b<sub>i</sub>]` ，表示城市 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间有一条 <strong>双向路</strong> 。

每个城市里有一个代表，他们都要去首都参加一个会议。

每座城市里有一辆车。给你一个整数 `seats` 表示每辆车里面座位的数目。

城市里的代表可以选择乘坐所在城市的车，或者乘坐其他城市的车。相邻城市之间一辆车的油耗是一升汽油。

请你返回到达首都最少需要多少升汽油。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/09/22/a4c380025e3ff0c379525e96a7d63a3.png)

```
输入：roads = [[0,1],[0,2],[0,3]], seats = 5
输出：3
解释：
- 代表 1 直接到达首都，消耗 1 升汽油。
- 代表 2 直接到达首都，消耗 1 升汽油。
- 代表 3 直接到达首都，消耗 1 升汽油。
最少消耗 3 升汽油。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/11/16/2.png)

```
输入：roads = [[3,1],[3,2],[1,0],[0,4],[0,5],[4,6]], seats = 2
输出：7
解释：
- 代表 2 到达城市 3 ，消耗 1 升汽油。
- 代表 2 和代表 3 一起到达城市 1 ，消耗 1 升汽油。
- 代表 2 和代表 3 一起到达首都，消耗 1 升汽油。
- 代表 1 直接到达首都，消耗 1 升汽油。
- 代表 5 直接到达首都，消耗 1 升汽油。
- 代表 6 到达城市 4 ，消耗 1 升汽油。
- 代表 4 和代表 6 一起到达首都，消耗 1 升汽油。
最少消耗 7 升汽油。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/09/27/efcf7f7be6830b8763639cfd01b690a.png)

```
输入：roads = [], seats = 1
输出：0
解释：没有代表需要从别的城市到达首都。
```

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `roads.length == n - 1`

- `roads[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `a<sub>i</sub>!= b<sub>i</sub>`

- `roads` 表示一棵合法的树。

- `1 <= seats <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**到达首都的最少油耗**。它被标记为「树、深度优先搜索、广度优先搜索、图」，难度为「中等」。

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
import math

class Solution:
    def minimumFuelCost(self, roads: List[List[int]], seats: int) -> int:
        n = len(roads) + 1
        adj = [[] for _ in range(n)]
        for u, v in roads:
            adj[u].append(v)
            adj[v].append(u)
        fuel = 0
        def dfs(u, p):
            nonlocal fuel
            people = 1
            for v in adj[u]:
                if v != p:
                    people += dfs(v, u)
            if u != 0:
                fuel += math.ceil(people / seats)
            return people
        dfs(0, -1)
        return fuel

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`adj = [[] for _ in range(n)]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 19 行 `return people`；第 21 行 `return fuel` |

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
    A["读题：到达首都的最少油耗"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

