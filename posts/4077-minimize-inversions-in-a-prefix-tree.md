---
title: "4077. 前缀树中的最小逆序对数目"
problem_id: "4077"
slug: "minimize-inversions-in-a-prefix-tree"
difficulty: "困难"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/minimize-inversions-in-a-prefix-tree/"
generated: "2026-12-05"
---

# 4077. 前缀树中的最小逆序对数目

> **难度**：困难　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimize-inversions-in-a-prefix-tree/)

## 一、题意与约束

给你一个包含 `n` 个 <strong>互不相同</strong>字符串的数组 `words`，这些字符串仅由从 `'a'` 到 `'j'` 的小写英文字母组成。另给你一个整数数组 `target`，其中每个从 0 到 `n - 1` 的下标都恰好出现一次。

利用 `words` 构建一棵 <strong>前缀树</strong>：

- 根节点表示空字符串 `""`。

- 每个其他节点表示单词中一个不同的非空前缀。一个节点的父节点是通过移除其最后一个字符后得到的前缀。

- 表示完整单词 `words[i]` 的节点被标记为下标 `i`。被标记的节点也可以拥有子节点。

你可以 <strong>独立地</strong>选择 <strong>每个节点</strong> 内子节点的访问顺序。但不能改变哪个节点是子节点的父节点。

从根节点开始遍历前缀树。在访问一个节点时，若该节点被标记，则先记录它的下标。然后按照选定的顺序访问它的子节点，在移动到下一个子节点之前，先完成对当前子节点树的遍历。这是一种 <strong>先序遍历</strong>。

记录标记的下标构成一个长度为 `n` 的数组 `traversal`。设 `pos[i]` 为下标 `i` 在 `target` 中的位置。

一个 <strong>逆序对</strong>是一对位置 `(a, b)`，满足 `0 <= a < b < n` 且 `pos[traversal[a]] > pos[traversal[b]]`。

返回在所有子节点顺序的选择下，<strong>可能达到的最小逆序对数量</strong>。

字符串的 <strong>前缀</strong>是指通过从该字符串的末尾移除零个或多个字符而获得的字符串。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/03/04/screenshot-2026-03-04-at-55332pm.png)

<strong>输入：</strong> words = ["bad","bag","fig","fed"], target = [3,1,0,2]

<strong>输出：</strong> 2

<strong>解释：</strong>

先访问根节点的 `"f"` 子节点，然后再访问 `"b"` 子节点。在 `"f"` 分支内部，先访问 `"fed"` 再访问 `"fig"`。在 `"b"` 分支内部，先访问 `"bag"` 再访问 `"bad"`。

这将产生 `traversal = [3,2,1,0]`：

| 遍历位置 | 单词下标 | 单词 | 在 target 中的位置 |
| --- | --- | --- | --- |
| 0 | 3 | "fed" | 0 |
| 1 | 2 | "fig" | 3 |
| 2 | 1 | "bag" | 1 |
| 3 | 0 | "bad" | 2 |

在 `target` 中的位置分别为 `[0,3,1,2]`。逆序对是 <strong>遍历位置</strong>的对 `(1,2)` 和 `(1,3)`，因为 `3 > 1` 且 `3 > 2`。

没有任何子节点排序可以产生少于 2 个的逆序对。

<strong>示例 2：</strong>

<strong>输入：</strong> words = ["ab","ac","ba","bc"], target = [0,3,1,2]

<strong>输出：</strong> 1

<strong>解释：</strong>

先访问根节点的 `"a"` 子节点，然后再访问 `"b"` 子节点。在这些分支内部，先访问 `"ab"` 再访问 `"ac"`，以及先访问 `"bc"` 再访问 `"ba"`。

这将产生 `traversal = [0,1,3,2]`：

