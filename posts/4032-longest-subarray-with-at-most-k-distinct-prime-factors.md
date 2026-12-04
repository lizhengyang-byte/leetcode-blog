---
title: "4032. 至多 K 个不同质因数集合的最长子数组"
problem_id: "4032"
slug: "longest-subarray-with-at-most-k-distinct-prime-factors"
difficulty: "中等"
category: "滑动窗口"
tags: ["数组", "哈希表", "数学", "数论", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-subarray-with-at-most-k-distinct-prime-factors/"
generated: "2026-12-04"
---

# 4032. 至多 K 个不同质因数集合的最长子数组

> **难度**：中等　**主题**：数组 · 哈希表 · 数学 · 数论 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-subarray-with-at-most-k-distinct-prime-factors/)

## 一、题意与约束

给你一个由正整数组成的整数数组 `nums` 和一个整数 `k`。

一个 <strong>子数组</strong> 的 <strong>质因数集合</strong> 是其所有元素的 <strong>不同</strong><strong>质</strong>因数的 <strong>并集</strong>。

返回<strong>最长子数组的长度</strong>，其质因数集合中包含的不同质因子数量不超过 `k` 。如果不存在这样的子数组，则返回 0。

<strong>子数组</strong> 是数组中一段连续 <strong>非空</strong> 的元素序列。

<strong>质数</strong> 是指在大于 1 的自然数中，除了 1 和它本身以外不再有其他因数的自然数。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [7,6,10,12,11], k = 3

<strong>输出：</strong> 3

<strong>解释：</strong>

子数组 `[6, 10, 12]`：

- 6 的不同质因数是 `{2, 3}`。

- 10 的不同质因数是 `{2, 5}`。

- 12 的不同质因数是 `{2, 3}`。

- 这些集合的并集是 `{2, 3, 5}`，包含 3 个不同质因数。

没有更长的子数组满足条件。因此，答案是 3。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [4,6,9,18], k = 4

<strong>输出：</strong> 4

<strong>解释：</strong>

整个数组 `[4, 6, 9, 18]`：

- 4 的不同质因数是 `{2}`。

- 6 的不同质因数是 `{2, 3}`。

- 9 的不同质因数是 `{3}`。

- 18 的不同质因数是 `{2, 3}`。

- 这些集合的并集是 `{2, 3}`，包含 2 个不同质因数。

因为 `2 <= 4`，所以整个数组是有效的。因此，答案是 4。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [6,10,15], k = 2

<strong>输出：</strong> 1

<strong>解释：</strong>

所有长度至少为 2 的子数组的质因数集合均为 `{2, 3, 5}`，包含 3 个不同质因数。

因为 `3 > 2`，只有长度为 1 的子数组是有效的。因此，答案是 1。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `2 <= nums[i] <= 10⁵`

- `1 <= k <= 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**至多 K 个不同质因数集合的最长子数组**。它被标记为「数组、哈希表、数学、数论」，难度为「中等」。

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
    def longestSubarray(self, nums: List[int], k: int) -> int:
        if not nums:
            return 0
        MAX = max(nums)
        spf = list(range(MAX + 1))
        for i in range(2, int(MAX ** 0.5) + 1):
            if spf[i] == i:
                for j in range(i * i, MAX + 1, i):
                    if spf[j] == j:
                        spf[j] = i

        def factors(x):
            while x > 1:
                p = spf[x]
                yield p
                while x % p == 0:
                    x //= p

        freq = {}
        left = 0
        union = 0
        ans = 0
        for right, x in enumerate(nums):
            for p in factors(x):
                freq[p] = freq.get(p, 0) + 1
                if freq[p] == 1:
                    union += 1
            while union > k:
                for p in factors(nums[left]):
                    freq[p] -= 1
                    if freq[p] == 0:
                        union -= 1
                left += 1
            ans = max(ans, right - left + 1)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 9 行：`for i in range(2, int(MAX ** 0.5) + 1):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 6 行 `return 0`；第 38 行 `return ans` |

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
    A["读题：至多 K 个不同质因数集合的最长子数组"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

