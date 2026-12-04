---
title: "3671. 子序列美丽值求和"
problem_id: "3671"
slug: "sum-of-beautiful-subsequences"
difficulty: "困难"
category: "树与递归"
tags: ["树状数组", "数组", "数学", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/sum-of-beautiful-subsequences/"
generated: "2026-12-04"
---

# 3671. 子序列美丽值求和

> **难度**：困难　**主题**：树状数组 · 数组 · 数学 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/sum-of-beautiful-subsequences/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`。

对于每个 <strong>正整数</strong> `g`，定义 `g` 的 <strong>美丽值</strong>为 `g` 与 `nums` 中符合要求的子序列数量的乘积，子序列需要 <strong>严格递增</strong>且最大公约数（GCD）恰好为 `g` 。

请返回所有正整数 `g` 的 <strong>美丽值</strong>之和。

由于答案可能非常大，请返回结果对 `10⁹+ 7` 取模后的值。

<strong>子序列</strong>是一个 <strong>非空</strong>数组，可以通过从另一个数组中删除某些元素（或不删除任何元素）而保持剩余元素顺序不变得到。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,2,3]

<strong>输出：</strong>10

<strong>解释：</strong>

所有严格递增子序列及其 GCD 如下：

| 子序列 | GCD |
| --- | --- |
| [1] | 1 |
| [2] | 2 |
| [3] | 3 |
| [1,2] | 1 |
| [1,3] | 1 |
| [2,3] | 1 |
| [1,2,3] | 1 |

计算每个 GCD 的美丽值：

| GCD | 子序列数量 | 美丽值 (GCD × 数量) |
| --- | --- | --- |
| 1 | 5 | 1 × 5 = 5 |
| 2 | 1 | 2 × 1 = 2 |
| 3 | 1 | 3 × 1 = 3 |

美丽值总和为 `5 + 2 + 3 = 10`。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [4,6]

<strong>输出：</strong>12

<strong>解释：</strong>

所有严格递增子序列及其 GCD 如下：

| 子序列 | GCD |
| --- | --- |
| [4] | 4 |
| [6] | 6 |
| [4,6] | 2 |

计算每个 GCD 的美丽值：

| GCD | 子序列数量 | 美丽值 (GCD × 数量) |
| --- | --- | --- |
| 2 | 1 | 2 × 1 = 2 |
| 4 | 1 | 4 × 1 = 4 |
| 6 | 1 | 6 × 1 = 6 |

美丽值总和为 `2 + 4 + 6 = 12`。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁴`

- `1 <= nums[i] <= 7 × 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**子序列美丽值求和**。它被标记为「树状数组、数组、数学、数论」，难度为「困难」。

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
    def totalBeauty(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        mx = max(nums)
        phi = list(range(mx + 1))
        for i in range(2, mx + 1):
            if phi[i] == i:
                for j in range(i, mx + 1, i):
                    phi[j] -= phi[j] // i
        buckets = [[] for _ in range(mx + 1)]
        for v in nums:
            d = 1
            while d * d <= v:
                if v % d == 0:
                    buckets[d].append(v)
                    if d * d != v:
                        buckets[v // d].append(v)
                d += 1
        ans = 0
        for d in range(1, mx + 1):
            vals = buckets[d]
            if not vals:
                continue
            coords = sorted(set(vals))
            bit = [0] * (len(coords) + 1)
            def query(i):
                s = 0
                while i > 0:
                    s += bit[i]
                    i -= i & -i
                return s
            def update(i, x):
                m = len(coords)
                while i <= m:
                    bit[i] += x
                    i += i & -i
            import bisect
            total = 0
            for v in vals:
                idx = bisect.bisect_left(coords, v) + 1
                cnt = 1 + query(idx - 1)
                cnt %= MOD
                update(idx, cnt)
                total = (total + cnt) % MOD
            ans = (ans + phi[d] * total) % MOD
        return ans % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 7 行：`for i in range(2, mx + 1):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 32 行 `return s`；第 47 行 `return ans % MOD` |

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
    A["读题：子序列美丽值求和"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

