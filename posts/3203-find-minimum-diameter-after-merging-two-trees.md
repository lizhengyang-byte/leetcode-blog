---
title: "3203. 合并两棵树后的最小直径"
problem_id: "3203"
slug: "find-minimum-diameter-after-merging-two-trees"
difficulty: "困难"
category: "图论"
tags: ["树", "深度优先搜索", "广度优先搜索", "图"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-minimum-diameter-after-merging-two-trees/"
generated: "2026-12-04"
---

# 3203. 合并两棵树后的最小直径

> **难度**：困难　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-minimum-diameter-after-merging-two-trees/)

## 一、题意与约束

给你两棵 <strong>无向</strong> 树，分别有 `n` 和 `m` 个节点，节点编号分别为 `0` 到 `n - 1` 和 `0` 到 `m - 1` 。给你两个二维整数数组 `edges1` 和 `edges2` ，长度分别为 `n - 1` 和 `m - 1` ，其中 `edges1[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示在第一棵树中节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间有一条边，`edges2[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示在第二棵树中节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间有一条边。

你必须在第一棵树和第二棵树中分别选一个节点，并用一条边连接它们。

请你返回添加边后得到的树中，<strong>最小直径</strong> 为多少。

一棵树的 <strong>直径</strong> 指的是树中任意两个节点之间的最长路径长度。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/04/22/example11-transformed.png)

<strong>输入：</strong>edges1 = [[0,1],[0,2],[0,3]], edges2 = [[0,1]]

<strong>输出：</strong>3

<strong>解释：</strong>

将第一棵树中的节点 0 与第二棵树中的任意节点连接，得到一棵直径为 3 的树。

<strong>示例 2：

![题面示意图](https://assets.leetcode.com/uploads/2024/04/22/example211.png)

</strong>

<strong>输入：</strong>edges1 = [[0,1],[0,2],[0,3],[2,4],[2,5],[3,6],[2,7]], edges2 = [[0,1],[0,2],[0,3],[2,4],[2,5],[3,6],[2,7]]

<strong>输出：</strong>5

<strong>解释：</strong>

将第一棵树中的节点 0 和第二棵树中的节点 0 连接，可以得到一棵直径为 5 的树。

<strong>提示：</strong>

- `1 <= n, m <= 10⁵`

- `edges1.length == n - 1`

- `edges2.length == m - 1`

- `edges1[i].length == edges2[i].length == 2`

- `edges1[i] = [a<sub>i</sub>, b<sub>i</sub>]`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `edges2[i] = [u<sub>i</sub>, v<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< m`

- 输入保证 `edges1` 和 `edges2` 分别表示一棵合法的树。

## 二、思考过程

先抓住题目的对象与目标：**合并两棵树后的最小直径**。它被标记为「树、深度优先搜索、广度优先搜索、图」，难度为「困难」。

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
    def minimumDiameterAfterMerge(self, edges1: List[List[int]], edges2: List[List[int]]) -> int:
        def diam(edges):
            if not edges:
                return 0
            n = len(edges) + 1
            adj = [[] for _ in range(n)]
            for u, v in edges:
                adj[u].append(v)
                adj[v].append(u)
            def bfs(src):
                dist = [-1] * n
                dist[src] = 0
                far = src
                q = [src]
                while q:
                    nq = []
                    for u in q:
                        for w in adj[u]:
                            if dist[w] < 0:
                                dist[w] = dist[u] + 1
                                if dist[w] > dist[far]:
                                    far = w
                                nq.append(w)
                    q = nq
                return far, dist[far]
            a, _ = bfs(0)
            b, d = bfs(a)
            return d
        d1 = diam(edges1)
        d2 = diam(edges2)
        return max(d1, d2, (d1 + 1) // 2 + (d2 + 1) // 2 + 1)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 8 行：`adj = [[] for _ in range(n)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；搜索函数展开状态空间 |
| 返回 | 第 6 行 `return 0`；第 27 行 `return far, dist[far]` |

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
    A["读题：合并两棵树后的最小直径"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

