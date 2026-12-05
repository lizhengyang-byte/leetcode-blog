---
title: "3311. 构造符合图结构的二维矩阵"
problem_id: "3311"
slug: "construct-2d-grid-matching-graph-layout"
difficulty: "困难"
category: "图论"
tags: ["图", "数组", "哈希表", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/construct-2d-grid-matching-graph-layout/"
generated: "2026-12-05"
---

# 3311. 构造符合图结构的二维矩阵

> **难度**：困难　**主题**：图 · 数组 · 哈希表 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/construct-2d-grid-matching-graph-layout/)

## 一、题意与约束

给你一个二维整数数组 `edges` ，它表示一棵 `n` 个节点的 <strong>无向</strong> 图，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间有一条边。

请你构造一个二维矩阵，满足以下条件：

- 矩阵中每个格子 <strong>一一对应</strong> 图中 `0` 到 `n - 1` 的所有节点。

- 矩阵中两个格子相邻（<strong>横</strong> 的或者 <strong>竖</strong> 的）<strong>当且仅当</strong> 它们对应的节点在 `edges` 中有边连接。

题目保证 `edges` 可以构造一个满足上述条件的二维矩阵。

请你返回一个符合上述要求的二维整数数组，如果存在多种答案，返回任意一个。

<strong>示例 1：</strong>

<strong>输入：</strong>n = 4, edges = [[0,1],[0,2],[1,3],[2,3]]

<strong>输出：</strong>[[3,1],[2,0]]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/08/11/screenshot-from-2024-08-11-14-07-59.png)

<strong>示例 2：</strong>

<strong>输入：</strong>n = 5, edges = [[0,1],[1,3],[2,3],[2,4]]

<strong>输出：</strong>[[4,2,3,1,0]]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/08/11/screenshot-from-2024-08-11-14-06-02.png)

<strong>示例 3：</strong>

<strong>输入：</strong>n = 9, edges = [[0,1],[0,4],[0,5],[1,7],[2,3],[2,4],[2,5],[3,6],[4,6],[4,7],[6,8],[7,8]]

<strong>输出：</strong>[[8,6,3],[7,4,2],[1,0,5]]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/08/11/screenshot-from-2024-08-11-14-06-38.png)

<strong>提示：</strong>

- `2 <= n <= 5 * 10⁴`

- `1 <= edges.length <= 10⁵`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]`

- `0 <= u<sub>i</sub>< v<sub>i</sub>< n`

- 图中的边互不相同。

- 输入保证 `edges` 可以形成一个符合上述条件的二维矩阵。

## 二、思考过程

先抓住题目的对象与目标：**构造符合图结构的二维矩阵**。它被标记为「图、数组、哈希表、矩阵」，难度为「困难」。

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
from collections import deque
class Solution:
    def constructGridLayout(self, n: int, edges: list[list[int]]) -> list[list[int]]:
        g=[[] for _ in range(n)]
        for u,v in edges:g[u].append(v);g[v].append(u)
        deg=[len(x) for x in g]
        if n==1:return [[0]]
        dc={d:deg.count(d) for d in range(5)}
        R=C=None
        for r in range(2,n+1):
            if n%r:continue
            c=n//r
            if c<2:continue
            if dc.get(4,0)==(r-2)*(c-2) and dc.get(3,0)==2*(r-2)+2*(c-2) and dc.get(2,0)==4:
                R,C=r,c;break
        if R is None:
            s=next((i for i in range(n) if deg[i]==1),0)
            path=[];prev=-1;cur=s
            while cur!=-1:
                path.append(cur)
                nx=-1
                for v in g[cur]:
                    if v!=prev:nx=v;break
                prev,cur=cur,nx
            return [path]
        corners=[i for i in range(n) if deg[i]==2]
        def bfs(s):
            d=[-1]*n;d[s]=0;q=deque([s])
            while q:
                u=q.popleft()
                for v in g[u]:
                    if d[v]<0:d[v]=d[u]+1;q.append(v)
            return d
        S=corners[0];dS=bfs(S)
        A=next(x for x in corners if x!=S and dS[x]==C-1)
        B=next(x for x in corners if x!=S and x!=A and dS[x]==R-1)
        dA=bfs(A);dB=bfs(B)
        grid=[[-1]*C for _ in range(R)]
        for v in range(n):
            r=(dS[v]-dB[v]+R-1)//2
            c=dS[v]-r
            if not(0<=r<R and 0<=c<C) or grid[r][c]!=-1:return []
            grid[r][c]=v
        return grid

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 15 处循环；首个循环在第 4 行：`g=[[] for _ in range(n)]` |
| 分支 | 12 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序；搜索函数展开状态空间 |
| 返回 | 第 7 行 `if n==1:return [[0]]`；第 25 行 `return [path]` |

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
    A["读题：构造符合图结构的二维矩阵"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

