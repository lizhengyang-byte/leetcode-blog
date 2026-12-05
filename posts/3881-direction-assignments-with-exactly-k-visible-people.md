---
title: "3881. 恰好看到 K 个人的方向选择"
problem_id: "3881"
slug: "direction-assignments-with-exactly-k-visible-people"
difficulty: "中等"
category: "数学"
tags: ["数学", "组合数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/direction-assignments-with-exactly-k-visible-people/"
generated: "2026-12-05"
---

# 3881. 恰好看到 K 个人的方向选择

> **难度**：中等　**主题**：数学 · 组合数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/direction-assignments-with-exactly-k-visible-people/)

## 一、题意与约束

给你三个整数 `n`、`pos` 和 `k`。

有 `n` 个人排成一排，下标从 0 到 `n - 1`。每个人 <strong>独立地</strong> 选择一个方向：

- `'L'`：只对他们 <strong>右边</strong> 的人 <strong>可见</strong>

- `'R'`：只对他们 <strong>左边</strong> 的人 <strong>可见</strong>

位于下标 `pos` 的人看其他人的方式如下：

- 一个 `i < pos` 的人可见当且仅当他们选择 `'L'`。

- 一个 `i > pos` 的人可见当且仅当他们选择 `'R'`。

返回可能的方向分配数量，使得位于下标 `pos` 的人 <strong>恰好</strong> 看到 `k` 个人。

由于答案可能很大，请将其对 `10⁹+ 7` <strong>取余</strong> 后返回。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 3, pos = 1, k = 0

<strong>输出：</strong> 2

<strong>解释：</strong>

- 下标 0 在 `pos = 1` 的左侧，下标 2 在 `pos = 1` 的右侧。

- 为了看到 `k = 0` 个人，下标 0 必须选择 `'R'`，且下标 2 必须选择 `'L'`，这样两人都不可见。

- 位于下标 1 的人可以选择 `'L'` 或 `'R'`，因为这不会影响计数。因此，答案是 2。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, pos = 2, k = 1

<strong>输出：</strong> 4

<strong>解释：</strong>

- 下标 0 和下标 1 在 `pos = 2` 的左侧，右侧没有下标。

- 为了看到 `k = 1` 个人，下标 0 或下标 1 中必须恰好有一个选择 `'L'`，另一个必须选择 `'R'`。

- 有 2 种方法可以选择哪个下标从左侧可见。

- 位于下标 2 的人可以选择 `'L'` 或 `'R'`，因为这不会影响计数。因此，答案是 `2 + 2 = 4`。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 1, pos = 0, k = 0

<strong>输出：</strong> 2

<strong>解释：</strong>

- `pos = 0` 的左侧或右侧没有下标。

- 为了看到 `k = 0` 个人，不需要额外的条件。

- 位于下标 0 的人可以选择 `'L'` 或 `'R'`。因此，答案是 2。

<strong>提示：</strong>

- `1 <= n <= 10⁵`

- `0 <= pos, k <= n - 1`

## 二、思考过程

先抓住题目的对象与目标：**恰好看到 K 个人的方向选择**。它被标记为「数学、组合数学」，难度为「中等」。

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
MOD = 10 ** 9 + 7

class Solution:
    def countVisiblePeople(self, n: int, pos: int, k: int) -> int:
        tot = pos + (n - 1 - pos)
        if k < 0 or k > tot:
            return 0
        fact = [1] * (tot + 1)
        for i in range(1, tot + 1):
            fact[i] = fact[i - 1] * i % MOD
        inv = [1] * (tot + 1)
        inv[tot] = pow(fact[tot], MOD - 2, MOD)
        for i in range(tot, 0, -1):
            inv[i - 1] = inv[i] * i % MOD
        c = fact[tot] * inv[k] % MOD * inv[tot - k] % MOD
        return 2 * c % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 9 行：`for i in range(1, tot + 1):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return 0`；第 16 行 `return 2 * c % MOD` |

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
    A["读题：恰好看到 K 个人的方向选择"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

