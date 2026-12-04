---
title: "3777. 使子字符串变交替的最少删除次数"
problem_id: "3777"
slug: "minimum-deletions-to-make-alternating-substring"
difficulty: "困难"
category: "树与递归"
tags: ["线段树", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-deletions-to-make-alternating-substring/"
generated: "2026-12-04"
---

# 3777. 使子字符串变交替的最少删除次数

> **难度**：困难　**主题**：线段树 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-deletions-to-make-alternating-substring/)

## 一、题意与约束

给你一个长度为 `n` 的字符串 `s`，其中仅包含字符 `'A'` 和 `'B'`。

你还获得了一个长度为 `q` 的二维整数数组 `queries`，其中每个 `queries[i]` 是以下形式之一：

- `[1, j]`：<strong>反转</strong> `s` 中下标为 `j` 的字符，即 `'A'` 变为 `'B'`（反之亦然）。此操作会修改 `s` 并影响后续查询。

- `[2, l, r]`：<strong>计算</strong> 使 <strong>子字符串</strong> `s[l..r]` 变成 <strong>交替字符串</strong> 所需的 <strong>最小</strong> 字符删除数。此操作不会修改 `s`；`s` 的长度保持为 `n`。

如果 <strong>子字符串</strong> 中不存在两个 <strong>相邻</strong> 字符 <strong>相等</strong> 的情况，则该子字符串是 <strong>交替字符串</strong>。长度为 1 的子字符串始终是交替字符串。

返回一个整数数组 `answer`，其中 `answer[i]` 是第 `i` 个类型为 `[2, l, r]` 的查询的结果。

<strong>子字符串</strong> 是字符串中一段连续的 <strong>非空</strong> 字符序列。

<strong>示例 1：</strong>

<strong>输入：</strong>s = "ABA", queries = [[2,1,2],[1,1],[2,0,2]]

<strong>输出：</strong>[0,2]

<strong>解释：</strong>

| i | queries[i] | j | l | r | 查询前的 s | s[l..r] | 结果 | 答案 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | [2, 1, 2] | - | 1 | 2 | "ABA" | "BA" | 已经是交替字符串 | 0 |
| 1 | [1, 1] | 1 | - | - | "ABA" | - | 将 s[1] 从 'B' 反转为 'A' | - |
| 2 | [2, 0, 2] | - | 0 | 2 | "AAA" | "AAA" | 删除任意两个 'A' 以得到 "A" | 2 |

因此，答案是 `[0, 2]`。

<strong>示例 2：</strong>

<strong>输入：</strong>s = "ABB", queries = [[2,0,2],[1,2],[2,0,2]]

<strong>输出：</strong>[1,0]

<strong>解释：</strong>

| i | queries[i] | j | l | r | 查询前的 s | s[l..r] | 结果 | 答案 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | [2, 0, 2] | - | 0 | 2 | "ABB" | "ABB" | 删除一个 'B' 以得到 "AB" | 1 |
| 1 | [1, 2] | 2 | - | - | "ABB" | - | 将 s[2] 从 'B' 反转为 'A' | - |
| 2 | [2, 0, 2] | - | 0 | 2 | "ABA" | "ABA" | 已经是交替字符串 | 0 |

因此，答案是 `[1, 0]`。

<strong>示例 3：</strong>

<strong>输入：</strong>s = "BABA", queries = [[2,0,3],[1,1],[2,1,3]]

<strong>输出：</strong>[0,1]

<strong>解释：</strong>

| i | queries[i] | j | l | r | 查询前的 s | s[l..r] | 结果 | 答案 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | [2, 0, 3] | - | 0 | 3 | "BABA" | "BABA" | 已经是交替字符串 | 0 |
| 1 | [1, 1] | 1 | - | - | "BABA" | - | 将 s[1] 从 'A' 反转为 'B' | - |
| 2 | [2, 1, 3] | - | 1 | 3 | "BBBA" | "BBA" | 删除一个 'B' 以得到 "BA" | 1 |

