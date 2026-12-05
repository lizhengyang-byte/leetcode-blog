---
title: "2608. 图中的最短环"
problem_id: "2608"
slug: "shortest-cycle-in-a-graph"
difficulty: "困难"
category: "图论"
tags: ["广度优先搜索", "图"]
language: "Python 3"
source: "https://leetcode.cn/problems/shortest-cycle-in-a-graph/"
generated: "2026-12-05"
---

# 2608. 图中的最短环

> **难度**：困难　**主题**：广度优先搜索 · 图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/shortest-cycle-in-a-graph/)

## 一、题意与约束

现有一个含 `n` 个顶点的 <strong>双向</strong> 图，每个顶点按从 `0` 到 `n - 1` 标记。图中的边由二维整数数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示顶点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间存在一条边。每对顶点最多通过一条边连接，并且不存在与自身相连的顶点。

返回图中 <strong>最短</strong> 环的长度。如果不存在环，则返回 `-1` 。

<strong>环</strong> 是指以同一节点开始和结束，并且路径中的每条边仅使用一次。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/01/04/cropped.png)

```
输入：n = 7, edges = [[0,1],[1,2],[2,0],[3,4],[4,5],[5,6],[6,3]]
输出：3
解释：长度最小的循环是：0 -> 1 -> 2 -> 0 
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/01/04/croppedagin.png)

```
输入：n = 4, edges = [[0,1],[0,2]]
输出：-1
解释：图中不存在循环
```

<strong>提示：</strong>

- `2 <= n <= 1000`

- `1 <= edges.length <= 1000`

- `edges[i].length == 2`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< n`

- `u<sub>i</sub>!= v<sub>i</sub>`

- 不存在重复的边

## 二、思考过程

先抓住题目的对象与目标：**图中的最短环**。它被标记为「广度优先搜索、图」，难度为「困难」。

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
    def findShortestCycle(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        best = 10 ** 9
        for src in range(n):
            dist = [-1] * n
            par = [-1] * n
            dist[src] = 0
            par[src] = src
            q = [src]
            for u in q:
                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        par[v] = u
                        q.append(v)
            for a, b in edges:
                if dist[a] == -1 or dist[b] == -1:
                    continue
                if par[b] == a or par[a] == b:
                    continue
                c = dist[a] + dist[b] + 1
                if c < best:
                    best = c
        return best if best < 10 ** 9 else -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 4 行：`adj = [[] for _ in range(n)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 29 行 `return best if best < 10 ** 9 else -1` |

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
    A["读题：图中的最短环"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

