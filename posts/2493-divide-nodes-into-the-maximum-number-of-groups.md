---
title: "2493. 将节点分成尽可能多的组"
problem_id: "2493"
slug: "divide-nodes-into-the-maximum-number-of-groups"
difficulty: "困难"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "图"]
language: "Python 3"
source: "https://leetcode.cn/problems/divide-nodes-into-the-maximum-number-of-groups/"
generated: "2026-12-04"
---

# 2493. 将节点分成尽可能多的组

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/divide-nodes-into-the-maximum-number-of-groups/)

## 一、题意与约束

给你一个正整数 `n` ，表示一个 <strong>无向</strong> 图中的节点数目，节点编号从 `1` 到 `n` 。

同时给你一个二维整数数组 `edges` ，其中 `edges[i] = [a<sub>i,</sub>b<sub>i</sub>]` 表示节点 `a<sub>i</sub>` 和 `b<sub>i</sub>`<sub></sub>之间有一条 <strong>双向</strong> 边。注意给定的图可能是不连通的。

请你将图划分为 `m` 个组（编号从 <strong>1</strong> 开始），满足以下要求：

- 图中每个节点都只属于一个组。

- 图中每条边连接的两个点 `[a<sub>i,</sub>b<sub>i</sub>]` ，如果 `a<sub>i</sub>` 属于编号为 `x` 的组，`b<sub>i</sub>` 属于编号为 `y` 的组，那么 `|y - x| = 1` 。

请你返回最多可以将节点分为多少个组（也就是最大的<em></em>`m` ）。如果没办法在给定条件下分组，请你返回 `-1` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/10/13/example1.png)

```
输入：n = 6, edges = [[1,2],[1,4],[1,5],[2,6],[2,3],[4,6]]
输出：4
解释：如上图所示，
- 节点 5 在第一个组。
- 节点 1 在第二个组。
- 节点 2 和节点 4 在第三个组。
- 节点 3 和节点 6 在第四个组。
所有边都满足题目要求。
如果我们创建第五个组，将第三个组或者第四个组中任何一个节点放到第五个组，至少有一条边连接的两个节点所属的组编号不符合题目要求。
```

<strong>示例 2：</strong>

```
输入：n = 3, edges = [[1,2],[2,3],[3,1]]
输出：-1
解释：如果我们将节点 1 放入第一个组，节点 2 放入第二个组，节点 3 放入第三个组，前两条边满足题目要求，但第三条边不满足题目要求。
没有任何符合题目要求的分组方式。
```

<strong>提示：</strong>

- `1 <= n <= 500`

- `1 <= edges.length <= 10⁴`

- `edges[i].length == 2`

- `1 <= a<sub>i</sub>, b<sub>i</sub><= n`

- `a<sub>i</sub>!= b<sub>i</sub>`

- 两个点之间至多只有一条边。

## 二、思考过程

先抓住题目的对象与目标：**将节点分成尽可能多的组**。它被标记为「深度优先搜索、广度优先搜索、并查集、图」，难度为「困难」。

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

from collections import deque

class Solution:
    def magnificentSets(self, n: int, edges: list[list[int]]) -> int:
        adj = [[] for _ in range(n + 1)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        color = [0] * (n + 1)
        comps = []
        for s in range(1, n + 1):
            if color[s]:
                continue
            color[s] = 1
            q = deque([s])
            comp = []
            while q:
                u = q.popleft()
                comp.append(u)
                for w in adj[u]:
                    if color[w] == 0:
                        color[w] = 3 - color[u]
                        q.append(w)
                    elif color[w] == color[u]:
                        return -1
            comps.append(comp)
        total = 0
        for comp in comps:
            best = 0
            for st in comp:
                dist = {st: 0}
                q = deque([st])
                mx = 0
                while q:
                    u = q.popleft()
                    du = dist[u]
                    for w in adj[u]:
                        if w not in dist:
                            dist[w] = du + 1
                            if du + 1 > mx:
                                mx = du + 1
                            q.append(w)
                if mx > best:
                    best = mx
            total += best + 1
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 6 行：`adj = [[] for _ in range(n + 1)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 26 行 `return -1`；第 47 行 `return total` |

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
    A["读题：将节点分成尽可能多的组"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

