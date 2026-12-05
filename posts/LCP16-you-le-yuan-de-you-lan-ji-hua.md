---
title: "LCP 16. 游乐园的游览计划"
problem_id: "LCP 16"
slug: "you-le-yuan-de-you-lan-ji-hua"
difficulty: "困难"
category: "图论"
tags: ["图", "几何", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/you-le-yuan-de-you-lan-ji-hua/"
generated: "2026-12-05"
---

# LCP 16. 游乐园的游览计划

> **难度**：困难　**主题**：图 · 几何 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/you-le-yuan-de-you-lan-ji-hua/)

## 一、题意与约束

又到了一年一度的春游时间，小吴计划去游乐场游玩 1 天，游乐场总共有 `N` 个游乐项目，编号从 `0` 到 `N-1`。小吴给每个游乐项目定义了一个非负整数值 `value[i]` 表示自己的喜爱值。两个游乐项目之间会有双向路径相连，整个游乐场总共有 `M` 条双向路径，保存在二维数组 `edges`中。 小吴计划选择一个游乐项目 `A` 作为这一天游玩的重点项目。上午小吴准备游玩重点项目 `A` 以及与项目 `A` 相邻的两个项目 `B`、`C` （项目`A`、`B`与`C`要求是不同的项目，且项目`B`与项目`C`要求相邻），并返回 `A` ，即存在一条 `A-B-C-A` 的路径。 下午，小吴决定再游玩重点项目 `A`以及与`A`相邻的两个项目 `B'`、`C'`，（项目`A`、`B'`与`C'`要求是不同的项目，且项目`B'`与项目`C'`要求相邻），并返回 `A` ，即存在一条 `A-B'-C'-A` 的路径。下午游玩项目 `B'`、`C'` 可与上午游玩项目`B`、`C`存在重复项目。 小吴希望提前安排好游玩路径，使得喜爱值之和最大。请你返回满足游玩路径选取条件的最大喜爱值之和，如果没有这样的路径，返回 `0`。 注意：一天中重复游玩同一个项目并不能重复增加喜爱值了。例如：上下午游玩路径分别是 `A-B-C-A`与`A-C-D-A` 那么只能获得 `value[A] + value[B] + value[C] + value[D]` 的总和。

<strong>示例 1：</strong>

输入：`edges = [[0,1],[1,2],[0,2]], value = [1,2,3]`

输出：`6`

解释：喜爱值之和最高的方案之一是 0->1->2->0 与 0->2->1->0 。重复游玩同一点不重复计入喜爱值，返回1+2+3=6

<strong>示例 2：</strong>

输入：`edges = [[0,2],[2,1]], value = [1,2,5]`

输出：`0`

解释：无满足要求的游玩路径，返回 0

<strong>示例 3：</strong>

输入：`edges = [[0,1],[0,2],[0,3],[0,4],[0,5],[1,3],[2,4],[2,5],[3,4],[3,5],[4,5]], value = [7,8,6,8,9,7]`

输出：`39`

解释：喜爱值之和最高的方案之一是 3->0->1->3 与 3->4->5->3 。喜爱值最高为 7+8+8+9+7=39

<strong>限制：</strong>

- `3 <= value.length <= 10000`

- `1 <= edges.length <= 10000`

- `0 <= edges[i][0],edges[i][1] < value.length`

- `0 <= value[i] <= 10000`

- `edges中没有重复的边`

- `edges[i][0] != edges[i][1]`

## 二、思考过程

先抓住题目的对象与目标：**游乐园的游览计划**。它被标记为「图、几何、数学」，难度为「困难」。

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
from collections import defaultdict

class Solution:
    def maxWeight(self, edges: List[List[int]], value: List[int]) -> int:
        n = len(value)
        G = [[] for _ in range(n)]
        deg = [0] * n
        es = set()
        for a, b in edges:
            G[a].append(b)
            G[b].append(a)
            deg[a] += 1
            deg[b] += 1
            es.add(a * n + b)
            es.add(b * n + a)
        tri = []
        for a, b in edges:
            i, j = a, b
            if deg[i] > deg[j]:
                i, j = j, i
            for k in G[i]:
                if k > i and k > j and (k * n + j) in es:
                    tri.append((i, j, k, value[i] + value[j] + value[k]))
        top = [[] for _ in range(n)]
        for idx, (i, j, k, w) in enumerate(tri):
            for v in (i, j, k):
                t = top[v]
                p = 0
                while p < 4 and p < len(t) and tri[t[p]][3] >= w:
                    p += 1
                if p < 4:
                    t.insert(p, idx)
                    if len(t) > 4:
                        t.pop()
        ans = 0
        for t0, (i0, j0, k0, w0) in enumerate(tri):
            for p in (i0, j0, k0):
                for t1 in top[p]:
                    i1, j1, k1, w1 = tri[t1]
                    total = w0 + w1
                    for x in (i1, j1, k1):
                        if x == i0 or x == j0 or x == k0:
                            total -= value[x]
                    if total > ans:
                        ans = total
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 12 处循环；首个循环在第 7 行：`G = [[] for _ in range(n)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 47 行 `return ans` |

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
    A["读题：游乐园的游览计划"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

