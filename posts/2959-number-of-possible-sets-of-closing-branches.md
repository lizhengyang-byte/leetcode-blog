---
title: "2959. 关闭分部的可行集合数目"
problem_id: "2959"
slug: "number-of-possible-sets-of-closing-branches"
difficulty: "困难"
category: "图论"
tags: ["位运算", "图", "枚举", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-possible-sets-of-closing-branches/"
generated: "2026-12-04"
---

# 2959. 关闭分部的可行集合数目

> **难度**：困难　**主题**：位运算 · 图 · 枚举 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-possible-sets-of-closing-branches/)

## 一、题意与约束

一个公司在全国有 `n` 个分部，它们之间有的有道路连接。一开始，所有分部通过这些道路两两之间互相可以到达。

公司意识到在分部之间旅行花费了太多时间，所以它们决定关闭一些分部（<strong>也可能不关闭任何分部</strong>），同时保证剩下的分部之间两两互相可以到达且最远距离不超过 `maxDistance` 。

两个分部之间的 <strong>距离</strong> 是通过道路长度之和的 <strong>最小值</strong> 。

给你整数 `n` ，`maxDistance` 和下标从 <strong>0</strong> 开始的二维整数数组 `roads` ，其中 `roads[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]` 表示一条从 `u<sub>i</sub>` 到 `v<sub>i</sub>` 长度为 `w<sub>i</sub>`的 <strong>无向</strong> 道路。

请你返回关闭分部的可行方案数目，满足每个方案里剩余分部之间的最远距离不超过<em></em>`maxDistance`。

<strong>注意</strong>，关闭一个分部后，与之相连的所有道路不可通行。

<strong>注意</strong>，两个分部之间可能会有多条道路。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/11/08/example11.png)

```
输入：n = 3, maxDistance = 5, roads = [[0,1,2],[1,2,10],[0,2,10]]
输出：5
解释：可行的关闭分部方案有：
- 关闭分部集合 [2] ，剩余分部为 [0,1] ，它们之间的距离为 2 。
- 关闭分部集合 [0,1] ，剩余分部为 [2] 。
- 关闭分部集合 [1,2] ，剩余分部为 [0] 。
- 关闭分部集合 [0,2] ，剩余分部为 [1] 。
- 关闭分部集合 [0,1,2] ，关闭后没有剩余分部。
总共有 5 种可行的关闭方案。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/11/08/example22.png)

```
输入：n = 3, maxDistance = 5, roads = [[0,1,20],[0,1,10],[1,2,2],[0,2,2]]
输出：7
解释：可行的关闭分部方案有：
- 关闭分部集合 [] ，剩余分部为 [0,1,2] ，它们之间的最远距离为 4 。
- 关闭分部集合 [0] ，剩余分部为 [1,2] ，它们之间的距离为 2 。
- 关闭分部集合 [1] ，剩余分部为 [0,2] ，它们之间的距离为 2 。
- 关闭分部集合 [0,1] ，剩余分部为 [2] 。
- 关闭分部集合 [1,2] ，剩余分部为 [0] 。
- 关闭分部集合 [0,2] ，剩余分部为 [1] 。
- 关闭分部集合 [0,1,2] ，关闭后没有剩余分部。
总共有 7 种可行的关闭方案。
```

<strong>示例 3：</strong>

```
输入：n = 1, maxDistance = 10, roads = []
输出：2
解释：可行的关闭分部方案有：
- 关闭分部集合 [] ，剩余分部为 [0] 。
- 关闭分部集合 [0] ，关闭后没有剩余分部。
总共有 2 种可行的关闭方案。
```

<strong>提示：</strong>

- `1 <= n <= 10`

- `1 <= maxDistance <= 10⁵`

- `0 <= roads.length <= 1000`

- `roads[i].length == 3`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `1 <= w<sub>i</sub><= 1000`

- 一开始所有分部之间通过道路互相可以到达。

## 二、思考过程

先抓住题目的对象与目标：**关闭分部的可行集合数目**。它被标记为「位运算、图、枚举、最短路」，难度为「困难」。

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
    def numberOfSets(self, n: int, maxDistance: int, roads: List[List[int]]) -> int:
        INF=10**18
        ans=0
        for mask in range(1<<n):
            keep=[i for i in range(n) if mask>>i&1]
            if len(keep)<=1:
                ans+=1; continue
            dist=[[INF]*n for _ in range(n)]
            for i in keep: dist[i][i]=0
            for u,v,w in roads:
                if (mask>>u&1) and (mask>>v&1):
                    if w<dist[u][v]: dist[u][v]=dist[v][u]=w
            for k in keep:
                dk=dist[k]
                for i in keep:
                    dik=dist[i][k]
                    if dik>=INF: continue
                    di=dist[i]
                    for j in keep:
                        nd=dik+dk[j]
                        if nd<di[j]: di[j]=nd
            ok=True
            for i in keep:
                for j in keep:
                    if dist[i][j]>maxDistance: ok=False; break
                if not ok: break
            if ok: ans+=1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 7 行：`for mask in range(1<<n):` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 31 行 `return ans` |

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
    A["读题：关闭分部的可行集合数目"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

