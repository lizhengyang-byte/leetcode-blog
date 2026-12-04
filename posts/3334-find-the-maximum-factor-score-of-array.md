---
title: "3334. 数组的最大因子得分"
problem_id: "3334"
slug: "find-the-maximum-factor-score-of-array"
difficulty: "中等"
category: "数学"
tags: ["数组", "数学", "数论", "最小公倍数"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-maximum-factor-score-of-array/"
generated: "2026-12-04"
---

# 3334. 数组的最大因子得分

> **难度**：中等　**主题**：数组 · 数学 · 数论 · 最小公倍数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-maximum-factor-score-of-array/)

## 一、题意与约束

给你一个整数数组 `nums`。

<strong>因子得分</strong>定义为数组所有元素的最小公倍数（LCM）与最大公约数（GCD）的<strong>乘积</strong>。

在 <strong>最多</strong> 移除一个元素的情况下，返回 `nums` 的<strong>最大因子得分</strong>。

<strong>注意</strong>，单个数字的 LCM 和 GCD 都是其本身，而<strong></strong><strong>空数组</strong> 的因子得分为 0。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [2,4,8,16]

<strong>输出：</strong> 64

<strong>解释：</strong>

移除数字 2 后，剩余元素的 GCD 为 4，LCM 为 16，因此最大因子得分为 `4 * 16 = 64`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,2,3,4,5]

<strong>输出：</strong> 60

<strong>解释：</strong>

无需移除任何元素即可获得最大因子得分 60。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [3]

<strong>输出：</strong> 9

<strong>提示：</strong>

- `1 <= nums.length <= 100`

- `1 <= nums[i] <= 30`

## 二、思考过程

先抓住题目的对象与目标：**数组的最大因子得分**。它被标记为「数组、数学、数论、最小公倍数」，难度为「中等」。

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
from math import gcd
class Solution:
    def maxScore(self, nums: List[int]) -> int:
        def score(arr):
            if not arr:
                return 0
            g = 0
            l = 1
            for v in arr:
                g = gcd(g, v)
                l = l * v // gcd(l, v)
            return g * l
        ans = score(nums)
        for i in range(len(nums)):
            ans = max(ans, score(nums[:i] + nums[i + 1:]))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 9 行：`for v in arr:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return 0`；第 12 行 `return g * l` |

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
    A["读题：数组的最大因子得分"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

