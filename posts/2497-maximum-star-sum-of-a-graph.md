---
title: "2497. 图中最大星和"
problem_id: "2497"
slug: "maximum-star-sum-of-a-graph"
difficulty: "中等"
category: "图论"
tags: ["贪心", "图", "数组", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-star-sum-of-a-graph/"
generated: "2026-12-05"
---

# 2497. 图中最大星和

> **难度**：中等　**主题**：贪心 · 图 · 数组 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-star-sum-of-a-graph/)

## 一、题意与约束

给你一个 `n` 个点的无向图，节点从 `0` 到 `n - 1` 编号。给你一个长度为 `n` 下标从 <strong>0</strong> 开始的整数数组 `vals` ，其中 `vals[i]` 表示第 `i` 个节点的值。

同时给你一个二维整数数组 `edges` ，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间有一条双向边。

<strong>星图</strong> 是给定图中的一个子图，它包含一个中心节点和 `0` 个或更多个邻居。换言之，星图是给定图中一个边的子集，且这些边都有一个公共节点。

下图分别展示了有 `3` 个和 `4` 个邻居的星图，蓝色节点为中心节点。

![题面示意图](https://assets.leetcode.com/uploads/2022/11/07/max-star-sum-descdrawio.png)

<strong>星和</strong> 定义为星图中所有节点值的和。

给你一个整数 `k` ，请你返回 <strong>至多</strong> 包含 `k` 条边的星图中的 <strong>最大星和</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/11/07/max-star-sum-example1drawio.png)

```
输入：vals = [1,2,3,4,10,-10,-20], edges = [[0,1],[1,2],[1,3],[3,4],[3,5],[3,6]], k = 2
输出：16
解释：上图展示了输入示例。
最大星和对应的星图在上图中用蓝色标出。中心节点是 3 ，星图中还包含邻居 1 和 4 。
无法得到一个和大于 16 且边数不超过 2 的星图。
```

<strong>示例 2：</strong>

```
输入：vals = [-5], edges = [], k = 0
输出：-5
解释：只有一个星图，就是节点 0 自己。
所以我们返回 -5 。
```

<strong>提示：</strong>

- `n == vals.length`

- `1 <= n <= 10⁵`

- `-10⁴<= vals[i] <= 10⁴`

- `0 <= edges.length <= min(n * (n - 1) / 2``, 10⁵)`

- `edges[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub><= n - 1`

- `a<sub>i</sub>!= b<sub>i</sub>`

- `0 <= k <= n - 1`

## 二、思考过程

先抓住题目的对象与目标：**图中最大星和**。它被标记为「贪心、图、数组、排序」，难度为「中等」。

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
    def maxStarSum(self, vals, edges, k):
        adj={}
        for a,b in edges:
            adj.setdefault(a,[]).append(vals[b])
            adj.setdefault(b,[]).append(vals[a])
        best=-10**9
        for i,v in enumerate(vals):
            ns=sorted(adj.get(i,[]), reverse=True)
            tot=v
            for x in ns[:k]:
                if x>0: tot+=x
                else: break
            best=max(best,tot)
        return best
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 4 行：`for a,b in edges:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 15 行 `return best` |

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
    A["读题：图中最大星和"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

