---
title: "3395. 唯一中间众数子序列 I"
problem_id: "3395"
slug: "subsequences-with-a-unique-middle-mode-i"
difficulty: "困难"
category: "哈希表"
tags: ["数组", "哈希表", "数学", "组合数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/subsequences-with-a-unique-middle-mode-i/"
generated: "2026-12-05"
---

# 3395. 唯一中间众数子序列 I

> **难度**：困难　**主题**：数组 · 哈希表 · 数学 · 组合数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/subsequences-with-a-unique-middle-mode-i/)

## 一、题意与约束

给你一个整数数组 `nums` ，请你求出 `nums` 中大小为 5 的 子序列 的数目，它是 <strong>唯一中间众数序列</strong> 。

由于答案可能很大，请你将答案对 `10⁹+ 7` <strong>取余</strong> 后返回。

<strong>众数</strong> 指的是一个数字序列中出现次数 <strong>最多</strong> 的元素。

如果一个数字序列众数只有一个，我们称这个序列有 <strong>唯一众数</strong> 。

一个大小为 5 的数字序列 `seq` ，如果它中间的数字（`seq[2]`）是唯一众数，那么称它是 <strong>唯一中间众数</strong> 序列。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,1,1,1,1,1]

<strong>输出：</strong>6

<strong>解释：</strong>

`[1, 1, 1, 1, 1]` 是唯一长度为 5 的子序列。1 是它的唯一中间众数。有 6 个这样的子序列，所以返回 6 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [1,2,2,3,3,4]

<strong>输出：</strong>4

<strong>解释：</strong>

`[1, 2, 2, 3, 4]` 和 `[1, 2, 3, 3, 4]` 都有唯一中间众数，因为子序列中下标为 2 的元素在子序列中出现次数最多。`[1, 2, 2, 3, 3]` 没有唯一中间众数，因为 2 和 3 都出现了两次。

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [0,1,2,3,4,5,6,7,8]

<strong>输出：</strong>0

<strong>解释：</strong>

没有长度为 5 的唯一中间众数子序列。

<strong>提示：</strong>

- `5 <= nums.length <= 1000`

- `-10⁹<= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**唯一中间众数子序列 I**。它被标记为「数组、哈希表、数学、组合数学」，难度为「困难」。

第一层思考：需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **哈希表**。形式化建模如下：

把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。

![哈希表结构示意图](../assets/diagrams/hash.svg)

*图：桶与链地址法：键经哈希进入桶，冲突串成链。*

## 四、算法设计

1. 选择键与值
2. 边扫描边插入/查询
3. 命中时更新答案
4. 处理重复键

## 五、代码实现

```python3
class Solution:
    def subsequencesWithMiddleMode(self, nums: list[int]) -> int:
        MOD = 10 ** 9 + 7
        n = len(nums)
        from collections import Counter
        right = Counter(nums)
        left = Counter()

        def c2(x):
            return x * (x - 1) // 2 if x >= 2 else 0

        pairR = sum(c2(c) for c in right.values())
        pairL = 0
        sLR = 0
        sRL2 = 0
        sLR2 = 0

        ans = 0
        for k, x in enumerate(nums):
            # move x out of right
            c = right[x]
            pairR -= c2(c)
            a, b = left.get(x, 0), c - 1
            sLR -= a * c
            sRL2 -= (c * a * a)
            sLR2 -= (a * c * c)
            if b:
                right[x] = b
                pairR += c2(b)
            else:
                del right[x]
            if a:
                sLR += a * b
                sRL2 += b * a * a
                sLR2 += a * b * b

            Lx, Rx = a, b
            L, R = k, n - k - 1

            # t >= 2
            w = 0
            w += c2(Lx) * c2(R - Rx)
            w += c2(Rx) * c2(L - Lx)
            w += Lx * Rx * (L - Lx) * (R - Rx)
            w += c2(Lx) * Rx * (R - Rx)
            w += Lx * c2(Rx) * (L - Lx)
            w += c2(Lx) * c2(Rx)

            # exclude x from global cross sums
            exLR = sLR - Lx * Rx
            exRL2 = sRL2 - Rx * Lx * Lx
            exLR2 = sLR2 - Lx * Rx * Rx

            # t == 1: one x on left; two distinct non-x on right, also != the left non-x
            if Lx and L - Lx:
                baseR = c2(R - Rx) - (pairR - c2(Rx))
                w += Lx * (baseR * (L - Lx) - ((R - Rx) * exLR - exLR2))

            # t == 1: one x on right; two distinct non-x on left, also != the right non-x
            if Rx and R - Rx:
                baseL = c2(L - Lx) - (pairL - c2(Lx))
                w += Rx * (baseL * (R - Rx) - ((L - Lx) * exLR - exRL2))

            ans = (ans + w) % MOD

            # move x into left
            a2 = a + 1
            pairL += c2(a2) - c2(a)
            sLR += a2 * b - a * b
            sRL2 += b * a2 * a2 - b * a * a
            sLR2 += a2 * b * b - a * b * b
            left[x] = a2
            if not b and x in right:
                del right[x]
        return ans % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 12 行：`pairR = sum(c2(c) for c in right.values())` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return x * (x - 1) // 2 if x >= 2 else 0`；第 75 行 `return ans % MOD` |

代码的骨架是“维护 哈希表 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。

## 八、复杂度分析

- **时间**：期望 O(n)，最坏 O(n²)（哈希退化时）
- **空间**：O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 键是否存在与键值为 0 的区分
- 重复元素计数
- 哈希冲突与最坏复杂度

## 十、算法地图

```mermaid
flowchart LR
    A["读题：唯一中间众数子序列 I"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

