---
title: "3553. 包含要求路径的最小带权子图 II"
problem_id: "3553"
slug: "minimum-weighted-subgraph-with-the-required-paths-ii"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "树", "深度优先搜索", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-weighted-subgraph-with-the-required-paths-ii/"
generated: "2026-12-05"
---

# 3553. 包含要求路径的最小带权子图 II

> **难度**：困难　**主题**：位运算 · 树 · 深度优先搜索 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-weighted-subgraph-with-the-required-paths-ii/)

## 一、题意与约束

给你一个 <strong>无向带权</strong>树，共有 `n` 个节点，编号从 `0` 到 `n - 1`。这棵树由一个二维整数数组 `edges` 表示，长度为 `n - 1`，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]` 表示存在一条连接节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 的边，权重为 `w<sub>i</sub>`。

此外，给你一个二维整数数组 `queries`，其中 `queries[j] = [src1<sub>j</sub>, src2<sub>j</sub>, dest<sub>j</sub>]`。

返回一个长度等于 `queries.length` 的数组 `answer`，其中 `answer[j]` 表示一个子树的 <strong>最小总权重</strong>，使用该子树的边可以从 `src1<sub>j</sub>` 和 `src2<sub>j</sub>` 到达 `dest<sub>j</sub>`<sub></sub>。

这里的 <strong>子树</strong>是指原树中任意节点和边组成的连通子集形成的一棵有效树。

<strong>示例 1：</strong>

<strong>输入：</strong> edges = [[0,1,2],[1,2,3],[1,3,5],[1,4,4],[2,5,6]], queries = [[2,3,4],[0,2,5]]

<strong>输出：</strong> [12,11]

<strong>解释：</strong>

蓝色边表示可以得到最优答案的子树之一。

![题面示意图](https://assets.leetcode.com/uploads/2025/04/02/tree1-4.jpg)

- 

`answer[0]`：在选出的子树中，从 `src1 = 2` 和 `src2 = 3` 到 `dest = 4` 的路径总权重为 `3 + 5 + 4 = 12`。

- 

`answer[1]`：在选出的子树中，从 `src1 = 0` 和 `src2 = 2` 到 `dest = 5` 的路径总权重为 `2 + 3 + 6 = 11`。

<strong>示例 2：</strong>

<strong>输入：</strong> edges = [[1,0,8],[0,2,7]], queries = [[0,1,2]]

<strong>输出：</strong> [15]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/04/02/tree1-5.jpg)

- `answer[0]`：选出的子树中，从 `src1 = 0` 和 `src2 = 1` 到 `dest = 2` 的路径总权重为 `8 + 7 = 15`。

<strong>提示：</strong>

- `3 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[i].length == 3`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< n`

- `1 <= w<sub>i</sub><= 10⁴`

- `1 <= queries.length <= 10⁵`

- `queries[j].length == 3`

- `0 <= src1<sub>j</sub>, src2<sub>j</sub>, dest<sub>j</sub>< n`

- `src1<sub>j</sub>`、`src2<sub>j</sub>` 和 `dest<sub>j</sub>` 互不不同。

- 输入数据保证 `edges` 表示的是一棵有效的树。

## 二、思考过程

先抓住题目的对象与目标：**包含要求路径的最小带权子图 II**。它被标记为「位运算、树、深度优先搜索、数组」，难度为「困难」。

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
    def minimumWeight(self, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        n = len(edges) + 1
        adj = [[] for _ in range(n)]
        for u, v, w in edges:
            adj[u].append((v, w))
            adj[v].append((u, w))
        LOG = n.bit_length()
        up = [[0] * n for _ in range(LOG)]
        depth = [0] * n
        dist = [0] * n
        # iterative DFS
        up = [[0] * n for _ in range(LOG)]
        depth = [0] * n
        dist = [0] * n
        stack = [(0, -1)]
        while stack:
            v, p = stack.pop()
            up[0][v] = p if p != -1 else 0
            for to, w in adj[v]:
                if to == p:
                    continue
                depth[to] = depth[v] + 1
                dist[to] = dist[v] + w
                stack.append((to, v))
        for k in range(1, LOG):
            prev = up[k - 1]
            cur = up[k]
            for v in range(n):
                cur[v] = prev[prev[v]]

        def lca(a, b):
            if depth[a] < depth[b]:
                a, b = b, a
            diff = depth[a] - depth[b]
            bit = 0
            while diff:
                if diff & 1:
                    a = up[bit][a]
                diff >>= 1
                bit += 1
            if a == b:
                return a
            for k in range(LOG - 1, -1, -1):
                if up[k][a] != up[k][b]:
                    a = up[k][a]
                    b = up[k][b]
            return up[0][a]

        def d(a, b):
            return dist[a] + dist[b] - 2 * dist[lca(a, b)]

        out = []
        for a, b, c in queries:
            out.append((d(a, b) + d(b, c) + d(a, c)) // 2)
        return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 6 行：`adj = [[] for _ in range(n)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；栈保存待处理状态 |
| 返回 | 第 45 行 `return a`；第 50 行 `return up[0][a]` |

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
    A["读题：包含要求路径的最小带权子图 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

