---
title: "1697. 检查边长度限制的路径是否存在"
problem_id: "1697"
slug: "checking-existence-of-edge-length-limited-paths"
difficulty: "困难"
category: "图论"
tags: ["并查集", "图", "数组", "双指针", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/checking-existence-of-edge-length-limited-paths/"
generated: "2026-12-05"
---

# 1697. 检查边长度限制的路径是否存在

> **难度**：困难　**主题**：并查集 · 图 · 数组 · 双指针 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/checking-existence-of-edge-length-limited-paths/)

## 一、题意与约束

给你一个 `n` 个点组成的无向图边集 `edgeList` ，其中 `edgeList[i] = [u<sub>i</sub>, v<sub>i</sub>, dis<sub>i</sub>]` 表示点 `u<sub>i</sub>` 和点 `v<sub>i</sub>` 之间有一条长度为 `dis<sub>i</sub>` 的边。请注意，两个点之间可能有 <strong>超过一条边</strong>。

给你一个查询数组`queries` ，其中 `queries[j] = [p<sub>j</sub>, q<sub>j</sub>, limit<sub>j</sub>]` ，你的任务是对于每个查询 `queries[j]` ，判断是否存在从 `p<sub>j</sub>` 到 `q<sub>j</sub>`<sub></sub>的路径，且这条路径上的每一条边都 <strong>严格小于</strong> `limit<sub>j</sub>` 。

请你返回一个 <strong>布尔数组</strong><em></em>`answer`<em></em>，其中<em></em>`answer.length == queries.length` ，当 `queries[j]` 的查询结果为 `true` 时， `answer` 第<em></em>`j` 个值为<em></em>`true`<em></em>，否则为 `false` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/12/19/h.png)

```
输入：n = 3, edgeList = [[0,1,2],[1,2,4],[2,0,8],[1,0,16]], queries = [[0,1,2],[0,2,5]]
输出：[false,true]
解释：上图为给定的输入数据。注意到 0 和 1 之间有两条重边，分别为 2 和 16 。
对于第一个查询，0 和 1 之间没有小于 2 的边，所以我们返回 false 。
对于第二个查询，有一条路径（0 -> 1 -> 2）两条边都小于 5 ，所以这个查询我们返回 true 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/12/19/q.png)

```
输入：n = 5, edgeList = [[0,1,10],[1,2,5],[2,3,9],[3,4,13]], queries = [[0,4,14],[1,4,13]]
输出：[true,false]
解释：上图为给定数据。
```

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `1 <= edgeList.length, queries.length <= 10⁵`

- `edgeList[i].length == 3`

- `queries[j].length == 3`

- `0 <= u<sub>i</sub>, v<sub>i</sub>, p<sub>j</sub>, q<sub>j</sub><= n - 1`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `p<sub>j</sub>!= q<sub>j</sub>`

- `1 <= dis<sub>i</sub>, limit<sub>j</sub><= 10⁹`

- 两个点之间可能有 <strong>多条</strong> 边。

## 二、思考过程

先抓住题目的对象与目标：**检查边长度限制的路径是否存在**。它被标记为「并查集、图、数组、双指针」，难度为「困难」。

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
    def distanceLimitedPathsExist(self, n, edgeList, queries):
        parent = list(range(n))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        edges = sorted(edgeList, key=lambda e: e[2])
        order = sorted(range(len(queries)), key=lambda i: queries[i][2])
        ans = [False] * len(queries)
        ei = 0
        for qi in order:
            p, q, lim = queries[qi]
            while ei < len(edges) and edges[ei][2] < lim:
                a, b, _ = edges[ei]
                ra, rb = find(a), find(b)
                if ra != rb:
                    parent[ra] = rb
                ei += 1
            ans[qi] = find(p) == find(q)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`while parent[x] != x:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return x`；第 22 行 `return ans` |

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
    A["读题：检查边长度限制的路径是否存在"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

