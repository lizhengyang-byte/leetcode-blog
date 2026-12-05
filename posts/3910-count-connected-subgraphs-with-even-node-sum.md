---
title: "3910. 统计节点和为偶数的连通子图"
problem_id: "3910"
slug: "count-connected-subgraphs-with-even-node-sum"
difficulty: "困难"
category: "图论"
tags: ["位运算", "深度优先搜索", "广度优先搜索", "并查集", "图", "数组", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-connected-subgraphs-with-even-node-sum/"
generated: "2026-12-05"
---

# 3910. 统计节点和为偶数的连通子图

> **难度**：困难　**主题**：位运算 · 深度优先搜索 · 广度优先搜索 · 并查集 · 图 · 数组 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-connected-subgraphs-with-even-node-sum/)

## 一、题意与约束

给你一个无向图，有 `n` 个节点，编号从 0 到 `n - 1`。节点 `i` 的 <strong>值</strong> 为 `nums[i]`，可以是 0 或 1。图的边由一个二维数组 `edges` 给出，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和节点 `v<sub>i</sub>` 之间的一条边。

对于图中节点的 <strong>非空子集</strong> `s`，我们考虑由 `s` 生成的 <strong>诱导子图</strong> 如下：

- 我们只保留 `s` 中的节点。

- 我们只保留两个端点都在 `s` 中的边。

返回一个整数，表示图中满足以下条件的节点的 <strong>非空</strong> 子集 `s` 的数量：

- `s` 的 <strong>诱导子图</strong> 是 <strong>连通的</strong>。

- `s` 中节点 <strong>值</strong> 的 <strong>总和</strong> 是 <strong>偶数</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,0,1], edges = [[0,1],[1,2]]

<strong>输出：</strong> 2

<strong>解释：</strong>

| s | 是否连通？ | 节点值总和 | 和是否为偶数？ |
| --- | --- | --- | --- |
| [0] | 是 | 1 | 否 |
| [1] | 是 | 0 | 是 |
| [2] | 是 | 1 | 否 |
| [0,1] | 是 | 1 | 否 |
| [0,2] | 否，节点 0 和节点 2 不连通。 | 2 | 否 |
| [1,2] | 是 | 1 | 否 |
| [0,1,2] | 是 | 2 | 是 |

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1], edges = []

<strong>输出：</strong> 0

<strong>解释：</strong>

| s | 是否连通？ | 节点值总和 | 和是否为偶数？ |
| --- | --- | --- | --- |
| [0] | 是 | 1 | 否 |

<strong>提示：</strong>

- `1 <= n == nums.length <= 13`

- `nums[i]` 是 0 或 1。

- `0 <= edges.length <= n * (n - 1) / 2`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]`

- `0 <= u<sub>i</sub>< v<sub>i</sub>< n`

- 所有边都是 <strong>互不相同</strong> 的。

## 二、思考过程

先抓住题目的对象与目标：**统计节点和为偶数的连通子图**。它被标记为「位运算、深度优先搜索、广度优先搜索、并查集」，难度为「困难」。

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

class Solution:
    def evenSumSubgraphs(self, nums: List[int], edges: List[List[int]]) -> int:
        n = len(nums)
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        ans = 0
        for mask in range(1, 1 << n):
            nodes = [i for i in range(n) if mask >> i & 1]
            if sum(nums[i] for i in nodes) % 2:
                continue
            seen = {nodes[0]}
            stack = [nodes[0]]
            while stack:
                u = stack.pop()
                for v in adj[u]:
                    if mask >> v & 1 and v not in seen:
                        seen.add(v)
                        stack.append(v)
            if len(seen) == len(nodes):
                ans += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 6 行：`adj = [[] for _ in range(n)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；栈保存待处理状态 |
| 返回 | 第 25 行 `return ans` |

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
    A["读题：统计节点和为偶数的连通子图"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

