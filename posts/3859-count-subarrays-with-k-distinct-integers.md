---
title: "3859. 统计包含 K 个不同整数的子数组"
problem_id: "3859"
slug: "count-subarrays-with-k-distinct-integers"
difficulty: "困难"
category: "滑动窗口"
tags: ["数组", "哈希表", "计数", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-subarrays-with-k-distinct-integers/"
generated: "2026-12-05"
---

# 3859. 统计包含 K 个不同整数的子数组

> **难度**：困难　**主题**：数组 · 哈希表 · 计数 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-subarrays-with-k-distinct-integers/)

## 一、题意与约束

给你一个整数数组 `nums` 和两个整数 `k` 和 `m`。

返回一个整数，表示满足以下条件的 <strong>子数组</strong> 的数量：

- 子数组 <strong>恰好</strong> 包含 ​​​​​​​`k` 个<strong>不同的</strong> 整数。

- 在子数组中，每个 <strong>不同的</strong>整数 <strong>至少</strong>出现 `m` 次。

<strong>子数组</strong>是数组中一个连续的、<strong>非空</strong> 元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,1,2,2], k = 2, m = 2

<strong>输出：</strong> 2

<strong>解释：</strong>

满足条件的子数组为：

| 子数组 | 不同整数 | 频率 |
| --- | --- | --- |
| [1, 2, 1, 2] | {1, 2} → 2 | {1: 2, 2: 2} |
| [1, 2, 1, 2, 2] | {1, 2} → 2 | {1: 2, 2: 3} |

因此，答案是 2。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [3,1,2,4], k = 2, m = 1

<strong>输出：</strong> 3

<strong>解释：</strong>

满足条件的子数组为：

| 子数组 | 不同整数 | 频率 |
| --- | --- | --- |
| [3, 1] | {3, 1} → 2 | {3: 1, 1: 1} |
| [1, 2] | {1, 2} → 2 | {1: 1, 2: 1} |
| [2, 4] | {2, 4} → 2 | {2: 1, 4: 1} |

因此，答案是 3。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

- `1 <= k, m <= nums.length`

## 二、思考过程

先抓住题目的对象与目标：**统计包含 K 个不同整数的子数组**。它被标记为「数组、哈希表、计数、滑动窗口」，难度为「困难」。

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
class Solution:
    def countSubarrays(self, nums: list[int], k: int, m: int) -> int:
        n = len(nums)
        mp = {x: i for i, x in enumerate(set(nums))}
        V = len(mp)

        size = 4 * (n + 2)
        mn = [0] * size
        num = [0] * size
        lazy = [0] * size

        def build(o, l, r):
            num[o] = r - l + 1
            if l == r:
                return
            mid = (l + r) // 2
            build(o * 2, l, mid)
            build(o * 2 + 1, mid + 1, r)

        def apply(o, x):
            mn[o] += x
            lazy[o] += x

        def push(o):
            if lazy[o]:
                apply(o * 2, lazy[o])
                apply(o * 2 + 1, lazy[o])
                lazy[o] = 0

        def add(o, l, r, ql, qr, x):
            if ql <= l and r <= qr:
                apply(o, x)
                return
            push(o)
            mid = (l + r) // 2
            if ql <= mid:
                add(o * 2, l, mid, ql, qr, x)
            if qr > mid:
                add(o * 2 + 1, mid + 1, r, ql, qr, x)
            if mn[o * 2] < mn[o * 2 + 1]:
                mn[o] = mn[o * 2]
                num[o] = num[o * 2]
            elif mn[o * 2] > mn[o * 2 + 1]:
                mn[o] = mn[o * 2 + 1]
                num[o] = num[o * 2 + 1]
            else:
                mn[o] = mn[o * 2]
                num[o] = num[o * 2] + num[o * 2 + 1]

        def query(o, l, r, ql, qr):
            if ql <= l and r <= qr:
                return (mn[o], num[o]) if mn[o] == 0 else (mn[o], 0)
            push(o)
            mid = (l + r) // 2
            if qr <= mid:
                return query(o * 2, l, mid, ql, qr)
            if ql > mid:
                return query(o * 2 + 1, mid + 1, r, ql, qr)
            a = query(o * 2, l, mid, ql, qr)
            b = query(o * 2 + 1, mid + 1, r, ql, qr)
            if a[0] == b[0]:
                return (a[0], a[1] + b[1])
            return a if a[0] < b[0] else b

        build(1, 0, n)
        cnt = [0] * V
        occ = [[] for _ in range(V)]

        w1 = [0] * V
        w2 = [0] * V
        d1 = d2 = 0
        l1 = l2 = 0
        ans = 0

        def wadd(c, v):
            nonlocal_flag = c[v] == 0
            c[v] += 1
            return 1 if nonlocal_flag else 0

        def wrem(c, v):
            c[v] -= 1
            return 1 if c[v] == 0 else 0

        for r, x in enumerate(nums):
            v = mp[x]
            old = cnt[v]
            if old:
                last = occ[v][-1]
                if old < m:
                    add(1, 0, n, 0, last, -1)
                else:
                    p = occ[v][old - m]
                    if p + 1 <= last:
                        add(1, 0, n, p + 1, last, -1)
            cnt[v] = old + 1
            occ[v].append(r)
            if old + 1 < m:
                add(1, 0, n, 0, r, 1)
            else:
                p = occ[v][old + 1 - m]
                if p + 1 <= r:
                    add(1, 0, n, p + 1, r, 1)

            d1 += wadd(w1, v)
            while d1 > k:
                d1 -= wrem(w1, mp[nums[l1]])
                l1 += 1
            d2 += wadd(w2, v)
            while d2 > k - 1:
                d2 -= wrem(w2, mp[nums[l2]])
                l2 += 1

            lo = l1
            hi = (l2 if k > 1 else r + 1) - 1
            if lo <= hi:
                hi = min(hi, r)
                z = query(1, 0, n, lo, hi)
                if z[0] == 0:
                    ans += z[1]
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 4 行：`mp = {x: i for i, x in enumerate(set(nums))}` |
| 分支 | 26 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 15 行 `return`；第 33 行 `return` |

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
    A["读题：统计包含 K 个不同整数的子数组"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **滑动窗口** 的迁移训练。深读要把窗口合法性写成单调谓词：右端扩张只会让约束更紧，左端收缩只会让约束更松。只有满足单调性，才能用双指针；否则要换数据结构或改成分治。复杂度证明的核心是“每个下标最多被加入、移除各一次”。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
