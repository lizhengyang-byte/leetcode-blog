---
title: "3585. 树中找到带权中位节点"
problem_id: "3585"
slug: "find-weighted-median-node-in-tree"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "树", "深度优先搜索", "数组", "二分查找", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-weighted-median-node-in-tree/"
generated: "2026-12-05"
---

# 3585. 树中找到带权中位节点

> **难度**：困难　**主题**：位运算 · 树 · 深度优先搜索 · 数组 · 二分查找 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-weighted-median-node-in-tree/)

## 一、题意与约束

给你一个整数 `n`，以及一棵 <strong>无向带权</strong>树，根节点为节点 0，树中共有 `n` 个节点，编号从 `0` 到 `n - 1`。该树由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]` 表示存在一条从节点 `u<sub>i</sub>` 到 `v<sub>i</sub>` 的边，权重为 `w<sub>i</sub>`。

<strong>带权中位节点</strong>定义为从 `u<sub>i</sub>` 到 `v<sub>i</sub>` 路径上的 <strong>第一个</strong>节点 `x`，使得从 `u<sub>i</sub>` 到 `x` 的边权之和 <strong>大于等于</strong>该路径总权值和的一半。

给你一个二维整数数组 `queries`。对于每个 `queries[j] = [u<sub>j</sub>, v<sub>j</sub>]`，求出从 `u<sub>j</sub>` 到 `v<sub>j</sub>` 路径上的带权中位节点。

返回一个数组 `ans`，其中 `ans[j]` 表示查询 `queries[j]` 的带权中位节点编号。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 2, edges = [[0,1,7]], queries = [[1,0],[0,1]]

<strong>输出：</strong> [0,1]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/05/26/screenshot-2025-05-26-at-193447.png)

| 查询 | 路径 | 边权 | 总路径权值和 | 一半 | 解释 | 答案 |
| --- | --- | --- | --- | --- | --- | --- |
| [1, 0] | 1 → 0 | [7] | 7 | 3.5 | 从 1 → 0 的权重和为 7 >= 3.5，中位节点是 0。 | 0 |
| [0, 1] | 0 → 1 | [7] | 7 | 3.5 | 从 0 → 1 的权重和为 7 >= 3.5，中位节点是 1。 | 1 |

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1,2],[2,0,4]], queries = [[0,1],[2,0],[1,2]]

<strong>输出：</strong> [1,0,2]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/05/26/screenshot-2025-05-26-at-193610.png)

| 查询 | 路径 | 边权 | 总路径权值和 | 一半 | 解释 | 答案 |
| --- | --- | --- | --- | --- | --- | --- |
| [0, 1] | 0 → 1 | [2] | 2 | 1 | 从 0 → 1 的权值和为 2 >= 1，中位节点是 1。 | 1 |
| [2, 0] | 2 → 0 | [4] | 4 | 2 | 从 2 → 0 的权值和为 4 >= 2，中位节点是 0。 | 0 |
| [1, 2] | 1 → 0 → 2 | [2, 4] | 6 | 3 | 从 1 → 0 = 2 < 3 ， 从 1 → 2 = 6 >= 3 ，中位节点是 2。 | 2 |

<strong>示例 3：</strong>

<strong>输入：</strong> n = 5, edges = [[0,1,2],[0,2,5],[1,3,1],[2,4,3]], queries = [[3,4],[1,2]]

<strong>输出：</strong> [2,2]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/05/26/screenshot-2025-05-26-at-193857.png)

| 查询 | 路径 | 边权 | 总路径权值和 | 一半 | 解释 | 答案 |
| --- | --- | --- | --- | --- | --- | --- |
| [3, 4] | 3 → 1 → 0 → 2 → 4 | [1, 2, 5, 3] | 11 | 5.5 | 从 3 → 1 = 1 < 5.5 ， 从 3 → 0 = 3 < 5.5 ， 从 3 → 2 = 8 >= 5.5 ，中位节点是 2。 | 2 |
| [1, 2] | 1 → 0 → 2 | [2, 5] | 7 | 3.5 | 从 1 → 0 = 2 < 3.5 ， 从 1 → 2 = 7 >= 3.5 ，中位节点是 2。 | 2 |

<strong>提示:</strong>

- `2 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[i] == [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< n`

- `1 <= w<sub>i</sub><= 10⁹`

- `1 <= queries.length <= 10⁵`

- `queries[j] == [u<sub>j</sub>, v<sub>j</sub>]`

- `0 <= u<sub>j</sub>, v<sub>j</sub>< n`

- 输入保证 `edges` 表示一棵合法的树。

## 二、思考过程

先抓住题目的对象与目标：**树中找到带权中位节点**。它被标记为「位运算、树、深度优先搜索、数组」，难度为「困难」。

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
    def findMedian(self, n: int, edges: list[list[int]], queries: list[list[int]]) -> list[int]:
        g = [[] for _ in range(n)]
        for u, v, w in edges:
            g[u].append((v, w))
            g[v].append((u, w))
        LOG = max(1, n.bit_length())
        up = [[-1] * n for _ in range(LOG)]
        depth = [0] * n
        dist = [0] * n
        order = [0]
        up[0][0] = -1
        for u in order:
            for v, w in g[u]:
                if v == up[0][u]:
                    continue
                up[0][v] = u
                depth[v] = depth[u] + 1
                dist[v] = dist[u] + w
                order.append(v)
        for k in range(1, LOG):
            row, prev = up[k], up[k - 1]
            for v in range(n):
                p = prev[v]
                row[v] = -1 if p == -1 else prev[p]

        def lca(a, b):
            if depth[a] < depth[b]:
                a, b = b, a
            d = depth[a] - depth[b]
            k = 0
            while d:
                if d & 1:
                    a = up[k][a]
                d >>= 1
                k += 1
            if a == b:
                return a
            for k in range(LOG - 1, -1, -1):
                if up[k][a] != up[k][b]:
                    a = up[k][a]
                    b = up[k][b]
            return up[0][a]

        ans = []
        for u, v in queries:
            if u == v:
                ans.append(u)
                continue
            l = lca(u, v)
            D = dist[u] + dist[v] - 2 * dist[l]
            half = (D + 1) // 2
            du = dist[u] - dist[l]
            if du >= half:
                z = u
                for k in range(LOG - 1, -1, -1):
                    a = up[k][z]
                    if a != -1 and dist[u] - dist[a] < half:
                        z = a
                ans.append(up[0][z])
            else:
                need = half - du
                dv = dist[v] - dist[l]
                z = v
                dl = depth[l]
                for k in range(LOG - 1, -1, -1):
                    a = up[k][z]
                    if a != -1 and depth[a] >= dl and dv - (dist[v] - dist[a]) >= need:
                        z = a
                ans.append(z)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 12 处循环；首个循环在第 3 行：`g = [[] for _ in range(n)]` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 38 行 `return a`；第 43 行 `return up[0][a]` |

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
    A["读题：树中找到带权中位节点"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

