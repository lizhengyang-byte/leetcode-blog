---
title: "4108. 使红色节点连通的最小代价"
problem_id: "4108"
slug: "minimum-cost-to-make-red-nodes-connected"
difficulty: "中等"
category: "动态规划"
tags: ["树", "深度优先搜索", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-to-make-red-nodes-connected/"
generated: "2026-12-05"
---

# 4108. 使红色节点连通的最小代价

> **难度**：中等　**主题**：树 · 深度优先搜索 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-to-make-red-nodes-connected/)

## 一、题意与约束

给你一个整数 `n`，表示一棵有 `n` 个节点的树，节点编号从 0 到 `n - 1`，并且树以节点 0 为 <strong>根节点</strong>。这棵树由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间存在一条 <strong>无向</strong>边。

另给你一个长度为 `n` 的字符串 `colors`，其中 `colors[i]` 表示节点 `i` 的颜色：`'R'` 表示红色，`'B'` 表示蓝色。

你可以 <strong>翻转</strong>任意节点的颜色：从 `'R'` 变为 `'B'`，或从 `'B'` 变为 `'R'`。翻转节点 `u` 的代价等于以节点 `u` 为根的子树的大小。

你的目标是通过翻转颜色，使所有<strong>红色</strong> 节点在树中形成<strong>一个</strong><strong>连通分量</strong>。蓝色节点可以不连通。没有红色节点的配置也视为有效。

返回实现这一目标所需的<strong>最小总代价</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 3, colors = "RBR", edges = [[0,1],[1,2]]

<strong>输出：</strong> 1

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/07/10/screenshot-2026-07-11-at-33714am.png)

- 有两个红色节点（0 和 2），它们彼此不连通。

- 可以将节点 2 从 `'R'`（红色）翻转为 `'B'`（蓝色）。节点 2 的子树大小为 1，因此代价为 1。

- 翻转后，只有节点 0 仍为红色，恰好形成一个红色连通分量。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, colors = "RBR", edges = [[0,1],[0,2]]

<strong>输出：</strong> 0

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/07/10/screenshot-2026-07-11-at-33754am.png)

- 有两个红色节点（0 和 2），它们已经彼此连通。

- 所有红色节点已经形成一个连通分量，因此无须翻转。最小总代价为 0。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 4, colors = "BRRR", edges = [[0,1],[0,2],[0,3]]

<strong>输出：</strong> 2

<strong>解释：</strong>​​​​​​​

![题面示意图](https://assets.leetcode.com/uploads/2026/07/10/screenshot-2026-07-11-at-33832am.png)

- 有三个红色节点（1、2 和 3），它们彼此不连通。

- 这三个红色节点都是叶节点，且互不连通。

- 为了得到一个红色连通分量，保留一个红色叶节点，并将另外两个翻转为蓝色。

- 每个叶节点的子树大小均为 1，因此翻转其中任意两个的总代价为 2。

<strong>示例 4：</strong>

<strong>输入：</strong> n = 3, colors = "BBB", edges = [[0,1],[1,2]]

<strong>输出：</strong> 0

<strong>解释：</strong>

<strong>​​​​​​​</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/07/10/screenshot-2026-07-11-at-33900am.png)

- 所有节点均为蓝色，因此没有红色节点。

- 空的红色节点集合也视为一个连通分量，因此当前状态已经有效，代价为 0。

<strong>提示：</strong>​​​​​​​

- `1 <= n <= 10⁵`

- `n == colors.length`

- `colors[i]` 为 `'R'` 或 `'B'`。

- `edges.length == n - 1`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- 输入保证 `edges` 表示一棵有效的树。

## 二、思考过程

先抓住题目的对象与目标：**使红色节点连通的最小代价**。它被标记为「树、深度优先搜索、字符串、动态规划」，难度为「中等」。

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
    def minCost(self, n: int, colors: str, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        par = [-1] * n
        par[0] = 0
        order = [0]
        for u in order:
            for w in adj[u]:
                if par[w] == -1:
                    par[w] = u
                    order.append(w)
        sz = [1] * n
        rs = [0] * n
        for u in reversed(order):
            if colors[u] == 'R':
                rs[u] += sz[u]
            p = par[u]
            if p != u:
                sz[p] += sz[u]
                rs[p] += rs[u]
        tot = rs[0]
        ans = tot
        mc = [0] * n
        for u in reversed(order):
            cost = 0 if colors[u] == 'R' else sz[u]
            for w in adj[u]:
                if par[w] == u:
                    cost += min(mc[w], rs[w])
            mc[u] = cost
            cand = cost + (tot - rs[u])
            if cand < ans:
                ans = cand
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 4 行：`adj = [[] for _ in range(n)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 37 行 `return ans` |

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
    A["读题：使红色节点连通的最小代价"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

