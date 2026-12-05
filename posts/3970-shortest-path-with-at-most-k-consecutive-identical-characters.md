---
title: "3970. 最多 K 个连续相同字符的最短路径"
problem_id: "3970"
slug: "shortest-path-with-at-most-k-consecutive-identical-characters"
difficulty: "中等"
category: "图论"
tags: ["图", "字符串", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/shortest-path-with-at-most-k-consecutive-identical-characters/"
generated: "2026-12-05"
---

# 3970. 最多 K 个连续相同字符的最短路径

> **难度**：中等　**主题**：图 · 字符串 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/shortest-path-with-at-most-k-consecutive-identical-characters/)

## 一、题意与约束

给你一个整数 `n`，表示一个<strong>有向加权</strong> 图中的节点数量，节点编号从 0 到 `n - 1`。该图由二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]` 表示一条从节点 `u<sub>i</sub>` 指向节点 `v<sub>i</sub>`、权重为 `w<sub>i</sub>` 的有向边。

另给定一个长度为 `n` 的字符串 `labels`，其中 `labels[i]` 是分配给节点 `i` 的字符，以及一个整数 `k`。

返回一条从节点 0 到节点 `n - 1` 的路径的<strong>最小</strong><strong>总边权</strong> ，并要求该路径上所有节点标签按顺序<strong>拼接</strong> 后，最多包含 `k` 个<strong>连续相同</strong> 字符。如果不存在有效路径，返回 `-1`。

<strong>注意：</strong>节点和边可能会被重复访问。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1,1],[1,2,1],[0,2,3]], labels = "aab", k = 1

<strong>输出：</strong> 3

<strong>解释：</strong>

从节点 0 到节点 2 的最优有效路径如下：

- 使用 `edges[2] = [0, 2, 3]` 到达节点 2，边权 `w<sub>i</sub>= 3`。

对应的标签拼接结果为 `"ab"`，满足最多有 `k = 1` 个连续相同字符。因此答案为 3。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1,1],[1,2,1],[0,2,3]], labels = "aab", k = 2

<strong>输出：</strong> 2

<strong>解释：</strong>

从节点 0 到节点 2 的最优有效路径如下：

- 使用 `edges[0] = [0, 1, 1]` 到达节点 1，边权 `w<sub>i</sub>= 1`。

- 使用 `edges[1] = [1, 2, 1]` 到达节点 2，边权 `w<sub>i</sub>= 1`。

对应的标签拼接结果为 `"aab"`，满足最多有 `k = 2` 个连续相同字符。因此答案为 2。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1,1],[1,2,1]], labels = "aaa", k = 2

<strong>输出：</strong> -1

<strong>解释：</strong>

不存在从节点 0 到节点 2 的有效路径，使其满足最多有 `k = 2` 个连续相同字符。因此答案为 `-1`。

<strong>提示：</strong>

- `1 <= n == labels.length <= 5 * 10⁴`

- `0 <= edges.length <= 5 * 10⁴`

- `edges[i] == [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `1 <= w<sub>i</sub><= 10⁴`

- `labels` 由小写英文字母组成

- `1 <= k <= 50`

## 二、思考过程

先抓住题目的对象与目标：**最多 K 个连续相同字符的最短路径**。它被标记为「图、字符串、最短路、堆」，难度为「中等」。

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

import heapq
import bisect

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], labels: str, k: int) -> int:
        if n == 1:
            return 0
        adj = [[] for _ in range(n)]
        for u, v, w in edges:
            adj[u].append((v, w))
        front = [[] for _ in range(n)]
        insert = None
        def try_insert(node, run, d):
            lst = front[node]
            i = bisect.bisect_right(lst, (run, float('inf')))
            if i > 0 and lst[i - 1][1] <= d:
                return False
            j = i
            while j < len(lst) and lst[j][1] >= d:
                j += 1
            if j > i:
                del lst[i:j]
            lst.insert(i, (run, d))
            return True
        try_insert(0, 1, 0)
        heap = [(0, 0, 1)]
        while heap:
            d, u, run = heapq.heappop(heap)
            lst = front[u]
            i = bisect.bisect_right(lst, (run, float('inf')))
            if i == 0 or lst[i - 1][1] < d:
                continue
            if u == n - 1:
                return d
            lu = labels[u]
            for v, w in adj[u]:
                nd = d + w
                if labels[v] == lu:
                    nr = run + 1
                    if nr > k:
                        continue
                else:
                    nr = 1
                if try_insert(v, nr, nd):
                    heapq.heappush(heap, (nd, v, nr))
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 9 行：`adj = [[] for _ in range(n)]` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 8 行 `return 0`；第 18 行 `return False` |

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
    A["读题：最多 K 个连续相同字符的最短路径"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

