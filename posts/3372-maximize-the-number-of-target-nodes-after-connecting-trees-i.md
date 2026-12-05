---
title: "3372. 连接两棵树后最大目标节点数目 I"
problem_id: "3372"
slug: "maximize-the-number-of-target-nodes-after-connecting-trees-i"
difficulty: "中等"
category: "树与递归"
tags: ["树", "深度优先搜索", "广度优先搜索"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-the-number-of-target-nodes-after-connecting-trees-i/"
generated: "2026-12-05"
---

# 3372. 连接两棵树后最大目标节点数目 I

> **难度**：中等　**主题**：树 · 深度优先搜索 · 广度优先搜索　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-the-number-of-target-nodes-after-connecting-trees-i/)

## 一、题意与约束

有两棵 <strong>无向</strong> 树，分别有 `n` 和 `m` 个树节点。两棵树中的节点编号分别为`[0, n - 1]` 和 `[0, m - 1]` 中的整数。

给你两个二维整数 `edges1` 和 `edges2` ，长度分别为 `n - 1` 和 `m - 1` ，其中 `edges1[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示第一棵树中节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间有一条边，`edges2[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示第二棵树中节点 `u<sub>i</sub>` 和 `v<sub>i</sub>` 之间有一条边。同时给你一个整数 `k` 。

如果节点 `u` 和节点 `v` 之间路径的边数小于等于 `k` ，那么我们称节点 `u` 是节点 `v` 的 <strong>目标节点</strong> 。<strong>注意</strong> ，一个节点一定是它自己的 <strong>目标节点</strong> 。

请你返回一个长度为 `n` 的整数数组 `answer` ，`answer[i]` 表示将第一棵树中的一个节点与第二棵树中的一个节点连接一条边后，第一棵树中节点 `i` 的 <strong>目标节点</strong> 数目的 <strong>最大值</strong> 。

<strong>注意</strong> ，每个查询相互独立。意味着进行下一次查询之前，你需要先把刚添加的边给删掉。

<strong>示例 1：</strong>

<strong>输入：</strong>edges1 = [[0,1],[0,2],[2,3],[2,4]], edges2 = [[0,1],[0,2],[0,3],[2,7],[1,4],[4,5],[4,6]], k = 2

<strong>输出：</strong>[9,7,9,8,8]

<strong>解释：</strong>

- 对于 `i = 0` ，连接第一棵树中的节点 0 和第二棵树中的节点 0 。

- 对于 `i = 1` ，连接第一棵树中的节点 1 和第二棵树中的节点 0 。

- 对于 `i = 2` ，连接第一棵树中的节点 2 和第二棵树中的节点 4 。

- 对于 `i = 3` ，连接第一棵树中的节点 3 和第二棵树中的节点 4 。

- 对于 `i = 4` ，连接第一棵树中的节点 4 和第二棵树中的节点 4 。

![题面示意图](https://assets.leetcode.com/uploads/2024/09/24/3982-1.png)

<strong>示例 2：</strong>

<strong>输入：</strong>edges1 = [[0,1],[0,2],[0,3],[0,4]], edges2 = [[0,1],[1,2],[2,3]], k = 1

<strong>输出：</strong>[6,3,3,3,3]

<strong>解释：</strong>

对于每个 `i` ，连接第一棵树中的节点 `i` 和第二棵树中的任意一个节点。

![题面示意图](https://assets.leetcode.com/uploads/2024/09/24/3928-2.png)

<strong>提示：</strong>

- `2 <= n, m <= 1000`

- `edges1.length == n - 1`

- `edges2.length == m - 1`

- `edges1[i].length == edges2[i].length == 2`

- `edges1[i] = [a<sub>i</sub>, b<sub>i</sub>]`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `edges2[i] = [u<sub>i</sub>, v<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub>< m`

- 输入保证 `edges1` 和 `edges2` 都表示合法的树。

- `0 <= k <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**连接两棵树后最大目标节点数目 I**。它被标记为「树、深度优先搜索、广度优先搜索」，难度为「中等」。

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
from collections import deque
class Solution:
    def maxTargetNodes(self, edges1: List[List[int]], edges2: List[List[int]], k: int) -> List[int]:
        def build(edges):
            n = len(edges) + 1
            adj = [[] for _ in range(n)]
            for a, b in edges:
                adj[a].append(b)
                adj[b].append(a)
            return adj
        a1 = build(edges1)
        a2 = build(edges2)
        n = len(a1)
        m = len(a2)
        def counts(adj, start, lim):
            if lim < 0:
                return 0
            dist = [-1] * len(adj)
            dist[start] = 0
            q = deque([start])
            c = 1
            while q:
                v = q.popleft()
                if dist[v] == lim:
                    continue
                for u in adj[v]:
                    if dist[u] < 0:
                        dist[u] = dist[v] + 1
                        c += 1
                        q.append(u)
            return c
        best2 = 0
        for j in range(m):
            best2 = max(best2, counts(a2, j, k - 1))
        return [counts(a1, i, k) + best2 for i in range(n)]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 6 行：`adj = [[] for _ in range(n)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；队列控制搜索顺序 |
| 返回 | 第 10 行 `return adj`；第 17 行 `return 0` |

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
    A["读题：连接两棵树后最大目标节点数目 I"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

