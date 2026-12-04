---
title: "3326. 使数组非递减的最少除法操作次数"
problem_id: "3326"
slug: "minimum-division-operations-to-make-array-non-decreasing"
difficulty: "中等"
category: "数学"
tags: ["贪心", "数组", "数学", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-division-operations-to-make-array-non-decreasing/"
generated: "2026-12-04"
---

# 3326. 使数组非递减的最少除法操作次数

> **难度**：中等　**主题**：贪心 · 数组 · 数学 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-division-operations-to-make-array-non-decreasing/)

## 一、题意与约束

给你一个整数数组 `nums` 。

一个正整数 `x` 的任何一个 <strong>严格小于</strong> `x` 的 <strong>正</strong> 因子都被称为 `x` 的 <strong>真因数</strong> 。比方说 2 是 4 的 <strong>真因数</strong>，但 6 不是 6 的 <strong>真因数</strong>。

你可以对 `nums` 的任何数字做任意次 <strong>操作</strong> ，一次 <strong>操作</strong> 中，你可以选择 `nums` 中的任意一个元素，将它除以它的 <strong>最大真因数</strong> 。

你的目标是将数组变为 <strong>非递减</strong> 的，请你返回达成这一目标需要的 <strong>最少操作</strong> 次数。

如果 <strong>无法</strong> 将数组变成非递减的，请你返回 `-1` 。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [25,7]

<strong>输出：</strong>1

<strong>解释：</strong>

通过一次操作，25 除以 5 ，`nums` 变为 `[5, 7]` 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [7,7,6]

<strong>输出：</strong>-1

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [1,1,1,1]

<strong>输出：</strong>0

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**使数组非递减的最少除法操作次数**。它被标记为「贪心、数组、数学、数论」，难度为「中等」。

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
from typing import List

class Solution:
    def minOperations(self, nums: List[int]) -> int:
        isp = [True] * 1001
        primes = []
        for i in range(2, 1001):
            if isp[i]:
                primes.append(i)
                for j in range(i * i, 1001, i):
                    isp[j] = False
        cache = {}

        def spf(x):
            if x in cache:
                return cache[x]
            for p in primes:
                if p * p > x:
                    break
                if x % p == 0:
                    cache[x] = p
                    return p
            cache[x] = x
            return x

        prev = nums[-1]
        ops = 0
        for i in range(len(nums) - 2, -1, -1):
            x = nums[i]
            if x <= prev:
                prev = x
                continue
            p = spf(x)
            if p == x:
                return -1
            if p <= prev:
                ops += 1
                prev = p
            else:
                return -1
        return ops

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 7 行：`for i in range(2, 1001):` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 16 行 `return cache[x]`；第 22 行 `return p` |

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
    A["读题：使数组非递减的最少除法操作次数"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

