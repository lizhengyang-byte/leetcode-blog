---
title: "3559. 给边赋权值的方案数 II"
problem_id: "3559"
slug: "number-of-ways-to-assign-edge-weights-ii"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "树", "深度优先搜索", "数组", "数学", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-ways-to-assign-edge-weights-ii/"
generated: "2026-12-05"
---

# 3559. 给边赋权值的方案数 II

> **难度**：困难　**主题**：位运算 · 树 · 深度优先搜索 · 数组 · 数学 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-ways-to-assign-edge-weights-ii/)

## 一、题意与约束

给你一棵有 `n` 个节点的无向树，节点从 1 到 `n` 编号，树以节点 1 为根。树由一个长度为 `n - 1` 的二维整数数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示在节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间有一条边。

一开始，所有边的权重为 0。你可以将每条边的权重设为 <strong>1</strong> 或 <strong>2</strong>。

两个节点 `u` 和 `v` 之间路径的 <strong>代价</strong>是连接它们路径上所有边的权重之和。

给定一个二维整数数组 `queries`。对于每个 `queries[i] = [u<sub>i</sub>, v<sub>i</sub>]`，计算从节点 `u<sub>i</sub>` 到 `v<sub>i</sub>` 的路径中，使得路径代价为 <strong>奇数</strong>的权重分配方式数量。

返回一个数组 `answer`，其中 `answer[i]` 表示第 `i` 个查询的合法赋值方式数量。

由于答案可能很大，请对每个 `answer[i]` 取模 `10⁹+ 7`。

<strong>注意：</strong> 对于每个查询，仅考虑 `u<sub>i</sub>` 到 `v<sub>i</sub>` 路径上的边，忽略其他边。

<strong>示例 1：</strong>

![题面示意图](https://pic.leetcode.cn/1748074049-lsGWuV-screenshot-2025-03-24-at-060006.png)

<strong>输入：</strong> edges = [[1,2]], queries = [[1,1],[1,2]]

<strong>输出：</strong> [0,1]

<strong>解释：</strong>

- 查询 `[1,1]`：节点 1 到自身没有边，代价为 0，因此合法赋值方式为 0。

- 查询 `[1,2]`：从节点 1 到节点 2 的路径有一条边（`1 → 2`）。将权重设为 1 时代价为奇数，设为 2 时为偶数，因此合法赋值方式为 1。

<strong>示例 2：</strong>

![题面示意图](https://pic.leetcode.cn/1748074095-sRyffx-screenshot-2025-03-24-at-055820.png)

<strong>输入：</strong> edges = [[1,2],[1,3],[3,4],[3,5]], queries = [[1,4],[3,4],[2,5]]

<strong>输出：</strong> [2,1,4]

<strong>解释：</strong>

- 查询 `[1,4]`：路径为两条边（`1 → 3` 和 `3 → 4`），(1,2) 或 (2,1) 的组合会使代价为奇数，共 2 种。

- 查询 `[3,4]`：路径为一条边（`3 → 4`），仅权重为 1 时代价为奇数，共 1 种。

- 查询 `[2,5]`：路径为三条边（`2 → 1 → 3 → 5`），组合 (1,2,2)、(2,1,2)、(2,2,1)、(1,1,1) 均为奇数代价，共 4 种。

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[i] == [u<sub>i</sub>, v<sub>i</sub>]`

- `1 <= queries.length <= 10⁵`

- `queries[i] == [u<sub>i</sub>, v<sub>i</sub>]`

- `1 <= u<sub>i</sub>, v<sub>i</sub><= n`

- `edges` 表示一棵合法的树。

## 二、思考过程

先抓住题目的对象与目标：**给边赋权值的方案数 II**。它被标记为「位运算、树、深度优先搜索、数组」，难度为「困难」。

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
    def assignEdgeWeights(self, edges: list[list[int]], queries: list[list[int]]) -> list[int]:
        MOD = 10**9 + 7
        n = len(edges) + 1
        adj = [[] for _ in range(n + 1)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        LOG = 17
        dep = [0] * (n + 1)
        par = [[0] * (n + 1) for _ in range(LOG)]
        from collections import deque
        dq = deque([1])
        seen = [False] * (n + 1)
        seen[1] = True
        order = []
        while dq:
            u = dq.popleft()
            order.append(u)
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    par[0][v] = u
                    dep[v] = dep[u] + 1
                    dq.append(v)
        for k in range(1, LOG):
            pk = par[k]
            pp = par[k - 1]
            for v in range(1, n + 1):
                pk[v] = pp[pp[v]]
        def lca(a, b):
            if dep[a] < dep[b]:
                a, b = b, a
            diff = dep[a] - dep[b]
            for k in range(LOG):
                if (diff >> k) & 1:
                    a = par[k][a]
            if a == b:
                return a
            for k in range(LOG - 1, -1, -1):
                if par[k][a] != par[k][b]:
                    a = par[k][a]
                    b = par[k][b]
            return par[0][a]
        pw = [1] * (n + 1)
        for i in range(1, n + 1):
            pw[i] = pw[i - 1] * 2 % MOD
        out = []
        for u, v in queries:
            d = dep[u] + dep[v] - 2 * dep[lca(u, v)]
            out.append(0 if d == 0 else pw[d - 1])
        return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 6 行：`adj = [[] for _ in range(n + 1)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 40 行 `return a`；第 45 行 `return par[0][a]` |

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
    A["读题：给边赋权值的方案数 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

