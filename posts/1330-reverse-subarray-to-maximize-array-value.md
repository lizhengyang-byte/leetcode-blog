---
title: "1330. 翻转子数组得到最大的数组值"
problem_id: "1330"
slug: "reverse-subarray-to-maximize-array-value"
difficulty: "困难"
category: "数学"
tags: ["贪心", "数组", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/reverse-subarray-to-maximize-array-value/"
generated: "2026-12-04"
---

# 1330. 翻转子数组得到最大的数组值

> **难度**：困难　**主题**：贪心 · 数组 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/reverse-subarray-to-maximize-array-value/)

## 一、题意与约束

给你一个整数数组 `nums` 。「数组值」定义为所有满足 `0 <= i < nums.length-1` 的 `|nums[i]-nums[i+1]|` 的和。

你可以选择给定数组的任意子数组，并将该子数组翻转。但你只能执行这个操作 <strong>一次</strong> 。

请你找到可行的最大 <strong>数组值</strong>。

<strong>示例 1：</strong>

```
输入：nums = [2,3,1,5,4]
输出：10
解释：通过翻转子数组 [3,1,5] ，数组变成 [2,5,1,3,4] ，数组值为 10 。
```

<strong>示例 2：</strong>

```
输入：nums = [2,4,9,24,2,1,10]
输出：68
```

<strong>提示：</strong>

- `2 <= nums.length <= 3*10⁴`

- `-10⁵<= nums[i] <= 10⁵`

- 答案保证在 32 位整数范围内。

## 二、思考过程

先抓住题目的对象与目标：**翻转子数组得到最大的数组值**。它被标记为「贪心、数组、数学」，难度为「困难」。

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
    def maxValueAfterReverse(self, nums):
        n = len(nums)
        base = sum(abs(nums[i] - nums[i - 1]) for i in range(1, n))
        gain = 0
        for i in range(1, n - 1):
            gain = max(gain, abs(nums[0] - nums[i + 1]) - abs(nums[i] - nums[i + 1]))
            gain = max(gain, abs(nums[-1] - nums[i - 1]) - abs(nums[i] - nums[i - 1]))
        mx = -float('inf')
        mn = float('inf')
        for i in range(n - 1):
            a, b = nums[i], nums[i + 1]
            mx = max(mx, min(a, b))
            mn = min(mn, max(a, b))
        if mx > mn:
            gain = max(gain, 2 * (mx - mn))
        return base + gain

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 4 行：`base = sum(abs(nums[i] - nums[i - 1]) for i in range(1, n))` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return base + gain` |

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
    A["读题：翻转子数组得到最大的数组值"] --> B["抽象：数学"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数学** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

