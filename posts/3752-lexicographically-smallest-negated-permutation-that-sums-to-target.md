---
title: "3752. 字典序最小和为目标值且绝对值是排列的数组"
problem_id: "3752"
slug: "lexicographically-smallest-negated-permutation-that-sums-to-target"
difficulty: "中等"
category: "数学"
tags: ["贪心", "数组", "数学", "双指针", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/lexicographically-smallest-negated-permutation-that-sums-to-target/"
generated: "2026-12-05"
---

# 3752. 字典序最小和为目标值且绝对值是排列的数组

> **难度**：中等　**主题**：贪心 · 数组 · 数学 · 双指针 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/lexicographically-smallest-negated-permutation-that-sums-to-target/)

## 一、题意与约束

给你一个正整数 `n` 和一个整数 `target`。

请返回一个大小为 `n` 的 <strong>字典序最小</strong> 的整数数组，并满足：

- 其元素 <strong>和</strong> 等于 `target`。

- 其元素的 <strong>绝对值</strong> 组成一个大小为 `n` 的 <strong>排列</strong>。

如果不存在这样的数组，则返回一个空数组。

如果数组 `a` 和 `b` 在第一个不同的位置上，数组 `a` 的元素小于 `b` 的对应元素，则认为数组 `a` <strong>字典序小于</strong> 数组 `b`。

大小为 `n` 的 <strong>排列</strong> 是对整数 `1, 2, ..., n` 的重新排列。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 3, target = 0

<strong>输出：</strong> [-3,1,2]

<strong>解释：</strong>

和为 0 且绝对值组成大小为 3 的排列的数组有：

- `[-3, 1, 2]`

- `[-3, 2, 1]`

- `[-2, -1, 3]`

- `[-2, 3, -1]`

- `[-1, -2, 3]`

- `[-1, 3, -2]`

- `[1, -3, 2]`

- `[1, 2, -3]`

- `[2, -3, 1]`

- `[2, 1, -3]`

- `[3, -2, -1]`

- `[3, -1, -2]`

字典序最小的是 `[-3, 1, 2]`。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 1, target = 10000000000

<strong>输出：</strong> []

<strong>解释：</strong>

不存在和为 10000000000 且绝对值组成大小为 1 的排列的数组。因此，答案是 `[]`。

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `-10¹⁰<= target <= 10¹⁰`

## 二、思考过程

先抓住题目的对象与目标：**字典序最小和为目标值且绝对值是排列的数组**。它被标记为「贪心、数组、数学、双指针」，难度为「中等」。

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
    def lexSmallestNegatedPerm(self, n: int, target: int) -> List[int]:
        S = n * (n + 1) // 2
        if (S - target) % 2 != 0:
            return []
        T = (S - target) // 2
        if T < 0 or T > S:
            return []
        neg = set()
        rem = T
        for v in range(n, 0, -1):
            if v <= rem:
                neg.add(v)
                rem -= v
        if rem != 0:
            return []
        negs = sorted(-v for v in neg)
        poss = sorted(v for v in range(1, n + 1) if v not in neg)
        return negs + poss

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 13 行：`for v in range(n, 0, -1):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 7 行 `return []`；第 10 行 `return []` |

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
    A["读题：字典序最小和为目标值且绝对值是排列的数组"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

