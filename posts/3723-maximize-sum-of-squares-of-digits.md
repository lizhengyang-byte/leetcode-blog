---
title: "3723. 数位平方和的最大值"
problem_id: "3723"
slug: "maximize-sum-of-squares-of-digits"
difficulty: "中等"
category: "数学"
tags: ["贪心", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-sum-of-squares-of-digits/"
generated: "2026-12-05"
---

# 3723. 数位平方和的最大值

> **难度**：中等　**主题**：贪心 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-sum-of-squares-of-digits/)

## 一、题意与约束

给你两个 <strong>正</strong>整数 `num` 和 `sum`。

如果一个正整数 `n` 满足以下两个条件，则称其为 <strong>好整数</strong> ：

- `n` 的位数 <strong>恰好</strong> 为 `num`。

- `n` 的各位数字之和 <strong>恰好</strong> 为 `sum`。

一个 <strong>好整数</strong> `n` 的 <strong>分数</strong>定义为 `n` 的各位数字的平方和。

返回一个 <strong>字符串</strong> ，表示能获得 <strong>最大</strong><strong>分数</strong>的<strong></strong><strong>好整数</strong> `n`。如果有多个可能的整数，返回 <strong>最大</strong>的那个。如果不存在这样的整数，返回一个空字符串。

<strong>示例 1:</strong>

<strong>输入:</strong> num = 2, sum = 3

<strong>输出:</strong> "30"

<strong>解释:</strong>

有 3 个好整数：12、21 和 30。

- 12 的分数是 `1²+ 2²= 5`。

- 21 的分数是 `2²+ 1²= 5`。

- 30 的分数是 `3²+ 0²= 9`。

最大分数是 9，由好整数 30 获得。因此，答案是 `"30"`。

<strong>示例 2:</strong>

<strong>输入:</strong> num = 2, sum = 17

<strong>输出:</strong> "98"

<strong>解释:</strong>

有两个好整数：89 和 98。

- 89 的分数是 `8²+ 9²= 145`。

- 98 的分数是 `9²+ 8²= 145`。

最大分数是 145。获得此分数的最大好整数是 98。因此，答案是 `"98"`。

<strong>示例 3:</strong>

<strong>输入:</strong> num = 1, sum = 10

<strong>输出:</strong> ""

<strong>解释:</strong>

不存在恰好有 1 位数字且各位数字之和为 10 的整数。因此，答案是 `""`。

<strong>提示:</strong>

- `1 <= num <= 2 * 10⁵`

- `1 <= sum <= 2 * 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**数位平方和的最大值**。它被标记为「贪心、数学」，难度为「中等」。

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
class Solution:
    def maxSumOfSquares(self, num: int, sum: int) -> str:
        if sum < 1 or sum > 9 * num:
            return ''
        q, r = divmod(sum, 9)
        digs = [9] * q + ([r] if r else []) + [0] * (num - q - (1 if r else 0))
        return ''.join(map(str, digs))

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 4 行 `return ''`；第 7 行 `return ''.join(map(str, digs))` |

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
    A["读题：数位平方和的最大值"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

