---
title: "1786. 从第一个节点出发到最后一个节点的受限路径数"
problem_id: "1786"
slug: "number-of-restricted-paths-from-first-to-last-node"
difficulty: "中等"
category: "动态规划"
tags: ["图", "拓扑排序", "动态规划", "最短路", "Dijkstra 算法", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-restricted-paths-from-first-to-last-node/"
generated: "2026-12-05"
---

# 1786. 从第一个节点出发到最后一个节点的受限路径数

> **难度**：中等　**主题**：图 · 拓扑排序 · 动态规划 · 最短路 · Dijkstra 算法 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-restricted-paths-from-first-to-last-node/)

## 一、题意与约束

现有一个加权无向连通图。给你一个正整数 `n` ，表示图中有 `n` 个节点，并按从 `1` 到 `n` 给节点编号；另给你一个数组 `edges` ，其中每个 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, weight<sub>i</sub>]` 表示存在一条位于节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间的边，这条边的权重为 `weight<sub>i</sub>` 。

从节点 `start` 出发到节点 `end` 的路径是一个形如 `[z<sub>0</sub>, z<sub>1</sub>,<sub></sub>z<sub>2</sub>, ..., z<sub>k</sub>]` 的节点序列，满足 `z<sub>0</sub>= start` 、`z<sub>k</sub>= end` 且在所有符合 `0 <= i <= k-1` 的节点 `z<sub>i</sub>` 和 `z<sub>i+1</sub>` 之间存在一条边。

路径的距离定义为这条路径上所有边的权重总和。用 `distanceToLastNode(x)` 表示节点 `n` 和 `x` 之间路径的最短距离。<strong>受限路径</strong> 为满足 `distanceToLastNode(z<sub>i</sub>) > distanceToLastNode(z<sub>i+1</sub>)` 的一条路径，其中 `0 <= i <= k-1` 。

返回从节点 `1` 出发到节点 `n` 的 <strong>受限路径数</strong> 。由于数字可能很大，请返回对 `10⁹+ 7` <strong>取余</strong> 的结果。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/03/07/restricted_paths_ex1.png)

```
输入：n = 5, edges = [[1,2,3],[1,3,3],[2,3,1],[1,4,2],[5,2,2],[3,5,1],[5,4,10]]
输出：3
解释：每个圆包含黑色的节点编号和蓝色的 distanceToLastNode 值。三条受限路径分别是：
1) 1 --> 2 --> 5
2) 1 --> 2 --> 3 --> 5
3) 1 --> 3 --> 5
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/03/07/restricted_paths_ex22.png)

```
输入：n = 7, edges = [[1,3,1],[4,1,2],[7,3,4],[2,5,3],[5,6,1],[6,7,2],[7,5,3],[2,6,4]]
输出：1
解释：每个圆包含黑色的节点编号和蓝色的 distanceToLastNode 值。唯一一条受限路径是：1 --> 3 --> 7 。
```

<strong>提示：</strong>

- `1 <= n <= 2 * 10⁴`

- `n - 1 <= edges.length <= 4 * 10⁴`

- `edges[i].length == 3`

- `1 <= u<sub>i</sub>, v<sub>i</sub><= n`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `1 <= weight<sub>i</sub><= 10⁵`

- 任意两个节点之间至多存在一条边

- 任意两个节点之间至少存在一条路径

## 二、思考过程

先抓住题目的对象与目标：**从第一个节点出发到最后一个节点的受限路径数**。它被标记为「图、拓扑排序、动态规划、最短路」，难度为「中等」。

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
class Solution:
    def countRestrictedPaths(self, n, edges):
        import heapq
        MOD = 10**9 + 7
        g = [[] for _ in range(n + 1)]
        for u, v, w in edges:
            g[u].append((v, w))
            g[v].append((u, w))
        INF = float("inf")
        dist = [INF] * (n + 1)
        dist[n] = 0
        pq = [(0, n)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            for v, w in g[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))
        order = sorted(range(1, n + 1), key=lambda x: dist[x])
        dp = [0] * (n + 1)
        dp[n] = 1
        for u in order:
            if u == n:
                continue
            for v, w in g[u]:
                if dist[v] < dist[u]:
                    dp[u] = (dp[u] + dp[v]) % MOD
        return dp[1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 5 行：`g = [[] for _ in range(n + 1)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；堆维护候选顺序 |
| 返回 | 第 31 行 `return dp[1]` |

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
    A["读题：从第一个节点出发到最后一个节点的受限路径数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

