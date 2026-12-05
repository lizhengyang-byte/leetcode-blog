---
title: "3867. 数对的最大公约数之和"
problem_id: "3867"
slug: "sum-of-gcd-of-formed-pairs"
difficulty: "中等"
category: "数学"
tags: ["数组", "数学", "双指针", "数论", "排序", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/sum-of-gcd-of-formed-pairs/"
generated: "2026-12-05"
---

# 3867. 数对的最大公约数之和

> **难度**：中等　**主题**：数组 · 数学 · 双指针 · 数论 · 排序 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/sum-of-gcd-of-formed-pairs/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`。

构造一个数组 `prefixGcd`，其中对于每个下标 `i`：

- 令 `mx<sub>i</sub>= max(nums[0], nums[1], ..., nums[i])`。

- `prefixGcd[i] = gcd(nums[i], mx<sub>i</sub>)`。

在构造 `prefixGcd` 之后：

- 将 `prefixGcd` 按 <strong>非递减</strong> 顺序排序。

- 通过取 <strong>最小的未配对</strong> 元素和 <strong>最大的未配对</strong> 元素来形成数对。

- 重复此过程，直到无法再形成更多数对。

- 对于每个形成的数对，<strong>计算</strong> 两个元素的最大公约数 `gcd`。

- 如果 `n` 是奇数，`prefixGcd` 数组中的 <strong>中间</strong> 元素保持 <strong>未配对</strong> 状态，并应被忽略。

返回一个整数，表示所有形成数对的 <strong>最大公约数之和</strong>。

术语 `gcd(a, b)` 表示 `a` 和 `b` 的 <strong>最大公约数</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [2,6,4]

<strong>输出：</strong> 2

<strong>解释：</strong>

构造 `prefixGcd`：

| i | nums[i] | mx i | prefixGcd[i] |
| --- | --- | --- | --- |
| 0 | 2 | 2 | 2 |
| 1 | 6 | 6 | 6 |
| 2 | 4 | 6 | 2 |

`prefixGcd = [2, 6, 2]`。排序后形成 `[2, 2, 6]`。

将最小和最大的元素配对：`gcd(2, 6) = 2`。剩下的中间元素 2 被忽略。因此，总和为 2。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [3,6,2,8]

<strong>输出：</strong> 5

<strong>解释：</strong>

构造 `prefixGcd`：

| i | nums[i] | mx i | prefixGcd[i] |
| --- | --- | --- | --- |
| 0 | 3 | 3 | 3 |
| 1 | 6 | 6 | 6 |
| 2 | 2 | 6 | 2 |
| 3 | 8 | 8 | 8 |

`prefixGcd = [3, 6, 2, 8]`。排序后形成 `[2, 3, 6, 8]`。

形成数对：`gcd(2, 8) = 2` 和 `gcd(3, 6) = 3`。因此，总和为 `2 + 3 = 5`。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**数对的最大公约数之和**。它被标记为「数组、数学、双指针、数论」，难度为「中等」。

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
from math import gcd

class Solution:
    def gcdSum(self, nums: List[int]) -> int:
        mxi = 0
        pg = []
        for x in nums:
            mxi = max(mxi, x)
            pg.append(gcd(x, mxi))
        pg.sort()
        n = len(pg)
        ans = 0
        lo, hi = 0, n - 1
        while lo < hi:
            ans += gcd(pg[lo], pg[hi])
            lo += 1
            hi -= 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 8 行：`for x in nums:` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 19 行 `return ans` |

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
    A["读题：数对的最大公约数之和"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

