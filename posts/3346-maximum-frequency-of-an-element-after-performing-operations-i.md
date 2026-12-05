---
title: "3346. 执行操作后元素的最高频率 I"
problem_id: "3346"
slug: "maximum-frequency-of-an-element-after-performing-operations-i"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "二分查找", "前缀和", "排序", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-frequency-of-an-element-after-performing-operations-i/"
generated: "2026-12-05"
---

# 3346. 执行操作后元素的最高频率 I

> **难度**：中等　**主题**：数组 · 二分查找 · 前缀和 · 排序 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-frequency-of-an-element-after-performing-operations-i/)

## 一、题意与约束

给你一个整数数组 `nums` 和两个整数 `k` 和 `numOperations` 。

你必须对 `nums` 执行 <strong>操作</strong> `numOperations` 次。每次操作中，你可以：

- 选择一个下标 `i` ，它在之前的操作中 <strong>没有</strong> 被选择过。

- 将 `nums[i]` 增加范围 `[-k, k]` 中的一个整数。

在执行完所有操作以后，请你返回 `nums` 中出现 <strong>频率最高</strong> 元素的出现次数。

一个元素 `x` 的 <strong>频率</strong> 指的是它在数组中出现的次数。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,4,5], k = 1, numOperations = 2

<strong>输出：</strong>2

<strong>解释：</strong>

通过以下操作得到最高频率 2 ：

- 将 `nums[1]` 增加 0 ，`nums` 变为 `[1, 4, 5]` 。

- 将 `nums[2]` 增加 -1 ，`nums` 变为 `[1, 4, 4]` 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [5,11,20,20], k = 5, numOperations = 1

<strong>输出：</strong>2

<strong>解释：</strong>

通过以下操作得到最高频率 2 ：

- 将 `nums[1]` 增加 0 。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

- `0 <= k <= 10⁵`

- `0 <= numOperations <= nums.length`

## 二、思考过程

先抓住题目的对象与目标：**执行操作后元素的最高频率 I**。它被标记为「数组、二分查找、前缀和、排序」，难度为「中等」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
import bisect
from typing import List

class Solution:
    def maxFrequency(self, nums: List[int], k: int, numOperations: int) -> int:
        nums.sort()
        eq = {}
        for x in nums:
            eq[x] = eq.get(x, 0) + 1
        cand = set(nums)
        for a in nums:
            cand.add(a + k)
            cand.add(a - k)
        ans = 0
        for x in cand:
            lo = bisect.bisect_left(nums, x - k)
            hi = bisect.bisect_right(nums, x + k) - 1
            conv = hi - lo + 1
            ans = max(ans, min(conv, eq.get(x, 0) + numOperations))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`for x in nums:` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 20 行 `return ans` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：执行操作后元素的最高频率 I"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

