---
title: "2359. 找到离给定两个节点最近的节点"
problem_id: "2359"
slug: "find-closest-node-to-given-two-nodes"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "图"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-closest-node-to-given-two-nodes/"
generated: "2026-12-04"
---

# 2359. 找到离给定两个节点最近的节点

> **难度**：中等　**主题**：深度优先搜索 · 图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-closest-node-to-given-two-nodes/)

## 一、题意与约束

给你一个 `n` 个节点的 <strong>有向图</strong> ，节点编号为 `0` 到 `n - 1` ，每个节点 <strong>至多</strong> 有一条出边。

有向图用大小为 `n` 下标从 <strong>0</strong> 开始的数组 `edges` 表示，表示节点 `i` 有一条有向边指向 `edges[i]` 。如果节点 `i` 没有出边，那么 `edges[i] == -1` 。

同时给你两个节点 `node1` 和 `node2` 。

请你返回一个从 `node1` 和 `node2` 都能到达节点的编号，使节点 `node1` 和节点 `node2` 到这个节点的距离 <strong>较大值最小化</strong>。如果有多个答案，请返回 <strong>最小</strong> 的节点编号。如果答案不存在，返回 `-1` 。

注意 `edges` 可能包含环。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/06/07/graph4drawio-2.png)

```
输入：edges = [2,2,3,-1], node1 = 0, node2 = 1
输出：2
解释：从节点 0 到节点 2 的距离为 1 ，从节点 1 到节点 2 的距离为 1 。
两个距离的较大值为 1 。我们无法得到一个比 1 更小的较大值，所以我们返回节点 2 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/06/07/graph4drawio-4.png)

```
输入：edges = [1,2,-1], node1 = 0, node2 = 2
输出：2
解释：节点 0 到节点 2 的距离为 2 ，节点 2 到它自己的距离为 0 。
两个距离的较大值为 2 。我们无法得到一个比 2 更小的较大值，所以我们返回节点 2 。
```

<strong>提示：</strong>

- `n == edges.length`

- `2 <= n <= 10⁵`

- `-1 <= edges[i] < n`

- `edges[i] != i`

- `0 <= node1, node2 < n`

## 二、思考过程

先抓住题目的对象与目标：**找到离给定两个节点最近的节点**。它被标记为「深度优先搜索、图」，难度为「中等」。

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
    def closestMeetingNode(self, edges, node1, node2):
        def dists(node):
            d = {}
            cur = node
            step = 0
            while cur != -1 and cur not in d:
                d[cur] = step
                cur = edges[cur]
                step += 1
            return d

        d1 = dists(node1)
        d2 = dists(node2)
        best = -1
        bd = 10**18
        for v in d1:
            if v in d2:
                m = max(d1[v], d2[v])
                if m < bd or (m == bd and v < best):
                    bd = m
                    best = v
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 7 行：`while cur != -1 and cur not in d:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 11 行 `return d`；第 23 行 `return best` |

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
    A["读题：找到离给定两个节点最近的节点"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

