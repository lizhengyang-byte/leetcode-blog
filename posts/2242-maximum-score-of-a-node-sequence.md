---
title: "2242. 节点序列的最大得分"
problem_id: "2242"
slug: "maximum-score-of-a-node-sequence"
difficulty: "困难"
category: "图论"
tags: ["图", "数组", "枚举", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-score-of-a-node-sequence/"
generated: "2026-12-05"
---

# 2242. 节点序列的最大得分

> **难度**：困难　**主题**：图 · 数组 · 枚举 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-score-of-a-node-sequence/)

## 一、题意与约束

给你一个 `n` 个节点的 <strong>无向图</strong> ，节点编号为 `0` 到 `n - 1` 。

给你一个下标从 <strong>0</strong> 开始的整数数组 `scores` ，其中 `scores[i]` 是第 `i` 个节点的分数。同时给你一个二维整数数组 `edges` ，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` ，表示节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间有一条 <strong>无向</strong> 边。

一个合法的节点序列如果满足以下条件，我们称它是 <strong>合法的</strong> ：

- 序列中每 <strong>相邻</strong> 节点之间有边相连。

- 序列中没有节点出现超过一次。

节点序列的分数定义为序列中节点分数之 <strong>和</strong> 。

请你返回一个长度为 `4` 的合法节点序列的最大分数。如果不存在这样的序列，请你返回 `-1` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/04/15/ex1new3.png)

```
输入：scores = [5,2,9,8,4], edges = [[0,1],[1,2],[2,3],[0,2],[1,3],[2,4]]
输出：24
解释：上图为输入的图，节点序列为 [0,1,2,3] 。
节点序列的分数为 5 + 2 + 9 + 8 = 24 。
观察可知，没有其他节点序列得分和超过 24 。
注意节点序列 [3,1,2,0] 和 [1,0,2,3] 也是合法的，且分数为 24 。
序列 [0,3,2,4] 不是合法的，因为没有边连接节点 0 和 3 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/03/17/ex2.png)

```
输入：scores = [9,20,6,4,11,12], edges = [[0,3],[5,3],[2,4],[1,3]]
输出：-1
解释：上图为输入的图。
没有长度为 4 的合法序列，所以我们返回 -1 。
```

<strong>提示：</strong>

- `n == scores.length`

- `4 <= n <= 5 * 10⁴`

- `1 <= scores[i] <= 10⁸`

- `0 <= edges.length <= 5 * 10⁴`

- `edges[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub><= n - 1`

- `a<sub>i</sub>!= b<sub>i</sub>`

- 不会有重边。

## 二、思考过程

先抓住题目的对象与目标：**节点序列的最大得分**。它被标记为「图、数组、枚举、排序」，难度为「困难」。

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
    def maximumScore(self, scores: list[int], edges: list[list[int]]) -> int:
        n = len(scores)
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        top = []
        for i in range(n):
            lst = adj[i]
            if len(lst) > 3:
                lst.sort(key=lambda x: -scores[x])
                lst = lst[:3]
            else:
                lst = sorted(lst, key=lambda x: -scores[x])
            top.append(lst)
        ans = -1
        for u, v in edges:
            su = scores[u]
            sv = scores[v]
            for a in top[u]:
                if a == v:
                    continue
                sa = scores[a]
                for b in top[v]:
                    if b == u or b == a:
                        continue
                    t = su + sv + sa + scores[b]
                    if t > ans:
                        ans = t
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 5 行：`adj = [[] for _ in range(n)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 32 行 `return ans` |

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
    A["读题：节点序列的最大得分"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

