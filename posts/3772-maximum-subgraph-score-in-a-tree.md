---
title: "3772. 树中子图的最大得分"
problem_id: "3772"
slug: "maximum-subgraph-score-in-a-tree"
difficulty: "困难"
category: "动态规划"
tags: ["树", "深度优先搜索", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-subgraph-score-in-a-tree/"
generated: "2026-12-05"
---

# 3772. 树中子图的最大得分

> **难度**：困难　**主题**：树 · 深度优先搜索 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-subgraph-score-in-a-tree/)

## 一、题意与约束

给你一个 <strong>无向树</strong>，它包含 `n` 个节点，编号从 0 到 `n - 1`。树由一个长度为 `n - 1` 的二维整数数组 `edges` 描述，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示在节点 `a<sub>i</sub>` 和节点 `b<sub>i</sub>` 之间有一条边。

另给你一个长度为 `n` 的整数数组 `good`，其中 `good[i]` 为 1 表示第 `i` 个节点是好节点，为 0 表示它是坏节点。

定义 <strong>子图</strong>的 <strong>得分</strong>为子图中好节点的数量减去坏节点的数量。

对于每个节点 `i`，找到包含节点 `i` 的所有 <strong>连通子图</strong>中可能的最大得分。

返回一个长度为 `n` 的整数数组，其中第 `i` 个元素是节点 `i` 的 <strong>最大得分</strong>。

<strong>子图</strong>是原图的一个子集，其顶点和边均来自原图。

<strong>连通子图</strong>是一个子图，其中每一对顶点都可以通过该子图的边相互到达。

<strong>示例 1：</strong>

![Tree Example 1](https://assets.leetcode.com/uploads/2025/11/17/tree1fixed.png)

<strong>输入：</strong> n = 3, edges = [[0,1],[1,2]], good = [1,0,1]

<strong>输出：</strong> [1,1,1]

<strong>解释：</strong>

- 绿色节点是好节点，红色节点是坏节点。

- 对于每个节点，包含它的最佳连通子图是整棵树，该树有 2 个好节点和 1 个坏节点，得分为 1。

- 包含某个节点的其他连通子图可能有相同的得分。

<strong>示例 2：</strong>

![Tree Example 2](https://assets.leetcode.com/uploads/2025/11/17/tree2.png)

<strong>输入：</strong> n = 5, edges = [[1,0],[1,2],[1,3],[3,4]], good = [0,1,0,1,1]

<strong>输出：</strong> [2,3,2,3,3]

<strong>解释：</strong>

- 节点 0：最佳连通子图由节点 `0, 1, 3, 4` 组成，其中有 3 个好节点和 1 个坏节点，得分为 `3 - 1 = 2`。

- 节点 1、3 和 4：最佳连通子图由节点 `1, 3, 4` 组成，其中有 3 个好节点，得分为 3。

- 节点 2：最佳连通子图由节点 `1, 2, 3, 4` 组成，其中有 3 个好节点和 1 个坏节点，得分为 `3 - 1 = 2`。

<strong>示例 3：</strong>

![Tree Example 3](https://assets.leetcode.com/uploads/2025/11/17/tree3.png)

<strong>输入：</strong> n = 2, edges = [[0,1]], good = [0,0]

<strong>输出：</strong> [-1,-1]

<strong>解释：</strong>

对于每个节点，包含另一节点只会增加一个坏节点，因此每个节点的最佳得分为 -1。

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `good.length == n`

- `0 <= good[i] <= 1`

- 输入保证 `edges` 表示一棵有效树。

## 二、思考过程

先抓住题目的对象与目标：**树中子图的最大得分**。它被标记为「树、深度优先搜索、数组、动态规划」，难度为「困难」。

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
    def maxSubgraphScore(self, n: int, edges: list[list[int]], good: list[int]) -> list[int]:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        par = [-1] * n
        par[0] = -2
        order = [0]
        for u in order:
            for v in adj[u]:
                if par[v] == -1:
                    par[v] = u
                    order.append(v)
        val = [1 if g == 1 else -1 for g in good]
        down = [0] * n
        for u in reversed(order):
            s = val[u]
            for v in adj[u]:
                if par[v] == u and down[v] > 0:
                    s += down[v]
            down[u] = s
        ans = [0] * n
        up = [0] * n
        for u in order:
            s = val[u]
            for v in adj[u]:
                if par[v] == u:
                    if down[v] > 0:
                        s += down[v]
                else:
                    if up[u] > 0:
                        s += up[u]
            ans[u] = s
            for v in adj[u]:
                if par[v] == u:
                    up[v] = s - (down[v] if down[v] > 0 else 0)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 4 行：`adj = [[] for _ in range(n)]` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 39 行 `return ans` |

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
    A["读题：树中子图的最大得分"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

