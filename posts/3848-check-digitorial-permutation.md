---
title: "3848. 阶数数字排列"
problem_id: "3848"
slug: "check-digitorial-permutation"
difficulty: "中等"
category: "数学"
tags: ["数学", "计数"]
language: "Python 3"
source: "https://leetcode.cn/problems/check-digitorial-permutation/"
generated: "2026-12-05"
---

# 3848. 阶数数字排列

> **难度**：中等　**主题**：数学 · 计数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/check-digitorial-permutation/)

## 一、题意与约束

给你一个整数 `n`。

如果一个数字的所有位数的 <strong>阶乘</strong>之和 <strong>等于</strong>数字本身，则称其为 <strong>阶数数字</strong>（<strong>digitorial</strong>）。

判断是否存在 `n` 的 <strong>任意排列</strong>（包括原始顺序），可以形成一个 <strong>阶数数字</strong>。

如果存在这样的<strong>排列</strong>，返回 `true`；否则，返回 `false`。

<strong>注意：</strong>

- 非负整数 `x` 的<strong>阶乘</strong>（记作 `x!`）是所有小于或等于 `x` 的正整数的<strong>乘积</strong>，且 `0! = 1`。

- <strong>排列</strong> 是一个数字所有位数的重新排列，<strong>且不能以零开头</strong>。任何以零开头的排列都是无效的。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 145

<strong>输出：</strong> true

<strong>解释：</strong>

数字 145 本身是一个阶数数字，因为 `1! + 4! + 5! = 1 + 24 + 120 = 145`。因此，答案为 `true`。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 10

<strong>输出：</strong> false

<strong>解释：</strong>​​​​​​​

数字 10 不是阶数数字，因为 `1! + 0! = 2` 不等于 10。同时，排列 `"01"` 是无效的，因为它以零开头。

<strong>提示：</strong>

- `1 <= n <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**阶数数字排列**。它被标记为「数学、计数」，难度为「中等」。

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
FACT = [1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880]

class Solution:
    def isDigitorialPermutation(self, n: int) -> bool:
        s = str(n)
        total = sum(FACT[int(c)] for c in s)
        return sorted(str(total)) == sorted(s)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 6 行：`total = sum(FACT[int(c)] for c in s)` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return sorted(str(total)) == sorted(s)` |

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
    A["读题：阶数数字排列"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

