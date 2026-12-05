---
title: "1782. 统计点对的数目"
problem_id: "1782"
slug: "count-pairs-of-nodes"
difficulty: "困难"
category: "图论"
tags: ["图", "数组", "哈希表", "双指针", "二分查找", "计数", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-pairs-of-nodes/"
generated: "2026-12-05"
---

# 1782. 统计点对的数目

> **难度**：困难　**主题**：图 · 数组 · 哈希表 · 双指针 · 二分查找 · 计数 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-pairs-of-nodes/)

## 一、题意与约束

给你一个无向图，无向图由整数 `n` ，表示图中节点的数目，和 `edges` 组成，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示 `u<sub>i</sub>` 和 `v<sub>i</sub>`<sub></sub>之间有一条无向边。同时给你一个代表查询的整数数组 `queries` 。

第 `j` 个查询的答案是满足如下条件的点对 `(a, b)` 的数目：

- `a < b`

- `cnt` 是与 `a` <strong>或者</strong>`b` 相连的边的数目，且 `cnt` <strong>严格大于</strong>`queries[j]` 。

请你返回一个数组 `answers` ，其中 `answers.length == queries.length` 且 `answers[j]` 是第 `j` 个查询的答案。

请注意，图中可能会有 <strong>多重边</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://pic.leetcode.cn/1692844033-Kvxjvr-image.png)

```
输入：n = 4, edges = [[1,2],[2,4],[1,3],[2,3],[2,1]], queries = [2,3]
输出：[6,5]
解释：每个点对中，与至少一个点相连的边的数目如上图所示。
answers[0] = 6。所有的点对(a, b)中边数和都大于2，故有6个；
answers[1] = 5。所有的点对(a, b)中除了(3,4)边数等于3，其它点对边数和都大于3，故有5个。
```

<strong>示例 2：</strong>

```
输入：n = 5, edges = [[1,5],[1,5],[3,4],[2,5],[1,3],[5,1],[2,3],[2,5]], queries = [1,2,3,4,5]
输出：[10,10,9,8,6]
```

<strong>提示：</strong>

- `2 <= n <= 2 * 10⁴`

- `1 <= edges.length <= 10⁵`

- `1 <= u<sub>i</sub>, v<sub>i</sub><= n`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `1 <= queries.length <= 20`

- `0 <= queries[j] < edges.length`

## 二、思考过程

先抓住题目的对象与目标：**统计点对的数目**。它被标记为「图、数组、哈希表、双指针」，难度为「困难」。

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
    def countPairs(self, n, edges, queries):
        from collections import Counter
        deg = [0] * n
        ecnt = Counter()
        for u, v in edges:
            u -= 1
            v -= 1
            deg[u] += 1
            deg[v] += 1
            if u > v:
                u, v = v, u
            ecnt[(u, v)] += 1
        arr = sorted(deg)
        res = []
        for q in queries:
            i, j = 0, n - 1
            le = 0
            while i < j:
                if arr[i] + arr[j] <= q:
                    le += j - i
                    i += 1
                else:
                    j -= 1
            cnt = n * (n - 1) // 2 - le
            bad = 0
            for (u, v), c in ecnt.items():
                sm = deg[u] + deg[v]
                if sm > q and sm - c <= q:
                    bad += 1
            res.append(cnt - bad)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for u, v in edges:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 32 行 `return res` |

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
    A["读题：统计点对的数目"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