| 遍历位置 | 单词下标 | 单词 | 在 target 中的位置 |
| --- | --- | --- | --- |
| 0 | 0 | "ab" | 0 |
| 1 | 1 | "ac" | 2 |
| 2 | 3 | "bc" | 1 |
| 3 | 2 | "ba" | 3 |

在 `target` 中的位置分别为 `[0,2,1,3]`。唯一的逆序对是 <strong>遍历位置</strong>的对 `(1,2)`，因为 `2 > 1`。

没有任何子节点排序可以产生 0 个逆序对。

<strong>提示：</strong>

- `1 <= n == words.length <= 10⁴`

- `1 <= words[i].length <= 20`

- `words[i]` 仅包含从 `'a'` 到 `'j'` 的小写英文字母

- 所有 `words[i]` 都是 <strong>唯一</strong>的

- `0 <= target[i] <= n - 1`

- `target` 是 0 到 `n - 1` 整数的一个排列

## 二、思考过程

先抓住题目的对象与目标：**前缀树中的最小逆序对数目**。它被标记为「基础算法」，难度为「困难」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3

class Solution:
    def minInversions(self, words: list[str], target: list[int]) -> int:
        import bisect, heapq
        n = len(words)
        pos = [0] * n
        for i, t in enumerate(target):
            pos[t] = i
        children = [{}]
        mark = [-1]
        for i, w in enumerate(words):
            cur = 0
            for ch in w:
                nxt = children[cur].get(ch)
                if nxt is None:
                    nxt = len(children)
                    children[cur][ch] = nxt
                    children.append({})
                    mark.append(-1)
                cur = nxt
            mark[cur] = i
        order = []
        st = [0]
        while st:
            u = st.pop()
            order.append(u)
            for v in children[u].values():
                st.append(v)
        costs = [0] * len(children)
        lists = [None] * len(children)
        for u in reversed(order):
            chs = list(children[u].values())
            d = len(chs)
            mp = pos[mark[u]] if mark[u] >= 0 else None
            if d == 0:
                lists[u] = [mp] if mp is not None else []
                costs[u] = 0
                continue
            cc = 0
            for v in chs:
                cc += costs[v]
            fixed = 0
            if mp is not None:
                for v in chs:
                    fixed += bisect.bisect_left(lists[v], mp)
            if d == 1:
                l = list(lists[chs[0]])
                if mp is not None:
                    bisect.insort(l, mp)
                lists[u] = l
                costs[u] = cc + fixed
                continue
            C = [[0] * d for _ in range(d)]
            for i in range(d):
                li = lists[chs[i]]
                for j in range(d):
                    if i != j and li and lists[chs[j]]:
                        lj = lists[chs[j]]
                        C[i][j] = sum(bisect.bisect_left(lj, a) for a in li)
            full = 1 << d
            INF = float('inf')
            dp = [0] * full
            S = [[0] * d for _ in range(full)]
            for mask in range(1, full):
                lb = mask & -mask
                bi = lb.bit_length() - 1
                prev = mask ^ lb
                Sp = S[prev]
                Sn = S[mask]
                Ci = C[bi]
                for b2 in range(d):
                    Sn[b2] = Sp[b2] + Ci[b2]
            for mask in range(1, full):
                bestv = INF
                m2 = mask
                while m2:
                    lb = m2 & -m2
                    bi = lb.bit_length() - 1
                    m2 ^= lb
                    rest = mask ^ lb
                    v = dp[rest] + S[rest][bi]
                    if v < bestv:
                        bestv = v
                dp[mask] = bestv
            merged = list(heapq.merge(*[lists[v] for v in chs]))
            if mp is not None:
                bisect.insort(merged, mp)
            lists[u] = merged
            costs[u] = cc + fixed + dp[full - 1]
        return costs[0]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 18 处循环；首个循环在第 7 行：`for i, t in enumerate(target):` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；堆维护候选顺序 |
| 返回 | 第 90 行 `return costs[0]` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：前缀树中的最小逆序对数目"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

