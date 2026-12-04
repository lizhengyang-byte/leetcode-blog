---
title: "2508. 添加边使所有节点度数都为偶数"
problem_id: "2508"
slug: "add-edges-to-make-degrees-of-all-nodes-even"
difficulty: "困难"
category: "图论"
tags: ["图", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/add-edges-to-make-degrees-of-all-nodes-even/"
generated: "2026-12-04"
---

# 2508. 添加边使所有节点度数都为偶数

> **难度**：困难　**主题**：图 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/add-edges-to-make-degrees-of-all-nodes-even/)

## 一、题意与约束

给你一个有 `n` 个节点的 <strong>无向</strong> 图，节点编号为 `1` 到 `n` 。再给你整数 `n` 和一个二维整数数组 `edges` ，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间有一条边。图不一定连通。

你可以给图中添加 <strong>至多</strong> 两条额外的边（也可以一条边都不添加），使得图中没有重边也没有自环。

如果添加额外的边后，可以使得图中所有点的度数都是偶数，返回 `true` ，否则返回 `false` 。

点的度数是连接一个点的边的数目。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/10/26/agraphdrawio.png)

```
输入：n = 5, edges = [[1,2],[2,3],[3,4],[4,2],[1,4],[2,5]]
输出：true
解释：上图展示了添加一条边的合法方案。
最终图中每个节点都连接偶数条边。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/10/26/aagraphdrawio.png)

```
输入：n = 4, edges = [[1,2],[3,4]]
输出：true
解释：上图展示了添加两条边的合法方案。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/10/26/aaagraphdrawio.png)

```
输入：n = 4, edges = [[1,2],[1,3],[1,4]]
输出：false
解释：无法添加至多 2 条边得到一个符合要求的图。
```

<strong>提示：</strong>

- `3 <= n <= 10⁵`

- `2 <= edges.length <= 10⁵`

- `edges[i].length == 2`

- `1 <= a<sub>i</sub>, b<sub>i</sub><= n`

- `a<sub>i</sub>!= b<sub>i</sub>`

- 图中不会有重边

## 二、思考过程

先抓住题目的对象与目标：**添加边使所有节点度数都为偶数**。它被标记为「图、哈希表」，难度为「困难」。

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
    def isPossible(self, n: int, edges: list[list[int]]) -> bool:
        deg = [0] * (n + 1)
        eset = set()
        adj = [set() for _ in range(n + 1)]
        for a, b in edges:
            deg[a] += 1
            deg[b] += 1
            adj[a].add(b)
            adj[b].add(a)
        odd = [v for v in range(1, n + 1) if deg[v] % 2 == 1]
        if len(odd) == 0:
            return True
        if len(odd) == 2:
            u, v = odd
            if v not in adj[u]:
                return True
            for w in range(1, n + 1):
                if w != u and w != v and w not in adj[u] and w not in adj[v]:
                    return True
            return False
        if len(odd) == 4:
            a, b, c, d = odd
            cands = [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]
            for (p, q), (r, s) in cands:
                if q not in adj[p] and s not in adj[r]:
                    return True
            return False
        return False

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`adj = [set() for _ in range(n + 1)]` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 14 行 `return True`；第 18 行 `return True` |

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
    A["读题：添加边使所有节点度数都为偶数"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

