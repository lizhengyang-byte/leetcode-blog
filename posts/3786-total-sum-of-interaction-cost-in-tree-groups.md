---
title: "3786. 树组的交互代价总和"
problem_id: "3786"
slug: "total-sum-of-interaction-cost-in-tree-groups"
difficulty: "困难"
category: "树与递归"
tags: ["树", "深度优先搜索", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/total-sum-of-interaction-cost-in-tree-groups/"
generated: "2026-12-05"
---

# 3786. 树组的交互代价总和

> **难度**：困难　**主题**：树 · 深度优先搜索 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/total-sum-of-interaction-cost-in-tree-groups/)

## 一、题意与约束

给你一个整数 `n` 和一棵包含 `n` 个节点、编号从 `0` 到 `n - 1` 的无向树。树由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间存在一条无向边。

同时给定一个长度为 `n` 的整数数组 `group`，其中 `group[i]` 表示分配给节点 `i` 的组标签。

- 如果 `group[u] == group[v]`，则认为节点 `u` 和 `v` 属于同一组。

- <strong>交互代价</strong> 定义为节点 `u` 和 `v` 之间的唯一路径上的边数。

返回所有满足条件的 <strong>无序</strong>节点对 `(u, v)` （其中 `u != v` 且 `group[u] == group[v]`）的交互代价之和。如果没有这样的节点对，返回 0。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1],[1,2]], group = [1,1,1]

<strong>输出：</strong> 4

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/09/24/screenshot-2025-09-24-at-50538-pm.png)

</strong>

所有节点都属于组 1，节点对的交互代价如下：

- 节点 `(0, 1)`：1

- 节点 `(1, 2)`：1

- 节点 `(0, 2)`：2

因此，总交互代价为 `1 + 1 + 2 = 4`。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1],[1,2]], group = [3,2,3]

<strong>输出：</strong> 2

<strong>解释：</strong>

- 节点 0 和节点 2 属于组 3，它们之间的交互代价为 2。

- 节点 1 属于不同的组，因此没有有效的节点对。

总交互代价为 2。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 4, edges = [[0,1],[0,2],[0,3]], group = [1,1,4,4]

<strong>输出：</strong> 3

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/09/24/screenshot-2025-09-24-at-51312-pm.png)

组内的节点对及其交互代价如下：

- 组 1：节点对 `(0, 1)` 的交互代价为 1。

- 组 4：节点对 `(2, 3)` 的交互代价为 2。

因此，总交互代价为 `1 + 2 = 3`。

<strong>示例 4：</strong>

<strong>输入：</strong> n = 2, edges = [[0,1]], group = [9,8]

<strong>输出：</strong> 0

<strong>解释：</strong>

所有节点属于不同组，没有有效的节点对，因此总交互代价为 0。

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `group.length == n`

- `1 <= group[i] <= 20`

- 输入保证 `edges` 表示一棵有效的树。

## 二、思考过程

先抓住题目的对象与目标：**树组的交互代价总和**。它被标记为「树、深度优先搜索、数组」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3
from typing import List

class Solution:
    def interactionCosts(self, n: int, edges: List[List[int]], group: List[int]) -> int:
        G = max(group) + 1
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        parent = [-1] * n
        order = [0]
        for v in order:
            for to in adj[v]:
                if to != parent[v]:
                    parent[to] = v
                    order.append(to)
        cnt = [[0] * G for _ in range(n)]
        total = [0] * G
        for v, g in enumerate(group):
            cnt[v][g] = 1
            total[g] += 1
        ans = 0
        for v in reversed(order[1:]):
            p = parent[v]
            cv = cnt[v]
            cp = cnt[p]
            for g in range(G):
                s = cv[g]
                if s:
                    ans += s * (total[g] - s)
                    cp[g] += s
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 6 行：`adj = [[] for _ in range(n)]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 32 行 `return ans` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：树组的交互代价总和"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

