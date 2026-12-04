---
title: "3901. 好子序列查询"
problem_id: "3901"
slug: "good-subsequence-queries"
difficulty: "困难"
category: "树与递归"
tags: ["线段树", "数组", "数学", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/good-subsequence-queries/"
generated: "2026-12-04"
---

# 3901. 好子序列查询

> **难度**：困难　**主题**：线段树 · 数组 · 数学 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/good-subsequence-queries/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `p`。

如果 `nums` 的一个 <strong>非空子序列</strong> 满足以下条件，则称其为<strong>好子序列</strong>：

- 其长度<strong>严格小于</strong> `n`。

- 其所有元素的<strong>最大公约数（GCD）</strong>恰好等于 `p`。

另给定一个长度为 `q` 的二维整数数组 `queries`，其中 `queries[i] = [ind<sub>i</sub>, val<sub>i</sub>]` 表示你需要将 `nums[ind<sub>i</sub>]` 更新为 `val<sub>i</sub>`。

在每次查询更新后，判断当前数组中是否存在<strong>任意一个好子序列</strong>。

返回一个整数，表示使得数组中存在 <strong>好子序列</strong> 的查询 <strong>次数</strong>。

<strong>子序列</strong> 是指通过删除原序列中的某些元素或不删除任何元素，并且不改变剩余元素相对顺序后得到的序列。

`gcd(a, b)` 表示 `a` 和 `b` 的<strong>最大公约数</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [4,8,12,16], p = 2, queries = [[0,3],[2,6]]

<strong>输出：</strong> 1

<strong>解释：</strong>

| i | [ind i , val i ] | 操作 | 更新后的 nums | 是否存在好子序列 |
| --- | --- | --- | --- | --- |
| 0 | [0, 3] | 将 nums[0] 更新为 3 | [3, 8, 12, 16] | 否，因为不存在最大公约数恰好为 p = 2 的子序列 |
| 1 | [2, 6] | 将 nums[2] 更新为 6 | [3, 8, 6, 16] | 是，子序列 [8, 6] 的最大公约数恰好为 p = 2 |

因此，答案是 1。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [4,5,7,8], p = 3, queries = [[0,6],[1,9],[2,3]]

<strong>输出：</strong> 2

<strong>解释：</strong>

| i | [ind i , val i ] | 操作 | 更新后的 nums | 是否存在好子序列 |
| --- | --- | --- | --- | --- |
| 0 | [0, 6] | 将 nums[0] 更新为 6 | [6, 5, 7, 8] | 否，因为不存在最大公约数恰好为 p = 3 的子序列 |
| 1 | [1, 9] | 将 nums[1] 更新为 9 | [6, 9, 7, 8] | 是，子序列 [6, 9] 的最大公约数恰好为 p = 3 |
| 2 | [2, 3] | 将 nums[2] 更新为 3 | [6, 9, 3, 8] | 是，子序列 [6, 9, 3] 的最大公约数恰好为 p = 3 |

因此，答案是 2。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [5,7,9], p = 2, queries = [[1,4],[2,8]]

<strong>输出：</strong> 0

<strong>解释：</strong>

| i | [ind i , val i ] | 操作 | 更新后的 nums | 是否存在好子序列 |
| --- | --- | --- | --- | --- |
| 0 | [1, 4] | 将 nums[1] 更新为 4 | [5, 4, 9] | 否，因为不存在最大公约数恰好为 p = 2 的子序列 |
| 1 | [2, 8] | 将 nums[2] 更新为 8 | [5, 4, 8] | 否，因为不存在最大公约数恰好为 p = 2 的子序列 |

因此，答案是 0。

<strong>提示：</strong>

- `2 <= n == nums.length <= 5 * 10⁴`

- `1 <= nums[i] <= 5 * 10⁴`

- `1 <= queries.length <= 5 * 10⁴`

- `queries[i] = [ind<sub>i</sub>, val<sub>i</sub>]`

- `1 <= val<sub>i</sub>, p <= 5 * 10⁴`

- `0 <= ind<sub>i</sub><= n - 1`

## 二、思考过程

先抓住题目的对象与目标：**好子序列查询**。它被标记为「线段树、数组、数学、数论」，难度为「困难」。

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
from math import gcd
class Solution:
    def countGoodSubseq(self, nums: list[int], p: int, queries: list[list[int]]) -> int:
        n = len(nums)
        size = 1
        while size < n:
            size <<= 1
        tr = [0] * (2 * size)
        def pull(i):
            tr[i] = gcd(tr[i << 1], tr[i << 1 | 1])
        def upd(pos, val):
            i = pos + size
            tr[i] = val
            i >>= 1
            while i:
                pull(i)
                i >>= 1
        def qry(l, r):
            res = 0
            l += size; r += size
            while l < r:
                if l & 1:
                    res = gcd(res, tr[l]); l += 1
                if r & 1:
                    r -= 1; res = gcd(res, tr[r])
                l >>= 1; r >>= 1
            return res
        cnt = 0
        for i, v in enumerate(nums):
            if v % p == 0:
                upd(i, v)
                cnt += 1
        ans = 0
        for idx, val in queries:
            if nums[idx] % p == 0:
                cnt -= 1
            if val % p == 0:
                upd(idx, val); cnt += 1
            else:
                upd(idx, 0)
            nums[idx] = val
            if tr[1] != p:
                continue
            if cnt < n or n > 6:
                ans += 1
            else:
                for i in range(n):
                    if gcd(qry(0, i), qry(i + 1, n)) == p:
                        ans += 1
                        break
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 6 行：`while size < n:` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 27 行 `return res`；第 51 行 `return ans` |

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
    A["读题：好子序列查询"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

