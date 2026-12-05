---
title: "1761. 一个图中连通三元组的最小度数"
problem_id: "1761"
slug: "minimum-degree-of-a-connected-trio-in-a-graph"
difficulty: "困难"
category: "图论"
tags: ["图", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-degree-of-a-connected-trio-in-a-graph/"
generated: "2026-12-05"
---

# 1761. 一个图中连通三元组的最小度数

> **难度**：困难　**主题**：图 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-degree-of-a-connected-trio-in-a-graph/)

## 一、题意与约束

给你一个无向图，整数 `n` 表示图中节点的数目，`edges` 数组表示图中的边，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` ，表示 `u<sub>i</sub>` 和 `v<sub>i</sub>`<sub></sub>之间有一条无向边。

一个 <strong>连通三元组</strong> 指的是 <strong>三个</strong> 节点组成的集合且这三个点之间 <strong>两两</strong> 有边。

<strong>连通三元组的度数</strong> 是所有满足此条件的边的数目：一个顶点在这个三元组内，而另一个顶点不在这个三元组内。

请你返回所有连通三元组中度数的 <strong>最小值</strong> ，如果图中没有连通三元组，那么返回 `-1` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/02/14/trios1.png)

```
输入：n = 6, edges = [[1,2],[1,3],[3,2],[4,1],[5,2],[3,6]]
输出：3
解释：只有一个三元组 [1,2,3] 。构成度数的边在上图中已被加粗。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/02/14/trios2.png)

```
输入：n = 7, edges = [[1,3],[4,1],[4,3],[2,5],[5,6],[6,7],[7,5],[2,6]]
输出：0
解释：有 3 个三元组：
1) [1,4,3]，度数为 0 。
2) [2,5,6]，度数为 2 。
3) [5,6,7]，度数为 2 。
```

<strong>提示：</strong>

- `2 <= n <= 400`

- `edges[i].length == 2`

- `1 <= edges.length <= n * (n-1) / 2`

- `1 <= u<sub>i</sub>, v<sub>i</sub><= n`

- `u<sub>i</sub>!= v<sub>i</sub>`

- 图中没有重复的边。

## 二、思考过程

先抓住题目的对象与目标：**一个图中连通三元组的最小度数**。它被标记为「图、枚举」，难度为「困难」。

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
    def minTrioDegree(self, n, edges):
        adj = [set() for _ in range(n + 1)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)
        deg = [len(adj[i]) for i in range(n + 1)]
        best = float("inf")
        for u in range(1, n + 1):
            nb = [v for v in adj[u] if v > u]
            for i in range(len(nb)):
                for j in range(i + 1, len(nb)):
                    v, w = nb[i], nb[j]
                    if w in adj[v]:
                        d = deg[u] + deg[v] + deg[w] - 6
                        if d < best:
                            best = d
        return -1 if best == float("inf") else best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 3 行：`adj = [set() for _ in range(n + 1)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 18 行 `return -1 if best == float("inf") else best` |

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
    A["读题：一个图中连通三元组的最小度数"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

