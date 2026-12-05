---
title: "4100. 平衡异或路径的最小开销"
problem_id: "4100"
slug: "minimum-cost-path-with-even-xor-parity"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "树", "深度优先搜索", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-path-with-even-xor-parity/"
generated: "2026-12-05"
---

# 4100. 平衡异或路径的最小开销

> **难度**：困难　**主题**：位运算 · 树 · 深度优先搜索 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-path-with-even-xor-parity/)

## 一、题意与约束

给你一棵含有 `n` 个节点的树，节点编号从 0 到 `n - 1`，用一个二维整数数组 `edges` 表示。`edges[i] = [u<sub>i</sub>, v<sub>i</sub>, c<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间的一条边，其开销为 `c<sub>i</sub>`。

同时给你一个长度为 `n` 的整数数组 `values`，其中 `values[i]` 是节点 `i` 的值。

如果两个 <strong>不同</strong>节点之间的路径上所有节点（包括两个端点）的值的按位异或结果在二进制表示中含有 <strong>偶数</strong>个置位，则称该路径为 <strong>平衡异或</strong> 路径。

一条路径的 <strong>开销</strong>是其所有边开销的总和。

返回一条平衡异或路径的 <strong>最小开销</strong>。如果不存在这样的路径，返回 -1。

<strong>置位</strong>是指一个数字的二进制表示中值为 1 的位。数字 0 含有零个置位。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/08/31/4763e1ffdrawio.png)

<strong>输入：</strong> edges = [[0,1,4],[0,2,6],[0,3,3],[3,4,5]], values = [3,1,7,1,3]

<strong>输出：</strong> 7

<strong>解释：</strong>

| 平衡异或路径 | 异或值 | 总开销 |
| --- | --- | --- |
| 1 - 0 - 2 | 1 XOR 3 XOR 7 = 5 | 4 + 6 = 10 |
| 1 - 0 - 3 | 1 XOR 3 XOR 1 = 3 | 4 + 3 = 7 |
| 1 - 0 - 3 - 4 | 1 XOR 3 XOR 1 XOR 3 = 0 | 4 + 3 + 5 = 12 |
| 2 - 0 - 3 | 7 XOR 3 XOR 1 = 5 | 6 + 3 = 9 |
| 2 - 0 - 3 - 4 | 7 XOR 3 XOR 1 XOR 3 = 6 | 6 + 3 + 5 = 14 |

最小开销为 7，由路径 `1 - 0 - 3` 达成。因此，答案为 7。

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/08/31/4763e2drawio.png)

<strong>输入：</strong> edges = [[0,1,5],[1,2,10]], values = [1,7,3]

<strong>输出：</strong> 5

<strong>解释：</strong>

| 平衡异或路径 | 异或值 | 总开销 |
| --- | --- | --- |
| 0 - 1 | 1 XOR 7 = 6 | 5 |
| 0 - 1 - 2 | 1 XOR 7 XOR 3 = 5 | 5 + 10 = 15 |

最小开销为 5，由路径 `0 - 1` 达成。因此，答案为 5。

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/08/31/4743e3drawio.png)

<strong>输入：</strong> edges = [[0,1,5],[0,2,7],[0,3,9]], values = [1,3,5,9]

<strong>输出：</strong> -1

<strong>解释：</strong>

- 任意两个不同节点之间的路径异或值在二进制下都含有奇数个置位。

- 因此，不存在平衡异或路径，所以答案为 -1。

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, c<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `1 <= c<sub>i</sub><= 10⁹`

- `values.length == n`

- `1 <= values[i] <= 10⁹`

- `edges` 表示一棵合法的树。

## 二、思考过程

先抓住题目的对象与目标：**平衡异或路径的最小开销**。它被标记为「位运算、树、深度优先搜索、数组」，难度为「困难」。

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
    def minActivationCost(self, edges: List[List[int]], values: List[int]) -> int:
        n = len(values)
        adj = [[] for _ in range(n)]
        for u, v, c in edges:
            adj[u].append((v, c))
            adj[v].append((u, c))
        par = [-1] * n
        pcost = [0] * n
        par[0] = 0
        order = [0]
        for u in order:
            for w, c in adj[u]:
                if par[w] == -1:
                    par[w] = u
                    pcost[w] = c
                    order.append(w)
        INF = float('inf')
        ans = INF
        # per node: [dist_par0, dist_par1] min distance from node to a node v with given parity of popcount(Z)
        best = [None] * n
        for u in reversed(order):
            pv = bin(values[u]).count('1') & 1
            A0 = INF
            A1 = INF
            if pv == 0:
                A0 = 0
            else:
                A1 = 0
            for w, c in adj[u]:
                if par[w] != u or w == u:
                    continue
                m0, m1 = best[w]
                if m0 == INF and m1 == INF:
                    continue
                # Z_u[v] = Z_w[v] ^ values[u] -> parity flips iff popcount(values[u]) odd
                if pv == 1:
                    m0, m1 = m1, m0
                m0 = m0 + c if m0 < INF else INF
                m1 = m1 + c if m1 < INF else INF
                # candidate pairs
                if m0 < INF:
                    q = 0 ^ pv
                    aq = A0 if q == 0 else A1
                    if aq < INF:
                        cand = m0 + aq
                        if cand < ans:
                            ans = cand
                if m1 < INF:
                    q = 1 ^ pv
                    aq = A0 if q == 0 else A1
                    if aq < INF:
                        cand = m1 + aq
                        if cand < ans:
                            ans = cand
                if m0 < A0:
                    A0 = m0
                if m1 < A1:
                    A1 = m1
            best[u] = (A0, A1)
        return -1 if ans == INF else ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 5 行：`adj = [[] for _ in range(n)]` |
| 分支 | 19 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 62 行 `return -1 if ans == INF else ans` |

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
    A["读题：平衡异或路径的最小开销"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

