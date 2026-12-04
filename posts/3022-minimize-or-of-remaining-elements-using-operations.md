---
title: "3022. 给定操作次数内使剩余元素的或值最小"
problem_id: "3022"
slug: "minimize-or-of-remaining-elements-using-operations"
difficulty: "困难"
category: "数学"
tags: ["贪心", "位运算", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimize-or-of-remaining-elements-using-operations/"
generated: "2026-12-04"
---

# 3022. 给定操作次数内使剩余元素的或值最小

> **难度**：困难　**主题**：贪心 · 位运算 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimize-or-of-remaining-elements-using-operations/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的整数数组 `nums` 和一个整数 `k` 。

一次操作中，你可以选择 `nums` 中满足 `0 <= i < nums.length - 1` 的一个下标 `i` ，并将 `nums[i]` 和 `nums[i + 1]` 替换为数字 `nums[i] & nums[i + 1]` ，其中 `&` 表示按位 `AND` 操作。

请你返回 <strong>至多</strong> `k` 次操作以内，使 `nums` 中所有剩余元素按位 `OR` 结果的 <strong>最小值</strong> 。

<strong>示例 1：</strong>

```
输入：nums = [3,5,3,2,7], k = 2
输出：3
解释：执行以下操作：
1. 将 nums[0] 和 nums[1] 替换为 (nums[0] & nums[1]) ，得到 nums 为 [1,3,2,7] 。
2. 将 nums[2] 和 nums[3] 替换为 (nums[2] & nums[3]) ，得到 nums 为 [1,3,2] 。
最终数组的按位或值为 3 。
3 是 k 次操作以内，可以得到的剩余元素的最小按位或值。
```

<strong>示例 2：</strong>

```
输入：nums = [7,3,15,14,2,8], k = 4
输出：2
解释：执行以下操作：
1. 将 nums[0] 和 nums[1] 替换为 (nums[0] & nums[1]) ，得到 nums 为 [3,15,14,2,8] 。
2. 将 nums[0] 和 nums[1] 替换为 (nums[0] & nums[1]) ，得到 nums 为 [3,14,2,8] 。
3. 将 nums[0] 和 nums[1] 替换为 (nums[0] & nums[1]) ，得到 nums 为 [2,2,8] 。
4. 将 nums[1] 和 nums[2] 替换为 (nums[1] & nums[2]) ，得到 nums 为 [2,0] 。
最终数组的按位或值为 2 。
2 是 k 次操作以内，可以得到的剩余元素的最小按位或值。
```

<strong>示例 3：</strong>

```
输入：nums = [10,7,10,3,9,14,9,4], k = 1
输出：15
解释：不执行任何操作，nums 的按位或值为 15 。
15 是 k 次操作以内，可以得到的剩余元素的最小按位或值。
```

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `0 <= nums[i] < 2³⁰`

- `0 <= k < nums.length`

## 二、思考过程

先抓住题目的对象与目标：**给定操作次数内使剩余元素的或值最小**。它被标记为「贪心、位运算、数组」，难度为「困难」。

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
    def minOrAfterOperations(self, nums: List[int], k: int) -> int:
        n = len(nums)
        TOP = (1 << 31) - 1
        gmin = n - k
        if gmin < 1:
            gmin = 1
        def feasible(S):
            cur = TOP
            c = 0
            for x in nums:
                cur &= x
                if (cur & S) == 0:
                    c += 1
                    cur = TOP
            return c >= gmin
        S = 0
        for b in range(30, -1, -1):
            cand = S | (1 << b)
            if feasible(cand):
                S = cand
        return TOP ^ S

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 12 行：`for x in nums:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return c >= gmin`；第 23 行 `return TOP ^ S` |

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
    A["读题：给定操作次数内使剩余元素的或值最小"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

