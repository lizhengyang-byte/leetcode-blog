---
title: "3108. 带权图里旅途的最小代价"
problem_id: "3108"
slug: "minimum-cost-walk-in-weighted-graph"
difficulty: "困难"
category: "图论"
tags: ["位运算", "并查集", "图", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-walk-in-weighted-graph/"
generated: "2026-12-05"
---

# 3108. 带权图里旅途的最小代价

> **难度**：困难　**主题**：位运算 · 并查集 · 图 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-walk-in-weighted-graph/)

## 一、题意与约束

给你一个 `n` 个节点的带权无向图，节点编号为 `0` 到 `n - 1` 。

给你一个整数 `n` 和一个数组 `edges` ，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间有一条权值为 `w<sub>i</sub>` 的无向边。

在图中，一趟旅途包含一系列节点和边。旅途开始和结束点都是图中的节点，且图中存在连接旅途中相邻节点的边。注意，一趟旅途可能访问同一条边或者同一个节点多次。

如果旅途开始于节点 `u` ，结束于节点 `v` ，我们定义这一趟旅途的 <strong>代价</strong> 是经过的边权按位与 `AND` 的结果。换句话说，如果经过的边对应的边权为 `w<sub>0</sub>, w<sub>1</sub>, w<sub>2</sub>, ..., w<sub>k</sub>` ，那么代价为`w<sub>0</sub>& w<sub>1</sub>& w<sub>2</sub>& ... & w<sub>k</sub>` ，其中 `&` 表示按位与 `AND` 操作。

给你一个二维数组 `query` ，其中 `query[i] = [s<sub>i</sub>, t<sub>i</sub>]` 。对于每一个查询，你需要找出从节点开始 `s<sub>i</sub>` ，在节点 `t<sub>i</sub>` 处结束的旅途的最小代价。如果不存在这样的旅途，答案为 `-1` 。

返回数组<em></em>`answer` ，其中<em></em>`answer[i]`<em></em>表示对于查询 `i` 的 <strong>最小</strong> 旅途代价。

<strong>示例 1：</strong>

<strong>输入：</strong>n = 5, edges = [[0,1,7],[1,3,7],[1,2,1]], query = [[0,3],[3,4]]

<strong>输出：</strong>[1,-1]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/01/31/q4_example1-1.png)

第一个查询想要得到代价为 1 的旅途，我们依次访问：`0->1`（边权为 7 ）`1->2` （边权为 1 ）`2->1`（边权为 1 ）`1->3` （边权为 7 ）。

第二个查询中，无法从节点 3 到节点 4 ，所以答案为 -1 。

<strong>示例 2：</strong>

<strong>输入：</strong>n = 3, edges = [[0,2,7],[0,1,15],[1,2,6],[1,2,1]], query = [[1,2]]

<strong>输出：</strong>[0]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/01/31/q4_example2e.png)

第一个查询想要得到代价为 0 的旅途，我们依次访问：`1->2`（边权为 1 ），`2->1`（边权 为 6 ），`1->2`（边权为 1 ）。

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `0 <= edges.length <= 10⁵`

- `edges[i].length == 3`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `0 <= w<sub>i</sub><= 10⁵`

- `1 <= query.length <= 10⁵`

- `query[i].length == 2`

- `0 <= s<sub>i</sub>, t<sub>i</sub><= n - 1`

## 二、思考过程

先抓住题目的对象与目标：**带权图里旅途的最小代价**。它被标记为「位运算、并查集、图、数组」，难度为「困难」。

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
    def minimumCost(self, n: int, edges: List[List[int]], query: List[List[int]]) -> List[int]:
        par = list(range(n))
        andv = [-1] * n
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        for u, v, w in edges:
            ru, rv = find(u), find(v)
            if ru != rv:
                par[ru] = rv
                andv[rv] = andv[ru] & andv[rv] & w
            else:
                andv[ru] &= w
        res = []
        for u, v in query:
            if u == v:
                res.append(0)
            elif find(u) == find(v):
                res.append(andv[find(u)])
            else:
                res.append(-1)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 7 行：`while par[x] != x:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return x`；第 26 行 `return res` |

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
    A["读题：带权图里旅途的最小代价"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

