---
title: "3590. 第 K 小的路径异或和"
problem_id: "3590"
slug: "kth-smallest-path-xor-sum"
difficulty: "困难"
category: "树与递归"
tags: ["树", "深度优先搜索", "数组", "有序集合"]
language: "Python 3"
source: "https://leetcode.cn/problems/kth-smallest-path-xor-sum/"
generated: "2026-12-05"
---

# 3590. 第 K 小的路径异或和

> **难度**：困难　**主题**：树 · 深度优先搜索 · 数组 · 有序集合　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/kth-smallest-path-xor-sum/)

## 一、题意与约束

给定一棵以节点 0 为根的无向树，带有 `n` 个节点，按 0 到 `n - 1` 编号。每个节点 `i` 有一个整数值 `vals[i]`，并且它的父节点通过 `par[i]` 给出。

从根节点 0 到节点 `u` 的 <strong>路径异或和</strong> 定义为从根节点到节点 `u` 的路径上所有节点 `i` 的 `vals[i]` 的按位异或，包括节点 `u`。

给定一个 2 维整数数组 `queries`，其中 `queries[j] = [u<sub>j</sub>, k<sub>j</sub>]`。对于每个查询，找到以 `u<sub>j</sub>` 为根的子树的所有节点中，第 `k<sub>j</sub>` <strong>小</strong> 的 <strong>不同</strong> 路径异或和。如果子树中 <strong>不同</strong> 的异或路径和少于 `k<sub>j</sub>`，答案为 -1。

返回一个整数数组，其中第 `j` 个元素是第 `j` 个查询的答案。

在有根树中，节点 `v` 的子树包括 `v` 以及所有经过 `v` 到达根节点路径上的节点，即 `v` 及其后代节点。

<strong>示例 1：</strong>

<strong>输入：</strong>par = [-1,0,0], vals = [1,1,1], queries = [[0,1],[0,2],[0,3]]

<strong>输出：</strong>[0,1,-1]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/05/29/screenshot-2025-05-29-at-204434.png)

<strong>路径异或值：</strong>

- 节点 0：`1`

- 节点 1：`1 XOR 1 = 0`

- 节点 2：`1 XOR 1 = 0`

<strong>0 的子树：</strong>以节点 0 为根的子树包括节点 `[0, 1, 2]`，路径异或值为 `[1, 0, 0]`。不同的异或值为 `[0, 1]`。

<strong>查询：</strong>

- `queries[0] = [0, 1]`：节点 0 的子树中第 1 小的不同路径异或值为 0。

- `queries[1] = [0, 2]`：节点 0 的子树中第 2 小的不同路径异或值为 1。

- `queries[2] = [0, 3]`：由于子树中只有两个不同路径异或值，答案为 -1。

<strong>输出：</strong>`[0, 1, -1]`

<strong>示例 2：</strong>

<strong>输入：</strong>par = [-1,0,1], vals = [5,2,7], queries = [[0,1],[1,2],[1,3],[2,1]]

<strong>输出：</strong>[0,7,-1,0]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/05/29/screenshot-2025-05-29-at-204534.png)

<strong>路径异或值：</strong>

- 节点 0：`5`

- 节点 1：`5 XOR 2 = 7`

- 节点 2：`5 XOR 2 XOR 7 = 0`

<strong>子树与不同路径异或值：</strong>

- <strong>0 的子树：</strong>以节点 0 为根的子树包含节点 `[0, 1, 2]`，路径异或值为 `[5, 7, 0]`。不同的异或值为 `[0, 5, 7]`。

- <strong>1 的子树：</strong>以节点 1 为根的子树包含节点 `[1, 2]`，路径异或值为 `[7, 0]`。不同的异或值为 `[0, 7]`。

- <strong>2 的子树：</strong>以节点 2 为根的子树包含节点 `[2]`，路径异或值为 `[0]`。不同的异或值为 `[0]`。

<strong>查询：</strong>

- `queries[0] = [0, 1]`：节点 0 的子树中，第 1 小的不同路径异或值为 0。

- `queries[1] = [1, 2]`：节点 1 的子树中，第 2 小的不同路径异或值为 7。

