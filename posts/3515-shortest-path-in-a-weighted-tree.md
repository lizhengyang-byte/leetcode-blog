---
title: "3515. 带权树中的最短路径"
problem_id: "3515"
slug: "shortest-path-in-a-weighted-tree"
difficulty: "困难"
category: "树与递归"
tags: ["树", "深度优先搜索", "树状数组", "线段树", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/shortest-path-in-a-weighted-tree/"
generated: "2026-12-04"
---

# 3515. 带权树中的最短路径

> **难度**：困难　**主题**：树 · 深度优先搜索 · 树状数组 · 线段树 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/shortest-path-in-a-weighted-tree/)

## 一、题意与约束

给你一个整数 `n` 和一个以节点 1 为根的无向带权树，该树包含 `n` 个编号从 1 到 `n` 的节点。它由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]` 表示一条从节点 `u<sub>i</sub>` 到 `v<sub>i</sub>` 的无向边，权重为 `w<sub>i</sub>`。

同时给你一个二维整数数组 `queries`，长度为 `q`，其中每个 `queries[i]` 为以下两种之一：

- `[1, u, v, w']` – <strong>更新</strong> 节点 `u` 和 `v` 之间边的权重为 `w'`，其中 `(u, v)` 保证是 `edges` 中存在的边。

- `[2, x]` – <strong>计算</strong> 从根节点 1 到节点 `x` 的 <strong>最短</strong>路径距离。

返回一个整数数组 `answer`，其中 `answer[i]` 是对于第 `i` 个 `[2, x]` 查询，从节点 1 到 `x` 的<strong>最短</strong>路径距离。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 2, edges = [[1,2,7]], queries = [[2,2],[1,1,2,4],[2,2]]

<strong>输出：</strong> [7,4]

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1744423814-SDrlUl-screenshot-2025-03-13-at-133524.png)

- 查询 `[2, 2]`：从根节点 1 到节点 2 的最短路径为 7。

- 操作 `[1, 1, 2, 4]`：边 `(1, 2)` 的权重从 7 变为 4。

- 查询 `[2, 2]`：从根节点 1 到节点 2 的最短路径为 4。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, edges = [[1,2,2],[1,3,4]], queries = [[2,1],[2,3],[1,1,3,7],[2,2],[2,3]]

<strong>输出：</strong> [0,4,2,7]

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1744423824-zZqYvM-screenshot-2025-03-13-at-132247.png)

- 查询 `[2, 1]`：从根节点 1 到节点 1 的最短路径为 0。

- 查询 `[2, 3]`：从根节点 1 到节点 3 的最短路径为 4。

- 操作 `[1, 1, 3, 7]`：边 `(1, 3)` 的权重从 4 改为 7。

- 查询 `[2, 2]`：从根节点 1 到节点 2 的最短路径为 2。

- 查询 `[2, 3]`：从根节点 1 到节点 3 的最短路径为 7。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 4, edges = [[1,2,2],[2,3,1],[3,4,5]], queries = [[2,4],[2,3],[1,2,3,3],[2,2],[2,3]]

<strong>输出：</strong> [8,3,2,5]

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1744423806-WSWbOq-screenshot-2025-03-13-at-133306.png)

- 查询 `[2, 4]`：从根节点 1 到节点 4 的最短路径包含边 `(1, 2)`、`(2, 3)` 和 `(3, 4)`，权重和为 `2 + 1 + 5 = 8`。

- 查询 `[2, 3]`：路径为 `(1, 2)` 和 `(2, 3)`，权重和为 `2 + 1 = 3`。

- 操作 `[1, 2, 3, 3]`：边 `(2, 3)` 的权重从 1 变为 3。

- 查询 `[2, 2]`：最短路径为 2。

- 查询 `[2, 3]`：路径权重变为 `2 + 3 = 5`。

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `edges.length == n - 1`

- `edges[i] == [u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>]`

- `1 <= u<sub>i</sub>, v<sub>i</sub><= n`

- `1 <= w<sub>i</sub><= 10⁴`

- 输入保证 `edges` 构成一棵合法的树。

- `1 <= queries.length == q <= 10⁵`

- `queries[i].length == 2` 或 `4`

- `queries[i] == [1, u, v, w']`，或者

- `queries[i] == [2, x]`

- `1 <= u, v, x <= n`

- `(u, v)` 一定是 `edges` 中的一条边。

- `1 <= w' <= 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**带权树中的最短路径**。它被标记为「树、深度优先搜索、树状数组、线段树」，难度为「困难」。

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
    def treeQueries(self, n: int, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        g = [[] for _ in range(n + 1)]
        eu = [0] * n
        ev = [0] * n
        ew = [0] * n
        for idx, (u, v, w) in enumerate(edges):
            g[u].append((v, idx))
            g[v].append((u, idx))
            eu[idx] = u; ev[idx] = v; ew[idx] = w
        parent = [0] * (n + 1)
        pedge = [-1] * (n + 1)
        dist = [0] * (n + 1)
        tin = [0] * (n + 1)
        tout = [0] * (n + 1)
        stack = [(1, 0, 0)]
        timer = 0
        # iterative DFS enter/exit
        order = []
        parent[1] = 0
        st = [1]
        while st:
            u = st.pop()
            timer += 1
            tin[u] = timer
            order.append(u)
            for v, eid in g[u]:
                if v == parent[u]:
                    continue
                parent[v] = u
                pedge[v] = eid
                dist[v] = dist[u] + ew[eid]
                st.append(v)
        # tout via subtree sizes computed by reverse order
        size = [1] * (n + 1)
        for u in reversed(order[1:]):
            size[parent[u]] += size[u]
        for u in range(1, n + 1):
            tout[u] = tin[u] + size[u] - 1
        bit = [0] * (n + 2)
        def add(i, v):
            while i <= n:
                bit[i] += v
                i += i & -i
        def query(i):
            s = 0
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s
        ans = []
        for q in queries:
            if q[0] == 1:
                _, u, v, w = q
                if parent[u] == v:
                    child = u
                else:
                    child = v
                delta = w - ew[pedge[child]]
                ew[pedge[child]] = w
                add(tin[child], delta)
                add(tout[child] + 1, -delta)
            else:
                _, x = q
                ans.append(dist[x] + query(tin[x]))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 5 行：`g = [[] for _ in range(n + 1)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；栈保存待处理状态 |
| 返回 | 第 52 行 `return s`；第 68 行 `return ans` |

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
    A["读题：带权树中的最短路径"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

