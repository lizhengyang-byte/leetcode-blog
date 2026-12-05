---
title: "4033. 有效 K 个不同元素子数组 I"
problem_id: "4033"
slug: "valid-k-unique-subarrays-i"
difficulty: "困难"
category: "滑动窗口"
tags: ["位运算", "树状数组", "线段树", "数组", "哈希表", "前缀和", "滑动窗口", "哈希函数"]
language: "Python 3"
source: "https://leetcode.cn/problems/valid-k-unique-subarrays-i/"
generated: "2026-12-05"
---

# 4033. 有效 K 个不同元素子数组 I

> **难度**：困难　**主题**：位运算 · 树状数组 · 线段树 · 数组 · 哈希表 · 前缀和 · 滑动窗口 · 哈希函数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/valid-k-unique-subarrays-i/)

## 一、题意与约束

给定一个整数数组 `nums` 和一个整数 `k`。

同时给定一个二维整数数组 `queries`，其中 `queries[i] = [l<sub>i</sub>, r<sub>i</sub>]` 表示子数组 `nums[l<sub>i</sub>..r<sub>i</sub>]`。

对于每个查询，如果子数组 `nums[l<sub>i</sub>..r<sub>i</sub>]` 满足以下条件，则认为该 <strong>子数组</strong>是 <strong>有效的</strong>：

- 它 <strong>恰好</strong>包含 `k` 个 <strong>不同</strong>的数字，并且

- 子数组中每个数字出现的 <strong>频率</strong>都是 <strong>偶数</strong>。

返回一个布尔数组 `ans`，其中如果 `nums[l<sub>i</sub>..r<sub>i</sub>]` 是 <strong>有效的</strong>，则 `ans[i]` 为 `true`，否则为 `false`。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,2,1], k = 2, queries = [[0,1],[0,3],[1,2]]

<strong>输出：</strong> [false,true,false]

<strong>解释：</strong>

| i | [l i , r i ] | 子数组 | 不同的数字 | 频率 | 有效性检查 |
| --- | --- | --- | --- | --- | --- |
| 0 | [0, 1] | [1, 2] | {1, 2} → 2 | {1: 1, 2: 1} | false ：元素出现的次数不是偶数。 |
| 1 | [0, 3] | [1, 2, 2, 1] | {1, 2} → 2 | {1: 2, 2: 2} | true ：恰好有 k = 2 个不同的元素，并且所有元素出现的次数都是偶数。 |
| 2 | [1, 2] | [2, 2] | {2} → 1 | {2: 2} | false ：不同元素的数量小于 k = 2 。 |

因此，`ans = [false, true, false]`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [3,3,3], k = 1, queries = [[1,2],[0,2]]

<strong>输出：</strong> [true,false]

<strong>解释：</strong>

| i | [l i , r i ] | 子数组 | 不同的数字 | 频率 | 有效性检查 |
| --- | --- | --- | --- | --- | --- |
| 0 | [1, 2] | [3, 3] | {3} → 1 | {3: 2} | true ：恰好有 k = 1 个不同的元素，并且该元素出现的次数为偶数。 |
| 1 | [0, 2] | [3, 3, 3] | {3} → 1 | {3: 3} | false ：数字 3 出现的次数不是偶数。 |

因此，`ans = [true, false]`。

<strong>提示：</strong>

- `2 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

- `1 <= k <= n`

- `1 <= queries.length <= 10⁵`

- `queries[i] == [l<sub>i</sub>, r<sub>i</sub>]`

- `0 <= l<sub>i</sub>< r<sub>i</sub><= n - 1`

## 二、思考过程

先抓住题目的对象与目标：**有效 K 个不同元素子数组 I**。它被标记为「位运算、树状数组、线段树、数组」，难度为「困难」。

第一层思考：区间答案只依赖窗口内部状态。左右端点都单调向右，扩张时加入一个元素，收缩时移除一个元素，避免每次重算整个区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **滑动窗口**。形式化建模如下：

窗口记为半开区间 $[l,r)$，维护不变量 $I(l,r)$。扩张时 $r\leftarrow r+1$，收缩时 $l\leftarrow l+1$。由于两个指针单调不减，总移动次数满足
$$\sum \Delta l+\sum \Delta r\le 2n,$$
因此整体是线性的。

![滑动窗口结构示意图](../assets/diagrams/window.svg)

*图：双指针窗口：左右端点单调右移。*

## 四、算法设计

1. 初始化左右指针与窗口状态
2. 右端扩张
3. 不合法时左端收缩
4. 每个合法窗口更新答案

## 五、代码实现

```python3
from typing import List

class Solution:
    def validSubarrays(self, nums: List[int], k: int, queries: List[List[int]]) -> List[bool]:
        n = len(nums)
        # randomized 128-bit parity label per value
        labels = {}
        seed = 0x9E3779B97F4A7C15
        def splitmix(x):
            x = (x + seed) & ((1 << 64) - 1)
            z = x
            z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & ((1 << 64) - 1)
            z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & ((1 << 64) - 1)
            z ^= z >> 31
            return z
        for v in nums:
            if v not in labels:
                labels[v] = (splitmix(v) << 64) | splitmix(v + 0x123456789ABCDEF)
        px = [0] * (n + 1)
        for i, v in enumerate(nums):
            px[i + 1] = px[i] ^ labels[v]

        by_r = [[] for _ in range(n)]
        for qi, (l, r) in enumerate(queries):
            by_r[r].append((qi, l))

        bit = [0] * (n + 1)
        def add(i, d):
            i += 1
            while i <= n:
                bit[i] += d
                i += i & -i
        def sum_(i):
            s = 0
            i += 1
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s

        ans = [False] * len(queries)
        last = {}
        for r in range(n):
            v = nums[r]
            p = last.get(v, -1)
            if p >= 0:
                add(p, -1)
            add(r, 1)
            last[v] = r
            for qi, l in by_r[r]:
                d = sum_(r) - sum_(l - 1)
                ans[qi] = (d == k and px[r + 1] == px[l])
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 16 行：`for v in nums:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 15 行 `return z`；第 39 行 `return s` |

代码的骨架是“维护 滑动窗口 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

扩张保持“候选窗口”性质，收缩移除不再可行的左端；两指针单调，故不遗漏任何合法区间。

## 八、复杂度分析

- **时间**：O(n)（左右指针各单调移动一次）
- **空间**：O(1) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 窗口收缩的停止条件
- 空窗口是否合法
- 重复元素对窗口状态的影响

## 十、算法地图

```mermaid
flowchart LR
    A["读题：有效 K 个不同元素子数组 I"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

