---
title: "3525. 求出数组的 X 值 II"
problem_id: "3525"
slug: "find-x-value-of-array-ii"
difficulty: "困难"
category: "树与递归"
tags: ["线段树", "数组", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-x-value-of-array-ii/"
generated: "2026-12-05"
---

# 3525. 求出数组的 X 值 II

> **难度**：困难　**主题**：线段树 · 数组 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-x-value-of-array-ii/)

## 一、题意与约束

给你一个由 <strong>正整数</strong>组成的数组 `nums` 和一个 <strong>正整数</strong> `k`。同时给你一个二维数组 `queries`，其中 `queries[i] = [index<sub>i</sub>, value<sub>i</sub>, start<sub>i</sub>, x<sub>i</sub>]`。

你可以对 `nums` 执行 <strong>一次</strong>操作，移除 `nums` 的任意 <strong>后缀</strong>，使得 `nums` 仍然<strong>非空</strong>。

给定一个 `x`，`nums` 的 <strong>x值</strong>定义为执行以上操作后剩余元素的 <strong>乘积</strong>除以 `k` 的 <strong>余数</strong>为 `x` 的方案数。

对于 `queries` 中的每个查询，你需要执行以下操作，然后确定 `x<sub>i</sub>` 对应的 `nums` 的 <strong>x值</strong>：

- 将 `nums[index<sub>i</sub>]` 更新为 `value<sub>i</sub>`。仅这个更改在接下来的所有查询中保留。

- <strong>移除</strong>前缀 `nums[0..(start<sub>i</sub>- 1)]`（`nums[0..(-1)]` 表示 <strong>空前缀</strong>）。

返回一个长度为 `queries.length` 的数组 `result`，其中 `result[i]` 是第 `i` 个查询的答案。

数组的一个 <strong>前缀</strong>是从数组开始位置到任意位置的子数组。

数组的一个 <strong>后缀</strong>是从数组中任意位置开始直到结束的子数组。

<strong>子数组</strong>是数组中一段连续的元素序列。

<strong>注意</strong>：操作中所选的前缀或后缀可以是 <strong>空的</strong>。

<strong>注意</strong>：x值在本题中与问题 I 有不同的定义。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,3,4,5], k = 3, queries = [[2,2,0,2],[3,3,3,0],[0,1,0,1]]

<strong>输出：</strong> [2,2,2]

<strong>解释：</strong>

- 对于查询 0，`nums` 变为 `[1, 2, 2, 4, 5]` 。移除空前缀后，可选操作包括：

- 移除后缀 `[2, 4, 5]` ，`nums` 变为 `[1, 2]`。

- 不移除任何后缀。`nums` 保持为 `[1, 2, 2, 4, 5]`，乘积为 80，对 3 取余为 2。

- 对于查询 1，`nums` 变为 `[1, 2, 2, 3, 5]` 。移除前缀 `[1, 2, 2]` 后，可选操作包括：

- 不移除任何后缀，`nums` 为 `[3, 5]`。

- 移除后缀 `[5]` ，`nums` 为 `[3]`。

- 对于查询 2，`nums` 保持为 `[1, 2, 2, 3, 5]` 。移除空前缀后。可选操作包括：

- 移除后缀 `[2, 2, 3, 5]`。`nums` 为 `[1]`。

- 移除后缀 `[3, 5]`。`nums` 为 `[1, 2, 2]`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,2,4,8,16,32], k = 4, queries = [[0,2,0,2],[0,2,0,1]]

<strong>输出：</strong> [1,0]

<strong>解释：</strong>

- 对于查询 0，`nums` 变为 `[2, 2, 4, 8, 16, 32]`。唯一可行的操作是：

- 移除后缀 `[2, 4, 8, 16, 32]`。

- 对于查询 1，`nums` 仍为 `[2, 2, 4, 8, 16, 32]`。没有任何操作能使余数为 1。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [1,1,2,1,1], k = 2, queries = [[2,1,0,1]]

<strong>输出：</strong> [5]

<strong>提示：</strong>

- `1 <= nums[i] <= 10⁹`

- `1 <= nums.length <= 10⁵`

- `1 <= k <= 5`

- `1 <= queries.length <= 2 * 10⁴`

- `queries[i] == [index<sub>i</sub>, value<sub>i</sub>, start<sub>i</sub>, x<sub>i</sub>]`

- `0 <= index<sub>i</sub><= nums.length - 1`

- `1 <= value<sub>i</sub><= 10⁹`

- `0 <= start<sub>i</sub><= nums.length - 1`

- `0 <= x<sub>i</sub><= k - 1`

## 二、思考过程

先抓住题目的对象与目标：**求出数组的 X 值 II**。它被标记为「线段树、数组、数学」，难度为「困难」。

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
    def resultArray(self, nums: List[int], k: int, queries: List[List[int]]) -> List[int]:
        n = len(nums)
        size = 1
        while size < n:
            size <<= 1
        prod = [1] * (2 * size)
        cnts = [[0] * k for _ in range(2 * size)]
        for i in range(n):
            v = nums[i] % k
            prod[size + i] = v
            cnts[size + i][v] = 1

        def pull(p):
            lp = prod[p << 1]
            rc = cnts[p << 1 | 1]
            lc = cnts[p << 1]
            out = cnts[p]
            for t in range(k):
                out[t] = 0
            # prefixes wholly in left, plus every right prefix multiplied by left total
            for t in range(k):
                out[t] += lc[t]
            for b in range(k):
                c = rc[b]
                if c:
                    out[(lp * b) % k] += c
            prod[p] = (lp * prod[p << 1 | 1]) % k

        for p in range(size - 1, 0, -1):
            pull(p)

        def query(l, r):
            # merge nodes covering [l, r] in order
            l += size
            r += size
            left_nodes = []
            right_nodes = []
            while l <= r:
                if l & 1:
                    left_nodes.append(l)
                    l += 1
                if not (r & 1):
                    right_nodes.append(r)
                    r -= 1
                l >>= 1
                r >>= 1
            res_p = 1
            res_c = [0] * k
            for nd in left_nodes + right_nodes[::-1]:
                nc = cnts[nd]
                np_ = prod[nd]
                new = [0] * k
                for b in range(k):
                    c = nc[b]
                    if c:
                        new[(res_p * b) % k] += c
                for t in range(k):
                    new[t] += res_c[t]
                res_c = new
                res_p = (res_p * np_) % k
            return res_c

        ans = []
        for idx, val, start, x in queries:
            nums[idx] = val
            p = size + idx
            v = val % k
            prod[p] = v
            for t in range(k):
                cnts[p][t] = 0
            cnts[p][v] = 1
            p >>= 1
            while p:
                pull(p)
                p >>= 1
            if start >= n:
                ans.append(0)
            else:
                ans.append(query(start, n - 1)[x])
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 14 处循环；首个循环在第 7 行：`while size < n:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 64 行 `return res_c`；第 83 行 `return ans` |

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
    A["读题：求出数组的 X 值 II"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

