---
title: "2368. 受限条件下可到达节点的数目"
problem_id: "2368"
slug: "reachable-nodes-with-restrictions"
difficulty: "中等"
category: "图论"
tags: ["树", "深度优先搜索", "广度优先搜索", "并查集", "图", "数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/reachable-nodes-with-restrictions/"
generated: "2026-12-04"
---

# 2368. 受限条件下可到达节点的数目

> **难度**：中等　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 并查集 · 图 · 数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/reachable-nodes-with-restrictions/)

## 一、题意与约束

现有一棵由 `n` 个节点组成的无向树，节点编号从 `0` 到 `n - 1` ，共有 `n - 1` 条边。

给你一个二维整数数组 `edges` ，长度为 `n - 1` ，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示树中节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间存在一条边。另给你一个整数数组 `restricted` 表示 <strong>受限</strong> 节点。

在不访问受限节点的前提下，返回你可以从节点<em></em>`0`<em></em>到达的 <strong>最多</strong> 节点数目<em>。</em>

注意，节点 `0` <strong>不</strong> 会标记为受限节点。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/06/15/ex1drawio.png)

```
输入：n = 7, edges = [[0,1],[1,2],[3,1],[4,0],[0,5],[5,6]], restricted = [4,5]
输出：4
解释：上图所示正是这棵树。
在不访问受限节点的前提下，只有节点 [0,1,2,3] 可以从节点 0 到达。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/06/15/ex2drawio.png)

```
输入：n = 7, edges = [[0,1],[0,2],[0,5],[0,4],[3,2],[6,5]], restricted = [4,2,1]
输出：3
解释：上图所示正是这棵树。
在不访问受限节点的前提下，只有节点 [0,5,6] 可以从节点 0 到达。
```

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `a<sub>i</sub>!= b<sub>i</sub>`

- `edges` 表示一棵有效的树

- `1 <= restricted.length < n`

- `1 <= restricted[i] < n`

- `restricted` 中的所有值 <strong>互不相同</strong>

## 二、思考过程

先抓住题目的对象与目标：**受限条件下可到达节点的数目**。它被标记为「树、深度优先搜索、广度优先搜索、并查集」，难度为「中等」。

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
from collections import defaultdict

class Solution:
    def reachableNodes(self, n, edges, restricted):
        adj = defaultdict(list)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        rest = set(restricted)
        seen = {0}
        q = [0]
        while q:
            u = q.pop()
            for v in adj[u]:
                if v not in rest and v not in seen:
                    seen.add(v)
                    q.append(v)
        return len(seen)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`for a, b in edges:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 18 行 `return len(seen)` |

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
    A["读题：受限条件下可到达节点的数目"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

