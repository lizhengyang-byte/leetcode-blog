---
title: "3426. 所有安放棋子方案的曼哈顿距离"
problem_id: "3426"
slug: "manhattan-distances-of-all-arrangements-of-pieces"
difficulty: "困难"
category: "数学"
tags: ["数学", "组合数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/manhattan-distances-of-all-arrangements-of-pieces/"
generated: "2026-12-04"
---

# 3426. 所有安放棋子方案的曼哈顿距离

> **难度**：困难　**主题**：数学 · 组合数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/manhattan-distances-of-all-arrangements-of-pieces/)

## 一、题意与约束

给你三个整数 `m` ，`n` 和 `k` 。

给你一个大小为 `m x n` 的矩形格子，它包含 `k` 个没有差别的棋子。请你返回所有放置棋子的 <strong>合法方案</strong> 中，每对棋子之间的曼哈顿距离之和。

一个 <strong>合法方案</strong> 指的是将所有 `k` 个棋子都放在格子中且一个格子里 <strong>至多</strong> 只有一个棋子。

由于答案可能很大， 请你将它对 `10⁹+ 7` <strong>取余</strong> 后返回。

两个格子 `(x<sub>i</sub>, y<sub>i</sub>)` 和 `(x<sub>j</sub>, y<sub>j</sub>)` 的曼哈顿距离定义为 `|x<sub>i</sub>- x<sub>j</sub>| + |y<sub>i</sub>- y<sub>j</sub>|` 。

<strong>示例 1：</strong>

<strong>输入：</strong>m = 2, n = 2, k = 2

<strong>输出：</strong>8

<strong>解释：</strong>

放置棋子的合法方案包括：

![题面示意图](https://assets.leetcode.com/uploads/2024/12/25/4040example1.drawio)

![题面示意图](https://assets.leetcode.com/uploads/2024/12/25/untitled-diagramdrawio.png)

- 前 4 个方案中，两个棋子的曼哈顿距离都为 1 。

- 后 2 个方案中，两个棋子的曼哈顿距离都为 2 。

所以所有方案的总曼哈顿距离之和为 `1 + 1 + 1 + 1 + 2 + 2 = 8` 。

<strong>示例 2：</strong>

<strong>输入：</strong>m = 1, n = 4, k = 3

<strong>输出：</strong>20

<strong>解释：</strong>

放置棋子的合法方案包括：

![题面示意图](https://assets.leetcode.com/uploads/2024/12/25/4040example2drawio.png)

- 第一个和最后一个方案的曼哈顿距离分别为 `1 + 1 + 2 = 4` 。

- 中间两种方案的曼哈顿距离分别为 `1 + 2 + 3 = 6` 。

所以所有方案的总曼哈顿距离之和为 `4 + 6 + 6 + 4 = 20` 。

<strong>提示：</strong>

- `1 <= m, n <= 10⁵`

- `2 <= m * n <= 10⁵`

- `2 <= k <= m * n`

## 二、思考过程

先抓住题目的对象与目标：**所有安放棋子方案的曼哈顿距离**。它被标记为「数学、组合数学」，难度为「困难」。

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
    def distanceSum(self, m: int, n: int, k: int) -> int:
        MOD = 10**9 + 7
        N = m * n

        def S(L):
            return L * (L - 1) % MOD * (L + 1) % MOD * pow(6, MOD - 2, MOD) % MOD

        base = (n * n % MOD * S(m) + m * m % MOD * S(n)) % MOD

        fact = [1] * (N + 1)
        for i in range(1, N + 1):
            fact[i] = fact[i - 1] * i % MOD
        invfact = [1] * (N + 1)
        invfact[N] = pow(fact[N], MOD - 2, MOD)
        for i in range(N, 0, -1):
            invfact[i - 1] = invfact[i] * i % MOD

        def C(a, b):
            if b < 0 or b > a:
                return 0
            return fact[a] * invfact[b] % MOD * invfact[a - b] % MOD

        return C(N - 2, k - 2) * base % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 12 行：`for i in range(1, N + 1):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return L * (L - 1) % MOD * (L + 1) % MOD * pow(6, MOD - 2, MOD) `；第 21 行 `return 0` |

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
    A["读题：所有安放棋子方案的曼哈顿距离"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

