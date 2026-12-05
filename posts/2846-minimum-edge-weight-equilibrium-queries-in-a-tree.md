---
title: "2846. 边权重均等查询"
problem_id: "2846"
slug: "minimum-edge-weight-equilibrium-queries-in-a-tree"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "树", "深度优先搜索", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-edge-weight-equilibrium-queries-in-a-tree/"
generated: "2026-12-05"
---

# 2846. 边权重均等查询

> **难度**：困难　**主题**：位运算 · 树 · 深度优先搜索 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-edge-weight-equilibrium-queries-in-a-tree/)

## 一、题意与约束

现有一棵由 `n` 个节点组成的无向树，节点按从 `0` 到 `n - 1` 编号。给你一个整数 `n` 和一个长度为 `n - 1` 的二维整数数组 `edges` ，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]` 表示树中存在一条位于节点 `u<sub>i</sub>` 和节点 `v<sub>i</sub>` 之间、权重为 `w<sub>i</sub>` 的边。

另给你一个长度为 `m` 的二维整数数组 `queries` ，其中 `queries[i] = [a<sub>i</sub>, b<sub>i</sub>]` 。对于每条查询，请你找出使从 `a<sub>i</sub>` 到 `b<sub>i</sub>` 路径上每条边的权重相等所需的 <strong>最小操作次数</strong> 。在一次操作中，你可以选择树上的任意一条边，并将其权重更改为任意值。

<strong>注意：</strong>

- 查询之间 <strong>相互独立</strong> 的，这意味着每条新的查询时，树都会回到 <strong>初始状态</strong> 。

- 从 `a<sub>i</sub>` 到 `b<sub>i</sub>`的路径是一个由 <strong>不同</strong> 节点组成的序列，从节点 `a<sub>i</sub>` 开始，到节点 `b<sub>i</sub>` 结束，且序列中相邻的两个节点在树中共享一条边。

返回一个长度为 `m` 的数组 `answer` ，其中 `answer[i]` 是第 `i` 条查询的答案。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/08/11/graph-6-1.png)

```
输入：n = 7, edges = [[0,1,1],[1,2,1],[2,3,1],[3,4,2],[4,5,2],[5,6,2]], queries = [[0,3],[3,6],[2,6],[0,6]]
输出：[0,0,1,3]
解释：第 1 条查询，从节点 0 到节点 3 的路径中的所有边的权重都是 1 。因此，答案为 0 。
第 2 条查询，从节点 3 到节点 6 的路径中的所有边的权重都是 2 。因此，答案为 0 。
第 3 条查询，将边 [2,3] 的权重变更为 2 。在这次操作之后，从节点 2 到节点 6 的路径中的所有边的权重都是 2 。因此，答案为 1 。
第 4 条查询，将边 [0,1]、[1,2]、[2,3] 的权重变更为 2 。在这次操作之后，从节点 0 到节点 6 的路径中的所有边的权重都是 2 。因此，答案为 3 。
对于每条查询 queries[i] ，可以证明 answer[i] 是使从 ai 到 bi 的路径中的所有边的权重相等的最小操作次数。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/08/11/graph-9-1.png)

```
输入：n = 8, edges = [[1,2,6],[1,3,4],[2,4,6],[2,5,3],[3,6,6],[3,0,8],[7,0,2]], queries = [[4,6],[0,4],[6,5],[7,4]]
输出：[1,2,2,3]
解释：第 1 条查询，将边 [1,3] 的权重变更为 6 。在这次操作之后，从节点 4 到节点 6 的路径中的所有边的权重都是 6 。因此，答案为 1 。
第 2 条查询，将边 [0,3]、[3,1] 的权重变更为 6 。在这次操作之后，从节点 0 到节点 4 的路径中的所有边的权重都是 6 。因此，答案为 2 。
第 3 条查询，将边 [1,3]、[5,2] 的权重变更为 6 。在这次操作之后，从节点 6 到节点 5 的路径中的所有边的权重都是 6 。因此，答案为 2 。
第 4 条查询，将边 [0,7]、[0,3]、[1,3] 的权重变更为 6 。在这次操作之后，从节点 7 到节点 4 的路径中的所有边的权重都是 6 。因此，答案为 3 。
对于每条查询 queries[i] ，可以证明 answer[i] 是使从 ai 到 bi 的路径中的所有边的权重相等的最小操作次数。 
```

<strong>提示：</strong>

- `1 <= n <= 10⁴`

- `edges.length == n - 1`

- `edges[i].length == 3`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< n`

- `1 <= w<sub>i</sub><= 26`

- 生成的输入满足 `edges` 表示一棵有效的树

- `1 <= queries.length == m <= 2 * 10⁴`

- `queries[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

## 二、思考过程

先抓住题目的对象与目标：**边权重均等查询**。它被标记为「位运算、树、深度优先搜索、数组」，难度为「困难」。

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
    def minOperationsQueries(self, n: int, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n)]
        for a, b, w in edges:
            adj[a].append((b, w))
            adj[b].append((a, w))
        LOG = max(1, (n).bit_length())
        par = [[-1] * n for _ in range(LOG)]
        dep = [0] * n
        pref = [[0] * 26 for _ in range(n)]
        # iterative dfs
        par[0][0] = 0
        order = [0]
        seen = [False] * n
        seen[0] = True
        for u in order:
            for v, w in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    par[0][v] = u
                    dep[v] = dep[u] + 1
                    row = pref[u]
                    nr = [row[i] for i in range(26)]
                    nr[w - 1] += 1
                    pref[v] = nr
                    order.append(v)
        for b in range(1, LOG):
            pb = par[b - 1]
            cb = par[b]
            for i in range(n):
                cb[i] = pb[pb[i]]
        ans = []
        for u, v in queries:
            du, dv = dep[u], dep[v]
            lenpath = du + dv
            a2, b2 = u, v
            if du > dv:
                diff = du - dv
                bit = 0
                while diff:
                    if diff & 1:
                        a2 = par[bit][a2]
                    diff >>= 1
                    bit += 1
            elif dv > du:
                diff = dv - du
                bit = 0
                while diff:
                    if diff & 1:
                        b2 = par[bit][b2]
                    diff >>= 1
                    bit += 1
            if a2 == b2:
                lca = a2
            else:
                for b3 in range(LOG - 1, -1, -1):
                    if par[b3][a2] != par[b3][b2]:
                        a2 = par[b3][a2]
                        b2 = par[b3][b2]
                lca = par[0][a2]
            lenpath -= 2 * dep[lca]
            pu = pref[u]
            pv = pref[v]
            pl = pref[lca]
            mx = 0
            for c in range(26):
                val = pu[c] + pv[c] - 2 * pl[c]
                if val > mx:
                    mx = val
            ans.append(lenpath - mx)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 14 处循环；首个循环在第 4 行：`adj = [[] for _ in range(n)]` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 72 行 `return ans` |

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
    A["读题：边权重均等查询"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

