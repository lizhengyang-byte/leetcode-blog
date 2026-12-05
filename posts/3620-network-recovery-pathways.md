---
title: "3620. 恢复网络路径"
problem_id: "3620"
slug: "network-recovery-pathways"
difficulty: "困难"
category: "动态规划"
tags: ["图", "拓扑排序", "数组", "二分查找", "动态规划", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/network-recovery-pathways/"
generated: "2026-12-05"
---

# 3620. 恢复网络路径

> **难度**：困难　**主题**：图 · 拓扑排序 · 数组 · 二分查找 · 动态规划 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/network-recovery-pathways/)

## 一、题意与约束

给你一个包含 `n` 个节点（编号从 0 到 `n - 1`）的有向无环图。图由长度为 `m` 的二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, cost<sub>i</sub>]` 表示从节点 `u<sub>i</sub>` 到节点 `v<sub>i</sub>` 的单向通信，恢复成本为 `cost<sub>i</sub>`。

一些节点可能处于离线状态。给定一个布尔数组 `online`，其中 `online[i] = true` 表示节点 `i` 在线。节点 0 和 `n - 1` 始终在线。

从 0 到 `n - 1` 的路径如果满足以下条件，那么它是 <strong>有效</strong>的：

- 路径上的所有中间节点都在线。

- 路径上所有边的总恢复成本不超过 `k`。

对于每条有效路径，其 <strong>分数</strong>定义为该路径上的最小边成本。

返回所有有效路径中的 <strong>最大</strong>路径分数（即最大 <strong>最小</strong>边成本）。如果没有有效路径，则返回 -1。

<strong>示例 1:</strong>

<strong>输入:</strong> edges = [[0,1,5],[1,3,10],[0,2,3],[2,3,4]], online = [true,true,true,true], k = 10

<strong>输出:</strong> 3

<strong>解释:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/06/06/graph-10.png)

- 

图中有两条从节点 0 到节点 3 的可能路线：

- 

路径 `0 → 1 → 3`

- 

总成本 = `5 + 10 = 15`，超过了 k (`15 > 10`)，因此此路径无效。

- 

路径 `0 → 2 → 3`

- 

总成本 = `3 + 4 = 7 <= k`，因此此路径有效。

- 

此路径上的最小边成本为 `min(3, 4) = 3`。

- 

没有其他有效路径。因此，所有有效路径分数中的最大值为 3。

<strong>示例 2:</strong>

<strong>输入:</strong> edges = [[0,1,7],[1,4,5],[0,2,6],[2,3,6],[3,4,2],[2,4,6]], online = [true,true,true,false,true], k = 12

<strong>输出:</strong> 6

<strong>解释:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/06/06/graph-11.png)

- 

节点 3 离线，因此任何通过 3 的路径都是无效的。

- 

考虑从 0 到 4 的其余路线：

- 

路径 `0 → 1 → 4`

- 

总成本 = `7 + 5 = 12 <= k`，因此此路径有效。

- 

此路径上的最小边成本为 `min(7, 5) = 5`。

- 

路径 `0 → 2 → 3 → 4`

- 

节点 3 离线，因此无论成本多少，此路径无效。

- 

路径 `0 → 2 → 4`

- 

总成本 = `6 + 6 = 12 <= k`，因此此路径有效。

- 

此路径上的最小边成本为 `min(6, 6) = 6`。

- 

在两条有效路径中，它们的分数分别为 5 和 6。因此，答案是 6。

<strong>提示:</strong>

- `n == online.length`

- `2 <= n <= 5 * 10⁴`

- `0 <= m == edges.length <= min(10⁵, n * (n - 1) / 2)`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, cost<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< n`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `0 <= cost<sub>i</sub><= 10⁹`

- `0 <= k <= 5 * 10¹³`

- `online[i]` 是 `true` 或 `false`，且 `online[0]` 和 `online[n - 1]` 均为 `true`。

- 给定的图是一个有向无环图。

## 二、思考过程

先抓住题目的对象与目标：**恢复网络路径**。它被标记为「图、拓扑排序、数组、二分查找」，难度为「困难」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
from typing import List

class Solution:
    def findMaxPathScore(self, edges: List[List[int]], online: List[bool], k: int) -> int:
        n = len(online)
        active = [online[i] or i == 0 or i == n - 1 for i in range(n)]
        g = [[] for _ in range(n)]
        indeg = [0] * n
        costs = set()
        for u, v, c in edges:
            if active[u] and active[v]:
                g[u].append((v, c))
                indeg[v] += 1
                costs.add(c)
        dq = [i for i in range(n) if active[i] and indeg[i] == 0]
        topo = []
        head = 0
        while head < len(dq):
            u = dq[head]; head += 1
            topo.append(u)
            for v, c in g[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    dq.append(v)
        if 0 not in topo or n - 1 not in topo:
            return -1
        INF = 10**30
        def ok(x):
            dist = [INF] * n
            dist[0] = 0
            for u in topo:
                du = dist[u]
                if du >= INF:
                    continue
                for v, c in g[u]:
                    if c >= x and du + c < dist[v]:
                        dist[v] = du + c
            return dist[n - 1] <= k
        vals = sorted(costs)
        if not vals:
            return -1
        if not ok(vals[0]):
            return -1
        lo, hi = 0, len(vals) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if ok(vals[mid]):
                lo = mid
            else:
                hi = mid - 1
        return vals[lo]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 6 行：`active = [online[i] or i == 0 or i == n - 1 for i in range(n)]` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 26 行 `return -1`；第 38 行 `return dist[n - 1] <= k` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：恢复网络路径"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

