---
title: "2603. 收集树中金币"
problem_id: "2603"
slug: "collect-coins-in-a-tree"
difficulty: "困难"
category: "图论"
tags: ["树", "图", "拓扑排序", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/collect-coins-in-a-tree/"
generated: "2026-12-04"
---

# 2603. 收集树中金币

> **难度**：困难　**主题**：树 · 图 · 拓扑排序 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/collect-coins-in-a-tree/)

## 一、题意与约束

给你一个 `n` 个节点的无向无根树，节点编号从 `0` 到 `n - 1` 。给你整数 `n` 和一个长度为 `n - 1` 的二维整数数组 `edges` ，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示树中节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间有一条边。再给你一个长度为 `n` 的数组 `coins` ，其中 `coins[i]` 可能为 `0` 也可能为 `1` ，`1` 表示节点 `i` 处有一个金币。

一开始，你需要选择树中任意一个节点出发。你可以执行下述操作任意次：

- 收集距离当前节点距离为 `2` 以内的所有金币，或者

- 移动到树中一个相邻节点。

你需要收集树中所有的金币，并且回到出发节点，请你返回最少经过的边数。

如果你多次经过一条边，每一次经过都会给答案加一。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/03/01/graph-2.png)

```
输入：coins = [1,0,0,0,0,1], edges = [[0,1],[1,2],[2,3],[3,4],[4,5]]
输出：2
解释：从节点 2 出发，收集节点 0 处的金币，移动到节点 3 ，收集节点 5 处的金币，然后移动回节点 2 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/03/02/graph-4.png)

```
输入：coins = [0,0,0,1,1,0,0,1], edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[5,6],[5,7]]
输出：2
解释：从节点 0 出发，收集节点 4 和 3 处的金币，移动到节点 2 处，收集节点 7 处的金币，移动回节点 0 。
```

<strong>提示：</strong>

- `n == coins.length`

- `1 <= n <= 3 * 10⁴`

- `0 <= coins[i] <= 1`

- `edges.length == n - 1`

- `edges[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `a<sub>i</sub>!= b<sub>i</sub>`

- `edges` 表示一棵合法的树。

## 二、思考过程

先抓住题目的对象与目标：**收集树中金币**。它被标记为「树、图、拓扑排序、数组」，难度为「困难」。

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
    def collectTheCoins(self, coins: List[int], edges: List[List[int]]) -> int:
        n = len(coins)
        if n == 1:
            return 0
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        par = [-1] * n
        par[0] = -2
        order = [0]
        for u in order:
            for v in adj[u]:
                if par[v] == -1:
                    par[v] = u
                    order.append(v)
        INF = 10 ** 12
        S0 = [INF] * n
        S1 = [INF] * n
        S2 = [INF] * n
        S3 = [INF] * n
        P0 = [INF] * n
        P1 = [INF] * n
        P2 = [INF] * n
        Z = [INF] * n
        for u in reversed(order):
            kids = [v for v in adj[u] if par[v] == u]
            s0 = 0
            for v in kids:
                t = S0[v] + 1
                if P0[v] < t:
                    t = P0[v]
                if P1[v] < t:
                    t = P1[v]
                if t >= INF:
                    s0 = INF
                    break
                s0 += t
                if s0 >= INF:
                    s0 = INF
                    break
            S0[u] = s0
            sumZ = 0
            infZ = 0
            vZ = -1
            sumP0 = 0
            infP0 = 0
            vP0 = -1
            sumP1 = 0
            infP1 = 0
            for v in kids:
                if Z[v] >= INF:
                    infZ += 1
                    vZ = v
                else:
                    sumZ += Z[v]
                if P0[v] >= INF:
                    infP0 += 1
                    vP0 = v
                else:
                    sumP0 += P0[v]
                if P1[v] >= INF:
                    infP1 += 1
                else:
                    sumP1 += P1[v]
            if infZ:
                Z[u] = INF
            else:
                base = 0 if coins[u] == 0 else INF
                Z[u] = base + sumZ if base < INF else INF
            if not kids:
                P0[u] = 0
                P1[u] = 0
                P2[u] = 0
                continue
            # S1: nearest T at distance 1 from u (child c in T)
            if infP0 == 0:
                best = INF
                for v in kids:
                    if S0[v] >= INF:
                        continue
                    d = S0[v] - P0[v]
                    if d < best:
                        best = d
                if best < INF:
                    S1[u] = sumP0 + best
            elif infP0 == 1:
                if S0[vP0] < INF:
                    S1[u] = sumP0 + S0[vP0]
            # S2: nearest T at distance 2
            if infZ == 0:
                best = INF
                for v in kids:
                    if S1[v] >= INF:
                        continue
                    d = S1[v] - Z[v]
                    if d < best:
                        best = d
                if best < INF:
                    S2[u] = sumZ + best
            elif infZ == 1:
                if S1[vZ] < INF:
                    S2[u] = sumZ + S1[vZ]
            # S3: nearest T at distance >=3, needs coins[u]==0
            if coins[u] == 0:
                if infZ == 0:
                    best = INF
                    for v in kids:
                        m = S2[v] if S2[v] < S3[v] else S3[v]
                        if m >= INF:
                            continue
                        d = m - Z[v]
                        if d < best:
                            best = d
                    if best < INF:
                        S3[u] = sumZ + best
                elif infZ == 1:
                    m = S2[vZ] if S2[vZ] < S3[vZ] else S3[vZ]
                    if m < INF:
                        S3[u] = sumZ + m
            P0[u] = sumZ if infZ == 0 else INF
            P1[u] = sumP0 if infP0 == 0 else INF
            P2[u] = sumP1 if infP1 == 0 else INF
        best = S0[0]
        for x in (S1[0], S2[0], S3[0]):
            if x < best:
                best = x
        if best >= INF:
            return 0
        return 2 * best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 12 处循环；首个循环在第 7 行：`adj = [[] for _ in range(n)]` |
| 分支 | 44 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return 0`；第 131 行 `return 0` |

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
    A["读题：收集树中金币"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

