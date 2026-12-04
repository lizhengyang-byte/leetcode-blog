---
title: "4037. 最多有效分割位置 II"
problem_id: "4037"
slug: "maximum-valid-split-positions-ii"
difficulty: "困难"
category: "回溯与搜索"
tags: ["数组", "数学", "枚举", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-valid-split-positions-ii/"
generated: "2026-12-04"
---

# 4037. 最多有效分割位置 II

> **难度**：困难　**主题**：数组 · 数学 · 枚举 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-valid-split-positions-ii/)

## 一、题意与约束

给你一个整数数组 `nums`。

你可以从 `nums` 中移除 <strong>至多一个</strong>元素。记 `arr` 为按原始顺序保留其余元素后得到的数组，`m` 为其长度。

如果 `arr` 的 <strong>分割位置</strong> `i` 满足以下条件，则称其为 <strong>有效的</strong>：

- `0 <= i < m - 1`，且

- `gcd(arr[0..i]) == gcd(arr[i + 1..m - 1])`。

长度为 1 的数组没有有效的分割位置。

`arr` 的 <strong>得分</strong>是有效分割位置的数量。

返回 `arr` 的 <strong>最大可能得分</strong>。

`gcd(a)` 表示数组 `a` 中所有元素的最大公约数。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [10,30,15,10]

<strong>输出：</strong> 2

<strong>解释：</strong>

一种最优解是移除 `nums[2] = 15`。此时 `arr = [10, 30, 10]`。

分割位置如下：

| 分割位置 i | gcd(arr[0..i]) | gcd(arr[i + 1..m - 1]) |
| --- | --- | --- |
| 0 | 10 | 10 |
| 1 | 10 | 10 |

所有分割位置都是有效的。因此，答案为 2。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [2,10,14]

<strong>输出：</strong> 1

<strong>解释：</strong>

一种最优解是不移除任何元素。此时 `arr = [2, 10, 14]`。

分割位置如下：

| 分割位置 i | gcd(arr[0..i]) | gcd(arr[i + 1..m - 1]) |
| --- | --- | --- |
| 0 | 2 | 2 |
| 1 | 2 | 14 |

只有下标 0 处的分割位置是有效的。因此，答案为 1。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [2,4]

<strong>输出：</strong> 0

<strong>解释：</strong>

唯一拥有分割位置的剩余数组是 `arr = [2, 4]`。

分割位置如下：

| 分割位置 i | gcd(arr[0..i]) | gcd(arr[i + 1..m - 1]) |
| --- | --- | --- |
| 0 | 2 | 4 |

没有有效的分割位置。因此，答案为 0。

<strong>提示：</strong>

- `2 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**最多有效分割位置 II**。它被标记为「数组、数学、枚举、数论」，难度为「困难」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3
from typing import List
from math import gcd
from bisect import bisect_left, bisect_right

class Solution:
    def maxValidSplits(self, nums: List[int]) -> int:
        n = len(nums)
        L = [0] * n
        R = [0] * n
        g = 0
        for i, x in enumerate(nums):
            g = gcd(g, x)
            L[i] = g
        g = 0
        for i in range(n - 1, -1, -1):
            g = gcd(g, nums[i])
            R[i] = g
        lpos = {}
        for i, v in enumerate(L):
            lpos.setdefault(v, []).append(i)
        rpos = {}
        for i, v in enumerate(R):
            rpos.setdefault(v, []).append(i)

        def cnt(pos, v, lo, hi):
            if lo > hi:
                return 0
            a = pos.get(v)
            if not a:
                return 0
            return bisect_right(a, hi) - bisect_left(a, lo)

        def update(groups, x):
            # groups cover starts 0..k, then prepend x and add empty start
            ng = []
            for v, lo, hi in groups:
                nv = gcd(v, x)
                if ng and ng[-1][0] == nv:
                    ng[-1] = (nv, ng[-1][1], hi)
                else:
                    ng.append((nv, lo, hi))
            # new empty start at k+1: previous cover 0..k
            last = (groups[-1][2] + 1) if groups else 0
            if ng and ng[-1][0] == 0:
                ng[-1] = (0, ng[-1][1], last)
            else:
                ng.append((0, last, last))
            return ng

        leftcnt = [0] * n
        groups = [(0, 0, 0)]  # k=0: only empty start 0
        for k in range(n):
            if k > 0:
                re = R[k + 1] if k + 1 < n else 0
                for gv, lo, hi in groups:
                    plo = lo - 1
                    if plo < 0:
                        plo = 0
                    phi = hi - 1
                    if phi > k - 1:
                        phi = k - 1
                    if plo <= phi:
                        leftcnt[k] += cnt(lpos, gcd(gv, re), plo, phi)
                if k == n - 1:
                    pass
            groups = update(groups, nums[k])

        rightcnt = [0] * n
        groups = []
        for k in range(n - 1, -1, -1):
            if k <= n - 3:
                lk = L[k - 1] if k > 0 else 0
                for gv, lo, hi in groups:
                    plo = lo if lo > k + 1 else k + 1
                    phi = hi if hi < n - 2 else n - 2
                    if plo <= phi:
                        rightcnt[k] += cnt(rpos, gcd(lk, gv), plo + 1, phi + 1)
            if k > 0:
                x = nums[k]
                if not groups:
                    groups = [(x, k, k)]
                else:
                    ng = []
                    if groups[0][0] == x:
                        ng.append((x, k, groups[0][2]))
                    else:
                        ng.append((x, k, k))
                    for v, lo, hi in groups:
                        nv = gcd(v, x)
                        if ng[-1][0] == nv:
                            ng[-1] = (nv, ng[-1][1], hi)
                        else:
                            ng.append((nv, lo, hi))
                    groups = ng

        best = 0
        for i in range(n - 1):
            if L[i] == R[i + 1]:
                best += 1
        for k in range(n):
            c = leftcnt[k] + rightcnt[k]
            if c > best:
                best = c
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 12 处循环；首个循环在第 11 行：`for i, x in enumerate(nums):` |
| 分支 | 27 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 27 行 `return 0`；第 30 行 `return 0` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：最多有效分割位置 II"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

