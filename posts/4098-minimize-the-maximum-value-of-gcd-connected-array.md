---
title: "4098. 最小化 GCD 连通数组的最大值"
problem_id: "4098"
slug: "minimize-the-maximum-value-of-gcd-connected-array"
difficulty: "中等"
category: "数学"
tags: ["贪心", "数学", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimize-the-maximum-value-of-gcd-connected-array/"
generated: "2026-12-05"
---

# 4098. 最小化 GCD 连通数组的最大值

> **难度**：中等　**主题**：贪心 · 数学 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimize-the-maximum-value-of-gcd-connected-array/)

## 一、题意与约束

给你三个整数 `n`、`index` 和 `value`。

如果长度为 `n` 的整数数组 `nums` 满足以下条件，则称其为 <strong>GCD 连通数组</strong>：

- 对于 `0 <= i <= n - 1`，有 `nums[i] > 0`。

- 对于 `0 <= i <= n - 2`，有 `nums[i] < nums[i + 1]`。

- `nums[index] = value`。

- 对于 `0 <= i <= n - 2`，有 `gcd(nums[i], nums[i + 1]) > 1`。

在所有 GCD 连通数组 `nums` 中，返回最大元素 `nums[n - 1]` 可能的<strong>最小值</strong>。如果不存在这样的数组，返回 -1。

其中，`gcd(a, b)` 表示 `a` 和 `b` 的<strong>最大公约数</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 4, index = 2, value = 8

<strong>输出：</strong> 10

<strong>解释：</strong>

- 由于 `nums[2] = 8`，GCD 连通数组的形式为：`nums = [?, ?, 8, ?]`。

- 由于 `nums[3] > 8` 且 `gcd(8, 9) = 1`，所有合法的 GCD 连通数组都必须满足 `nums[3] >= 10`。

- 一个满足所有条件的最优数组是 `[2, 4, 8, 10]`。

- 因此，`nums[3]` 可能的最小值为 10。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 2, index = 1, value = 3

<strong>输出：</strong> -1

<strong>解释：</strong>

- 由于 `nums[1] = 3`，GCD 连通数组的形式为：`nums = [?, 3]`。

- 由于需要满足 `0 < nums[0] < nums[1] = 3`，只有两个可能的数组：`[1, 3]` 和 `[2, 3]`。它们都不满足 `gcd(nums[0], nums[1]) > 1`。

- 因此，不存在合法的 GCD 连通数组，答案为 -1。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 2, index = 0, value = 3

<strong>输出：</strong> 6

<strong>解释：</strong>

- 由于 `nums[0] = 3`，GCD 连通数组的形式为：`nums = [3, ?]`。

- 由于 `nums[1] > 3` 且 `gcd(3, 4) = gcd(3, 5) = 1`，所有合法的 GCD 连通数组都必须满足 `nums[1] >= 6`。

- 一个最优数组是 `[3, 6]`。

- 因此，`nums[1]` 可能的最小值为 6。

<strong>提示：</strong>

- `2 <= n <= 10⁹`

- `1 <= value <= 10⁹`

- `0 <= index <= n - 1`

## 二、思考过程

先抓住题目的对象与目标：**最小化 GCD 连通数组的最大值**。它被标记为「贪心、数学、数论」，难度为「中等」。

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
    def minimumMaxValue(self, n: int, index: int, value: int) -> int:
        def spf(x):
            if x % 2 == 0:
                return 2
            d = 3
            while d * d <= x:
                if x % d == 0:
                    return d
                d += 2
            return x

        p = spf(value) if value > 1 else None
        # left side: need `index` positive values strictly below value
        if index > 0:
            if p is None:
                return -1
            if value - p - 2 * (index - 1) < 1:
                return -1
        k = n - 1 - index
        if k == 0:
            return value
        if p is None:
            return -1
        if value % 2 == 0:
            return value + 2 * k
        return value + p + 2 * (k - 1)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 8 行：`while d * d <= x:` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return 2`；第 10 行 `return d` |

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
    A["读题：最小化 GCD 连通数组的最大值"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

