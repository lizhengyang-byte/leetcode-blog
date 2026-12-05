---
title: "2924. 找到冠军 II"
problem_id: "2924"
slug: "find-champion-ii"
difficulty: "中等"
category: "图论"
tags: ["图"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-champion-ii/"
generated: "2026-12-05"
---

# 2924. 找到冠军 II

> **难度**：中等　**主题**：图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-champion-ii/)

## 一、题意与约束

一场比赛中共有 `n` 支队伍，按从 `0` 到 `n - 1` 编号。每支队伍也是 <strong>有向无环图（DAG）</strong> 上的一个节点。

给你一个整数 `n` 和一个下标从 <strong>0</strong> 开始、长度为 `m` 的二维整数数组 `edges` 表示这个有向无环图，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示图中存在一条从 `u<sub>i</sub>` 队到 `v<sub>i</sub>` 队的有向边。

从 `a` 队到 `b` 队的有向边意味着 `a` 队比 `b` 队 <strong>强</strong> ，也就是 `b` 队比 `a` 队 <strong>弱</strong> 。

在这场比赛中，如果不存在某支强于 `a` 队的队伍，则认为 `a` 队将会是 <strong>冠军</strong> 。

如果这场比赛存在 <strong>唯一</strong> 一个冠军，则返回将会成为冠军的队伍。否则，返回<em></em>`-1`<em>。</em>

<strong>注意</strong>

- <strong>环</strong> 是形如 `a<sub>1</sub>, a<sub>2</sub>, ..., a<sub>n</sub>, a<sub>n+1</sub>` 的一个序列，且满足：节点 `a<sub>1</sub>` 与节点 `a<sub>n+1</sub>` 是同一个节点；节点 `a<sub>1</sub>, a<sub>2</sub>, ..., a<sub>n</sub>` 互不相同；对于范围 `[1, n]` 中的每个 `i` ，均存在一条从节点 `a<sub>i</sub>` 到节点 `a<sub>i+1</sub>` 的有向边。

- <strong>有向无环图</strong> 是不存在任何环的有向图。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/10/19/graph-3.png)

```
输入：n = 3, edges = [[0,1],[1,2]]
输出：0
解释：1 队比 0 队弱。2 队比 1 队弱。所以冠军是 0 队。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/10/19/graph-4.png)

```
输入：n = 4, edges = [[0,2],[1,3],[1,2]]
输出：-1
解释：2 队比 0 队和 1 队弱。3 队比 1 队弱。但是 1 队和 0 队之间不存在强弱对比。所以答案是 -1 。
```

<strong>提示：</strong>

- `1 <= n <= 100`

- `m == edges.length`

- `0 <= m <= n * (n - 1) / 2`

- `edges[i].length == 2`

- `0 <= edge[i][j] <= n - 1`

- `edges[i][0] != edges[i][1]`

- 生成的输入满足：如果 `a` 队比 `b` 队强，就不存在 `b` 队比 `a` 队强

- 生成的输入满足：如果 `a` 队比 `b` 队强，`b` 队比 `c` 队强，那么 `a` 队比 `c` 队强

## 二、思考过程

先抓住题目的对象与目标：**找到冠军 II**。它被标记为「图」，难度为「中等」。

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
    def findChampion(self, n, edges):
        indeg=[0]*(n)
        for a,b in edges: indeg[b]+=1
        c=[i for i in range(n) if indeg[i]==0]
        return c[0] if len(c)==1 else -1
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`for a,b in edges: indeg[b]+=1` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return c[0] if len(c)==1 else -1` |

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
    A["读题：找到冠军 II"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

