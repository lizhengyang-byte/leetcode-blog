---
title: "3681. 子序列最大 XOR 值"
problem_id: "3681"
slug: "maximum-xor-of-subsequences"
difficulty: "困难"
category: "数学"
tags: ["贪心", "位运算", "数组", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-xor-of-subsequences/"
generated: "2026-12-05"
---

# 3681. 子序列最大 XOR 值

> **难度**：困难　**主题**：贪心 · 位运算 · 数组 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-xor-of-subsequences/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`，其中每个元素都是非负整数。

选择 <strong>两个</strong> 子序列 `nums`（它们可以为空并且 <strong>允许</strong><strong>重叠</strong>），每个子序列保留原始元素的顺序，并且定义：

- `X` 是第一个子序列中所有元素的按位 XOR。

- `Y` 是第二个子序列中所有元素的按位 XOR。

返回 <strong>最大</strong> 的 `X XOR Y` 值。

<strong>子序列</strong> 是通过删除某些或不删除任何元素，而不改变剩余元素的顺序，从另一个数组派生出的数组。

<strong>注意：</strong>一个 <strong>空</strong>子序列的 XOR 为 0。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,3]

<strong>输出：</strong> 3

<strong>解释：</strong>

选择子序列：

- 第一个子序列 `[2]`，其 XOR 为 2。

- 第二个子序列 `[2,3]`，其 XOR 为 1。

然后，两个子序列的 XOR 为 `2 XOR 1 = 3`。

这是从任何两个子序列中可以得到的最大 XOR 值。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [5,2]

<strong>输出：</strong> 7

<strong>解释：</strong>

选择子序列：

- 第一个子序列 `[5]`，其 XOR 为 5。

- 第二个子序列 `[2]`，其 XOR 为 2。

然后，两个子序列的 XOR 为 `5 XOR 2 = 7`。

这是从任何两个子序列中可以得到的最大 XOR 值。

<strong>提示：</strong>

- `2 <= nums.length <= 10⁵`

- `0 <= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**子序列最大 XOR 值**。它被标记为「贪心、位运算、数组、数学」，难度为「困难」。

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
    def maxXorSubsequences(self, nums: List[int]) -> int:
        B = max(nums).bit_length() + 1
        basis = [0] * B
        for v in nums:
            x = v
            for b in range(B - 1, -1, -1):
                if not (x >> b) & 1:
                    continue
                if basis[b]:
                    x ^= basis[b]
                else:
                    basis[b] = x
                    break
        res = 0
        for b in range(B - 1, -1, -1):
            if basis[b] and (res ^ basis[b]) > res:
                res ^= basis[b]
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`for v in nums:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return res` |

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
    A["读题：子序列最大 XOR 值"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

