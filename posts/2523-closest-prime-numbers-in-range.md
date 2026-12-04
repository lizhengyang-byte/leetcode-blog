---
title: "2523. 范围内最接近的两个质数"
problem_id: "2523"
slug: "closest-prime-numbers-in-range"
difficulty: "中等"
category: "数学"
tags: ["数学", "数论", "素性测试", "筛法", "素数筛法"]
language: "Python 3"
source: "https://leetcode.cn/problems/closest-prime-numbers-in-range/"
generated: "2026-12-04"
---

# 2523. 范围内最接近的两个质数

> **难度**：中等　**主题**：数学 · 数论 · 素性测试 · 筛法 · 素数筛法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/closest-prime-numbers-in-range/)

## 一、题意与约束

给你两个正整数 `left` 和 `right` ，请你找到两个整数 `num1` 和 `num2` ，它们满足：

- `left <= nums1 < nums2 <= right` 。

- `nums1` 和 `nums2` 都是 <strong>质数</strong> 。

- `nums2 - nums1` 是满足上述条件的质数对中的 <strong>最小值</strong> 。

请你返回正整数数组 `ans = [nums1, nums2]` 。如果有多个整数对满足上述条件，请你返回 `nums1` 最小的质数对。如果不存在符合题意的质数对，请你返回 `[-1, -1]` 。

<strong>示例 1：</strong>

```
输入：left = 10, right = 19
输出：[11,13]
解释：10 到 19 之间的质数为 11 ，13 ，17 和 19 。
质数对的最小差值是 2 ，[11,13] 和 [17,19] 都可以得到最小差值。
由于 11 比 17 小，我们返回第一个质数对。
```

<strong>示例 2：</strong>

```
输入：left = 4, right = 6
输出：[-1,-1]
解释：给定范围内只有一个质数，所以题目条件无法被满足。
```

<strong>提示：</strong>

- `1 <= left <= right <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**范围内最接近的两个质数**。它被标记为「数学、数论、素性测试、筛法」，难度为「中等」。

第一层思考：先寻找不变量与封闭形式：模运算、最大公约数、组合计数或奇偶性往往能把模拟降为公式。计算时注意溢出、取模与边界。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数学**。形式化建模如下：

若运算在模 $m$ 下进行，则利用同余关系
$$a\equiv b\pmod m\ \Rightarrow\ f(a)\equiv f(b)\pmod m.$$
快速幂把 $a^n$ 拆成二进制乘积，递归式 $a^n=(a^{n/2})^2$（偶）或 $a(a^{(n-1)/2})^2$（奇），深度 $O(\log n)$。

![数学结构示意图](../assets/diagrams/math.svg)

*图：公式化：同余、最大公约数与快速幂。*

## 四、算法设计

1. 化为公式或同余式
2. 预处理必要数表
3. 按公式计算
4. 处理溢出与边界

## 五、代码实现

```python3
import math

class Solution:
    def closestPrimes(self, left: int, right: int) -> list[int]:
        if right < 2:
            return [-1, -1]
        sv = [True] * (right + 1)
        sv[0] = sv[1] = False
        for i in range(2, int(math.isqrt(right)) + 1):
            if sv[i]:
                for j in range(i * i, right + 1, i):
                    sv[j] = False
        primes = [i for i in range(left, right + 1) if sv[i]]
        if len(primes) < 2:
            return [-1, -1]
        best = None
        for a, b in zip(primes, primes[1:]):
            if best is None or b - a < best[1] - best[0]:
                best = [a, b]
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 9 行：`for i in range(2, int(math.isqrt(right)) + 1):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return [-1, -1]`；第 15 行 `return [-1, -1]` |

代码的骨架是“维护 数学 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

按定义展开或对指数/规模归纳；模运算保持同余，快速幂每轮规模减半，故结果与复杂度均成立。

## 八、复杂度分析

- **时间**：O(log n)（快速幂/欧几里得）或 O(n)（线性筛/组合递推）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 整数溢出
- 负数取模
- 0 与 1 的边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：范围内最接近的两个质数"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

