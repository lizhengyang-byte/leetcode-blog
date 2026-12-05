---
title: "1489. 找到最小生成树里的关键边和伪关键边"
problem_id: "1489"
slug: "find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree"
difficulty: "困难"
category: "图论"
tags: ["并查集", "图", "Kruskal 算法", "最小生成树", "Prim 算法", "排序", "强连通分量", "Boruvka 算法"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/"
generated: "2026-12-05"
---

# 1489. 找到最小生成树里的关键边和伪关键边

> **难度**：困难　**主题**：并查集 · 图 · Kruskal 算法 · 最小生成树 · Prim 算法 · 排序 · 强连通分量 · Boruvka 算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/)

## 一、题意与约束

给你一个 `n` 个点的带权无向连通图，节点编号为 `0` 到 `n-1` ，同时还有一个数组 `edges` ，其中 `edges[i] = [from``<sub>i</sub>, to<sub>i</sub>, weight<sub>i</sub>]` 表示在 `from<sub>i</sub>` 和 `to<sub>i</sub>` 节点之间有一条带权无向边。最小生成树 (MST) 是给定图中边的一个子集，它连接了所有节点且没有环，而且这些边的权值和最小。

请你找到给定图中最小生成树的所有关键边和伪关键边。如果从图中删去某条边，会导致最小生成树的权值和增加，那么我们就说它是一条关键边。伪关键边则是可能会出现在某些最小生成树中但不会出现在所有最小生成树中的边。

请注意，你可以分别以任意顺序返回关键边的下标和伪关键边的下标。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/06/21/ex1.png)

```
输入：n = 5, edges = [[0,1,1],[1,2,1],[2,3,2],[0,3,2],[0,4,3],[3,4,3],[1,4,6]]
输出：[[0,1],[2,3,4,5]]
解释：上图描述了给定图。
下图是所有的最小生成树。

注意到第 0 条边和第 1 条边出现在了所有最小生成树中，所以它们是关键边，我们将这两个下标作为输出的第一个列表。
边 2，3，4 和 5 是所有 MST 的剩余边，所以它们是伪关键边。我们将它们作为输出的第二个列表。
```

<strong>示例 2 ：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/06/21/ex2.png)

```
输入：n = 4, edges = [[0,1,1],[1,2,1],[2,3,1],[0,3,1]]
输出：[[],[0,1,2,3]]
解释：可以观察到 4 条边都有相同的权值，任选它们中的 3 条可以形成一棵 MST 。所以 4 条边都是伪关键边。
```

<strong>提示：</strong>

- `2 <= n <= 100`

- `1 <= edges.length <= min(200, n * (n - 1) / 2)`

- `edges[i].length == 3`

- `0 <= from<sub>i</sub>< to<sub>i</sub>< n`

- `1 <= weight<sub>i</sub><= 1000`

- 所有 `(from<sub>i</sub>, to<sub>i</sub>)` 数对都是互不相同的。

## 二、思考过程

先抓住题目的对象与目标：**找到最小生成树里的关键边和伪关键边**。它被标记为「并查集、图、Kruskal 算法、最小生成树」，难度为「困难」。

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
    def findCriticalAndPseudoCriticalEdges(self, n, edges):
        m = len(edges)
        idx_edges = list(range(m))
        idx_edges.sort(key=lambda i: edges[i][2])
        def kruskal(force=-1, forbid=-1):
            par = list(range(n))
            def find(x):
                while par[x] != x:
                    par[x] = par[par[x]]
                    x = par[x]
                return x
            total = 0
            used = 0
            if force != -1:
                a, b, w = edges[force]
                ra, rb = find(a), find(b)
                if ra != rb:
                    par[ra] = rb
                total += w
                used += 1
            for i in idx_edges:
                if i == force or i == forbid:
                    continue
                a, b, w = edges[i]
                ra, rb = find(a), find(b)
                if ra != rb:
                    par[ra] = rb
                    total += w
                    used += 1
            return total if used >= n - 1 else float("inf")
        base = kruskal()
        crit = []
        pseudo = []
        for i in range(m):
            w_out = kruskal(forbid=i)
            if w_out > base:
                crit.append(i)
            elif kruskal(force=i) == base:
                pseudo.append(i)
        return [crit, pseudo]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 9 行：`while par[x] != x:` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return x`；第 31 行 `return total if used >= n - 1 else float("inf")` |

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
    A["读题：找到最小生成树里的关键边和伪关键边"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

