---
title: "3613. 最小化连通分量的最大成本"
problem_id: "3613"
slug: "minimize-maximum-component-cost"
difficulty: "中等"
category: "图论"
tags: ["并查集", "图", "二分查找", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimize-maximum-component-cost/"
generated: "2026-12-04"
---

# 3613. 最小化连通分量的最大成本

> **难度**：中等　**主题**：并查集 · 图 · 二分查找 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimize-maximum-component-cost/)

## 一、题意与约束

给你一个无向连通图，包含 `n` 个节点，节点编号从 0 到 `n - 1`，以及一个二维整数数组 `edges`，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]` 表示一条连接节点 `u<sub>i</sub>` 和节点 `v<sub>i</sub>` 的无向边，边权为 `w<sub>i</sub>`，另有一个整数 `k`。

你可以从图中移除任意数量的边，使得最终的图中 <strong>最多</strong>只包含 `k` 个连通分量。

连通分量的 <strong>成本</strong>定义为该分量中边权的 <strong>最大值</strong>。如果一个连通分量没有边，则其代价为 0。

请返回在移除这些边之后，在所有连通分量之中的 <strong>最大成本</strong>的 <strong>最小可能值</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 5, edges = [[0,1,4],[1,2,3],[1,3,2],[3,4,6]], k = 2

<strong>输出：</strong> 4

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/04/19/minimizemaximumm.jpg)

- 移除节点 3 和节点 4 之间的边（权值为 6）。

- 最终的连通分量成本分别为 0 和 4，因此最大代价为 4。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 4, edges = [[0,1,5],[1,2,5],[2,3,5]], k = 1

<strong>输出：</strong> 5

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/04/19/minmax2.jpg)

- 无法移除任何边，因为只允许一个连通分量（`k = 1`），图必须保持完全连通。

- 该连通分量的成本等于其最大边权，即 5。

<strong>提示：</strong>

- `1 <= n <= 5 * 10⁴`

- `0 <= edges.length <= 10⁵`

- `edges[i].length == 3`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< n`

- `1 <= w<sub>i</sub><= 10⁶`

- `1 <= k <= n`

- 输入图是连通图。

## 二、思考过程

先抓住题目的对象与目标：**最小化连通分量的最大成本**。它被标记为「并查集、图、二分查找、排序」，难度为「中等」。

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
    def minCost(self, n: int, edges: List[List[int]], k: int) -> int:
        def feasible(x):
            p = list(range(n))
            def find(a):
                while p[a] != a:
                    p[a] = p[p[a]]
                    a = p[a]
                return a
            comps = n
            for u, v, w in edges:
                if w <= x:
                    a, b = find(u), find(v)
                    if a != b:
                        p[a] = b
                        comps -= 1
            return comps <= k
        lo, hi = 0, max([w for _, _, w in edges] or [0])
        while lo < hi:
            mid = (lo + hi) // 2
            if feasible(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`while p[a] != a:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `return a`；第 17 行 `return comps <= k` |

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
    A["读题：最小化连通分量的最大成本"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

