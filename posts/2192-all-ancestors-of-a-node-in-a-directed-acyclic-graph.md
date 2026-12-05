---
title: "2192. 有向无环图中一个节点的所有祖先"
problem_id: "2192"
slug: "all-ancestors-of-a-node-in-a-directed-acyclic-graph"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "图", "拓扑排序", "有向无环图"]
language: "Python 3"
source: "https://leetcode.cn/problems/all-ancestors-of-a-node-in-a-directed-acyclic-graph/"
generated: "2026-12-05"
---

# 2192. 有向无环图中一个节点的所有祖先

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 图 · 拓扑排序 · 有向无环图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/all-ancestors-of-a-node-in-a-directed-acyclic-graph/)

## 一、题意与约束

给你一个正整数 `n` ，它表示一个 <strong>有向无环图</strong> 中节点的数目，节点编号为 `0` 到 `n - 1` （包括两者）。

给你一个二维整数数组 `edges` ，其中 `edges[i] = [from<sub>i</sub>, to<sub>i</sub>]` 表示图中一条从 `from<sub>i</sub>` 到 `to<sub>i</sub>` 的单向边。

请你返回一个数组 `answer`，其中<em></em>`answer[i]`是第 `i` 个节点的所有 <strong>祖先</strong> ，这些祖先节点 <strong>升序</strong> 排序。

如果 `u` 通过一系列边，能够到达 `v` ，那么我们称节点 `u` 是节点 `v` 的 <strong>祖先</strong> 节点。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2019/12/12/e1.png)

```
输入：n = 8, edgeList = [[0,3],[0,4],[1,3],[2,4],[2,7],[3,5],[3,6],[3,7],[4,6]]
输出：[[],[],[],[0,1],[0,2],[0,1,3],[0,1,2,3,4],[0,1,2,3]]
解释：
上图为输入所对应的图。
- 节点 0 ，1 和 2 没有任何祖先。
- 节点 3 有 2 个祖先 0 和 1 。
- 节点 4 有 2 个祖先 0 和 2 。
- 节点 5 有 3 个祖先 0 ，1 和 3 。
- 节点 6 有 5 个祖先 0 ，1 ，2 ，3 和 4 。
- 节点 7 有 4 个祖先 0 ，1 ，2 和 3 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2019/12/12/e2.png)

```
输入：n = 5, edgeList = [[0,1],[0,2],[0,3],[0,4],[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
输出：[[],[0],[0,1],[0,1,2],[0,1,2,3]]
解释：
上图为输入所对应的图。
- 节点 0 没有任何祖先。
- 节点 1 有 1 个祖先 0 。
- 节点 2 有 2 个祖先 0 和 1 。
- 节点 3 有 3 个祖先 0 ，1 和 2 。
- 节点 4 有 4 个祖先 0 ，1 ，2 和 3 。
```

<strong>提示：</strong>

- `1 <= n <= 1000`

- `0 <= edges.length <= min(2000, n * (n - 1) / 2)`

- `edges[i].length == 2`

- `0 <= from<sub>i</sub>, to<sub>i</sub><= n - 1`

- `from<sub>i</sub>!= to<sub>i</sub>`

- 图中不会有重边。

- 图是 <strong>有向</strong> 且 <strong>无环</strong> 的。

## 二、思考过程

先抓住题目的对象与目标：**有向无环图中一个节点的所有祖先**。它被标记为「深度优先搜索、广度优先搜索、图、拓扑排序」，难度为「中等」。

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
from collections import defaultdict, deque

class Solution:
    def getAncestors(self, n, edges):
        adj = defaultdict(list)
        indeg = [0] * n
        for u, v in edges:
            adj[u].append(v)
            indeg[v] += 1
        anc = [set() for _ in range(n)]
        q = deque(i for i in range(n) if indeg[i] == 0)
        while q:
            u = q.popleft()
            for v in adj[u]:
                anc[v].add(u)
                anc[v] |= anc[u]
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)
        return [sorted(s) for s in anc]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`for u, v in edges:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 20 行 `return [sorted(s) for s in anc]` |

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
    A["读题：有向无环图中一个节点的所有祖先"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