- `queries[2] = [1, 3]`：由于子树中只有两个不同路径异或值，答案为 -1。

- `queries[3] = [2, 1]`：节点 2 的子树中，第 1 小的不同路径异或值为 0。

<strong>输出：</strong>`[0, 7, -1, 0]`

<strong>提示：</strong>

- `1 <= n == vals.length <= 5 * 10⁴`

- `0 <= vals[i] <= 10⁵`

- `par.length == n`

- `par[0] == -1`

- 对于 `[1, n - 1]` 中的 `i`，`0 <= par[i] < n`

- `1 <= queries.length <= 5 * 10⁴`

- `queries[j] == [u<sub>j</sub>, k<sub>j</sub>]`

- `0 <= u<sub>j</sub>< n`

- `1 <= k<sub>j</sub><= n`

- 输出保证父数组 `par` 表示一棵合法的树。

## 二、思考过程

先抓住题目的对象与目标：**第 K 小的路径异或和**。它被标记为「树、深度优先搜索、数组、有序集合」，难度为「困难」。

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
    def kthSmallest(self, par: List[int], vals: List[int], queries: List[List[int]]) -> List[int]:
        n = len(vals)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[par[i]].append(i)
        px = [0] * n
        px[0] = vals[0]

        tin = [0] * n
        tout = [0] * n
        order = []
        stack = [(0, 0)]
        while stack:
            u, st = stack.pop()
            if st == 0:
                tin[u] = len(order)
                order.append(u)
                stack.append((u, 1))
                for ch in reversed(children[u]):
                    stack.append((ch, 0))
            else:
                tout[u] = len(order)

        for u in order[1:]:
            px[u] = px[par[u]] ^ vals[u]

        size = [1] * n
        heavy = [-1] * n
        for u in reversed(order):
            mx = 0
            for ch in children[u]:
                size[u] += size[ch]
                if size[ch] > mx:
                    mx = size[ch]
                    heavy[u] = ch

        vals_sorted = sorted(set(px))
        comp = {v: i + 1 for i, v in enumerate(vals_sorted)}
        M = len(vals_sorted)
        freq = [0] * (M + 1)
        bit = [0] * (M + 1)
        distinct_cnt = 0

        def bit_add(i, d):
            while i <= M:
                bit[i] += d
                i += i & -i

        def update_value(x, d):
            nonlocal distinct_cnt
            i = comp[x]
            old = freq[i]
            freq[i] = old + d
            if old == 0 and freq[i] > 0:
                bit_add(i, 1)
                distinct_cnt += 1
            elif old > 0 and freq[i] == 0:
                bit_add(i, -1)
                distinct_cnt -= 1

        def add_subtree(u, d):
            for p in range(tin[u], tout[u]):
                update_value(px[order[p]], d)

        topbit = 1 << (M.bit_length() - 1)

        def kth(k):
            if k > distinct_cnt:
                return -1
            idx = 0
            step = topbit
            while step:
                nxt = idx + step
                if nxt <= M and bit[nxt] < k:
                    idx = nxt
                    k -= bit[nxt]
                step >>= 1
            return vals_sorted[idx]

        qby = [[] for _ in range(n)]
        for qi, (u, k) in enumerate(queries):
            qby[u].append((qi, k))
        ans = [-1] * len(queries)

        st = [(0, True, 0)]
        while st:
            u, keep, phase = st.pop()
            if phase == 0:
                st.append((u, keep, 1))
                h = heavy[u]
                if h != -1:
                    st.append((h, True, 0))
                for ch in reversed(children[u]):
                    if ch != h:
                        st.append((ch, False, 0))
            else:
                h = heavy[u]
                for ch in children[u]:
                    if ch != h:
                        add_subtree(ch, 1)
                update_value(px[u], 1)
                for qi, k in qby[u]:
                    ans[qi] = kth(k)
                if not keep:
                    add_subtree(u, -1)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 17 处循环；首个循环在第 6 行：`children = [[] for _ in range(n)]` |
| 分支 | 13 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；栈保存待处理状态 |
| 返回 | 第 72 行 `return -1`；第 81 行 `return vals_sorted[idx]` |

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
    A["读题：第 K 小的路径异或和"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

