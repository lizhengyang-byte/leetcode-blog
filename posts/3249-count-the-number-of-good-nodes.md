---
title: "3249. 统计好节点的数目"
problem_id: "3249"
slug: "count-the-number-of-good-nodes"
difficulty: "中等"
category: "树与递归"
tags: ["树", "深度优先搜索"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-the-number-of-good-nodes/"
generated: "2026-12-04"
---

# 3249. 统计好节点的数目

> **难度**：中等　**主题**：树 · 深度优先搜索　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-the-number-of-good-nodes/)

## 一、题意与约束

现有一棵 <strong>无向</strong> 树，树中包含 `n` 个节点，按从 `0` 到 `n - 1` 标记。树的根节点是节点 `0` 。给你一个长度为 `n - 1` 的二维整数数组 `edges`，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示树中节点 `a<sub>i</sub>` 与节点 `b<sub>i</sub>` 之间存在一条边。

如果一个节点的所有子节点为根的 子树 包含的节点数相同，则认为该节点是一个 <strong>好节点</strong>。

返回给定树中<strong>好节点</strong>的数量。

<strong>子树</strong> 指的是一个节点以及它所有后代节点构成的一棵树。

<strong>示例 1：</strong>

<strong>输入：</strong>edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]]

<strong>输出：</strong>7

<strong>说明：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/05/26/tree1.png)

树的所有节点都是好节点。

<strong>示例 2：</strong>

<strong>输入：</strong>edges = [[0,1],[1,2],[2,3],[3,4],[0,5],[1,6],[2,7],[3,8]]

<strong>输出：</strong>6

<strong>说明：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/03/screenshot-2024-06-03-193552.png)

树中有 6 个好节点。上图中已将这些节点着色。

<strong>示例 3：</strong>

<strong>输入：</strong>edges = [[0,1],[1,2],[1,3],[1,4],[0,5],[5,6],[6,7],[7,8],[0,9],[9,10],[9,12],[10,11]]

<strong>输出：</strong>12

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/08/08/rob.jpg)

除了节点 9 以外其他所有节点都是好节点。

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[i].length == 2`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- 输入确保 `edges` 总表示一棵有效的树。

## 二、思考过程

先抓住题目的对象与目标：**统计好节点的数目**。它被标记为「树、深度优先搜索」，难度为「中等」。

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
    def countGoodNodes(self, edges: List[List[int]]) -> int:
        n = len(edges) + 1
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        parent = [-1] * n
        order = []
        stack = [0]
        parent[0] = -2
        while stack:
            u = stack.pop()
            order.append(u)
            for v in adj[u]:
                if parent[v] == -1:
                    parent[v] = u
                    stack.append(v)
        size = [1] * n
        good = 0
        for u in reversed(order):
            cs = [size[v] for v in adj[u] if parent[v] == u]
            if not cs or all(x == cs[0] for x in cs):
                good += 1
            if parent[u] >= 0:
                size[parent[u]] += size[u]
        return good

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 6 行：`adj = [[] for _ in range(n)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 栈保存待处理状态 |
| 返回 | 第 29 行 `return good` |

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
    A["读题：统计好节点的数目"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