因此，答案是 `[0, 1]`。

<strong>提示：</strong>

- `1 <= n == s.length <= 10⁵`

- `s[i]` 要么是 `'A'`，要么是 `'B'`。

- `1 <= q == queries.length <= 10⁵`

- `queries[i].length == 2` 或 `3`

- `queries[i] == [1, j]` 或

- `queries[i] == [2, l, r]`

- `0 <= j <= n - 1`

- `0 <= l <= r <= n - 1`

## 二、思考过程

先抓住题目的对象与目标：**使子字符串变交替的最少删除次数**。它被标记为「线段树、字符串」，难度为「困难」。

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

class Solution:
    def minDeletions(self, s: str, queries: List[List[int]]) -> List[int]:
        n = len(s)
        nums = [1 if c == 'B' else 0 for c in s]
        size = 1
        while size < n:
            size <<= 1
        first = [0] * (2 * size)
        lastv = [0] * (2 * size)
        runs = [0] * (2 * size)
        ln = [0] * (2 * size)
        for i in range(n):
            p = size + i
            first[p] = lastv[p] = nums[i]
            runs[p] = 1
            ln[p] = 1
        for p in range(size - 1, 0, -1):
            a = 2 * p
            b = a + 1
            ln[p] = ln[a] + ln[b]
            if ln[b] == 0:
                first[p] = first[a]; lastv[p] = lastv[a]; runs[p] = runs[a]
            elif ln[a] == 0:
                first[p] = first[b]; lastv[p] = lastv[b]; runs[p] = runs[b]
            else:
                first[p] = first[a]; lastv[p] = lastv[b]
                runs[p] = runs[a] + runs[b] - (1 if lastv[a] == first[b] else 0)
        def update(idx, v):
            p = size + idx
            first[p] = lastv[p] = v
            p //= 2
            while p:
                a = 2 * p; b = a + 1
                ln[p] = ln[a] + ln[b]
                if ln[b] == 0:
                    first[p] = first[a]; lastv[p] = lastv[a]; runs[p] = runs[a]
                elif ln[a] == 0:
                    first[p] = first[b]; lastv[p] = lastv[b]; runs[p] = runs[b]
                else:
                    first[p] = first[a]; lastv[p] = lastv[b]
                    runs[p] = runs[a] + runs[b] - (1 if lastv[a] == first[b] else 0)
                p //= 2
        res = []
        for q in queries:
            if q[0] == 1:
                j = q[1]
                nums[j] ^= 1
                update(j, nums[j])
            else:
                l, r = q[1], q[2]
                # query runs in [l, r]
                cnt = 0
                prev = None
                i = l
                # iterative segment walk collecting nodes then merge
                nodes = []
                L = size + l; R = size + r + 1
                while L < R:
                    if L & 1:
                        nodes.append(L); L += 1
                    if R & 1:
                        R -= 1; nodes.append(R)
                    L //= 2; R //= 2
                # order: left nodes then reversed right nodes
                order = []
                # rebuild order properly
                L = size + l; R = size + r + 1
                left_nodes = []
                right_nodes = []
                while L < R:
                    if L & 1:
                        left_nodes.append(L); L += 1
                    if R & 1:
                        R -= 1; right_nodes.append(R)
                    L //= 2; R //= 2
                for p in left_nodes + right_nodes[::-1]:
                    if ln[p] == 0:
                        continue
                    if prev is None:
                        cnt = runs[p]
                    else:
                        cnt += runs[p] - (1 if prev == first[p] else 0)
                    prev = lastv[p]
                res.append((r - l + 1) - cnt)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 5 行：`nums = [1 if c == 'B' else 0 for c in s]` |
| 分支 | 19 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 86 行 `return res` |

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
    A["读题：使子字符串变交替的最少删除次数"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

