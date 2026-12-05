---
title: "3116. 单面值组合的第 K 小金额"
problem_id: "3116"
slug: "kth-smallest-amount-with-single-denomination-combination"
difficulty: "困难"
category: "二分查找"
tags: ["位运算", "数组", "数学", "二分查找", "组合数学", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/kth-smallest-amount-with-single-denomination-combination/"
generated: "2026-12-05"
---

# 3116. 单面值组合的第 K 小金额

> **难度**：困难　**主题**：位运算 · 数组 · 数学 · 二分查找 · 组合数学 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/kth-smallest-amount-with-single-denomination-combination/)

## 一、题意与约束

给你一个整数数组 `coins` 表示不同面额的硬币，另给你一个整数 `k` 。

你有无限量的每种面额的硬币。但是，你<strong>不能</strong>组合使用不同面额的硬币。

返回使用这些硬币能制造的<strong>第</strong>`k<sup>th</sup>`<strong>小</strong> 金额。

<strong>示例 1：</strong>

<strong>输入：</strong> coins = [3,6,9], k = 3

<strong>输出：</strong> 9

<strong>解释：</strong>给定的硬币可以制造以下金额：

3元硬币产生3的倍数：3, 6, 9, 12, 15等。

6元硬币产生6的倍数：6, 12, 18, 24等。

9元硬币产生9的倍数：9, 18, 27, 36等。

所有硬币合起来可以产生：3, 6, <strong>9</strong>, 12, 15等。

<strong>示例 2：</strong>

<strong>输入：</strong>coins = [5,2], k = 7

<strong>输出：</strong>12

<strong>解释：</strong>给定的硬币可以制造以下金额：

5元硬币产生5的倍数：5, 10, 15, 20等。

2元硬币产生2的倍数：2, 4, 6, 8, 10, 12等。

所有硬币合起来可以产生：2, 4, 5, 6, 8, 10, <strong>12</strong>, 14, 15等。

<strong>提示：</strong>

- `1 <= coins.length <= 15`

- `1 <= coins[i] <= 25`

- `1 <= k <= 2 * 10⁹`

- `coins` 包含两两不同的整数。

## 二、思考过程

先抓住题目的对象与目标：**单面值组合的第 K 小金额**。它被标记为「位运算、数组、数学、二分查找」，难度为「困难」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3

class Solution:
    def findKthSmallest(self, coins: List[int], k: int) -> int:
        from math import gcd
        # deduplicate by dividing out multiples
        c = sorted(set(coins))
        keep = []
        for v in c:
            if all(v % u != 0 for u in keep):
                keep.append(v)
        c = keep
        m = len(c)
        # subset lcms
        subs = []
        for mask in range(1, 1 << m):
            l = 1
            bits = 0
            for i in range(m):
                if mask >> i & 1:
                    bits += 1
                    g = gcd(l, c[i])
                    l = l // g * c[i]
            subs.append((l, bits))
        def count(v):
            s = 0
            for l, bits in subs:
                if l <= v:
                    t = v // l
                    s += t if bits % 2 == 1 else -t
            return s
        lo, hi = 1, min(c) * k
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 8 行：`for v in c:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 30 行 `return s`；第 38 行 `return lo` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：单面值组合的第 K 小金额"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

