---
title: "1579. 保证图可完全遍历"
problem_id: "1579"
slug: "remove-max-number-of-edges-to-keep-graph-fully-traversable"
difficulty: "困难"
category: "图论"
tags: ["并查集", "图"]
language: "Python 3"
source: "https://leetcode.cn/problems/remove-max-number-of-edges-to-keep-graph-fully-traversable/"
generated: "2026-12-05"
---

# 1579. 保证图可完全遍历

> **难度**：困难　**主题**：并查集 · 图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/remove-max-number-of-edges-to-keep-graph-fully-traversable/)

## 一、题意与约束

Alice 和 Bob 共有一个无向图，其中包含 n 个节点和 3 种类型的边：

- 类型 1：只能由 Alice 遍历。

- 类型 2：只能由 Bob 遍历。

- 类型 3：Alice 和 Bob 都可以遍历。

给你一个数组 `edges` ，其中 `edges[i] = [type<sub>i</sub>, u<sub>i</sub>, v<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间存在类型为 `type<sub>i</sub>` 的双向边。请你在保证图仍能够被 Alice和 Bob 完全遍历的前提下，找出可以删除的最大边数。如果从任何节点开始，Alice 和 Bob 都可以到达所有其他节点，则认为图是可以完全遍历的。

返回可以删除的最大边数，如果 Alice 和 Bob 无法完全遍历图，则返回 -1 。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/09/06/5510ex1.png)

</strong>

```
输入：n = 4, edges = [[3,1,2],[3,2,3],[1,1,3],[1,2,4],[1,1,2],[2,3,4]]
输出：2
解释：如果删除 [1,1,2] 和 [1,1,3] 这两条边，Alice 和 Bob 仍然可以完全遍历这个图。再删除任何其他的边都无法保证图可以完全遍历。所以可以删除的最大边数是 2 。
```

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/09/06/5510ex2.png)

</strong>

```
输入：n = 4, edges = [[3,1,2],[3,2,3],[1,1,4],[2,1,4]]
输出：0
解释：注意，删除任何一条边都会使 Alice 和 Bob 无法完全遍历这个图。
```

<strong>示例 3：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/09/06/5510ex3.png)

</strong>

```
输入：n = 4, edges = [[3,2,3],[1,1,2],[2,3,4]]
输出：-1
解释：在当前图中，Alice 无法从其他节点到达节点 4 。类似地，Bob 也不能达到节点 1 。因此，图无法完全遍历。
```

<strong>提示：</strong>

- `1 <= n <= 10^5`

- `1 <= edges.length <= min(10^5, 3 * n * (n-1) / 2)`

- `edges[i].length == 3`

- `1 <= edges[i][0] <= 3`

- `1 <= edges[i][1] < edges[i][2] <= n`

- 所有元组 `(type<sub>i</sub>, u<sub>i</sub>, v<sub>i</sub>)` 互不相同

## 二、思考过程

先抓住题目的对象与目标：**保证图可完全遍历**。它被标记为「并查集、图」，难度为「困难」。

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
    def maxNumEdgesToRemove(self, n, edges):
        def find(par, x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        alice = list(range(n + 1))
        bob = list(range(n + 1))
        used = 0
        for t, u, v in edges:
            if t == 3:
                ra, rb = find(alice, u), find(alice, v)
                if ra != rb:
                    alice[ra] = rb
                    used += 1
                ra, rb = find(bob, u), find(bob, v)
                if ra != rb:
                    bob[ra] = rb
        count_a = len({find(alice, i) for i in range(1, n + 1)})
        count_b = len({find(bob, i) for i in range(1, n + 1)})
        for t, u, v in edges:
            if t == 1:
                ra, rb = find(alice, u), find(alice, v)
                if ra != rb:
                    alice[ra] = rb
                    used += 1
            elif t == 2:
                ra, rb = find(bob, u), find(bob, v)
                if ra != rb:
                    bob[ra] = rb
                    used += 1
        count_a = len({find(alice, i) for i in range(1, n + 1)})
        count_b = len({find(bob, i) for i in range(1, n + 1)})
        if count_a != 1 or count_b != 1:
            return -1
        return len(edges) - used

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 4 行：`while par[x] != x:` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return x`；第 36 行 `return -1` |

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
    A["读题：保证图可完全遍历"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

