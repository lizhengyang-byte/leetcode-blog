---
title: "3891. 最大化特殊下标数目的最少增加次数"
problem_id: "3891"
slug: "minimum-increase-to-maximize-special-indices"
difficulty: "中等"
category: "动态规划"
tags: ["贪心", "数组", "动态规划", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-increase-to-maximize-special-indices/"
generated: "2026-12-05"
---

# 3891. 最大化特殊下标数目的最少增加次数

> **难度**：中等　**主题**：贪心 · 数组 · 动态规划 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-increase-to-maximize-special-indices/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`。

如果 `nums[i] > nums[i - 1]` 且 `nums[i] > nums[i + 1]`，则下标 `i` (`0 < i < n - 1`) 是 <strong>特殊的</strong>。

你可以执行操作，选择 <strong>任意</strong>下标 `i` 并将 `nums[i]` <strong>增加</strong> 1。

你的目标是：

- <strong>最大化</strong><strong>特殊</strong>下标的数量。

- <strong>最小化</strong>达到该 <strong>最大值</strong>所需的总 <strong>操作</strong>数。

返回所需的 <strong>最小</strong>总操作数。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,2]

<strong>输出：</strong> 1

<strong>解释：</strong>

- 从 `nums = [1, 2, 2]` 开始。

- 将 `nums[1]` 增加 1，数组变为 `[1, 3, 2]`。

- 最终数组是 `[1, 3, 2]`，有 1 个特殊的下标，这是可达到的最大值。

- 不可能用更少的操作达到这个数量的特殊的下标。因此，答案是 1。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [2,1,1,3]

<strong>输出：</strong> 2

<strong>解释：</strong>

- 从 `nums = [2, 1, 1, 3]` 开始。

- 在下标 1 处执行 2 次操作，数组变为 `[2, 3, 1, 3]`。

- 最终数组是 `[2, 3, 1, 3]`，有 1 个特殊的下标，这是可达到的最大值。因此，答案是 2。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [5,2,1,4,3]

<strong>输出：</strong> 4

<strong>解释：</strong>​​​​​​​​​​​​​​

- 从 `nums = [5, 2, 1, 4, 3]` 开始。

- 在下标 1 处执行 4 次操作，数组变为 `[5, 6, 1, 4, 3]`。

- 最终数组是 `[5, 6, 1, 4, 3]`，有 2 个特殊的下标，这是可达到的最大值。因此，答案是 4。​​​​​​​

<strong>提示：</strong>

- `3 <= n <= 10⁵`

- `1 <= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**最大化特殊下标数目的最少增加次数**。它被标记为「贪心、数组、动态规划、前缀和」，难度为「中等」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3

from typing import List

class Solution:
    def minIncrease(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 3:
            return 0
        # cost[i] to make i a peak (only raise nums[i]); neighbors left unchanged
        cost = [0] * n
        for i in range(1, n - 1):
            need = max(nums[i - 1], nums[i + 1]) - nums[i] + 1
            cost[i] = need if need > 0 else 0

        # dp: (peaks, cost), maximize peaks then minimize cost
        # prev2 = dp[i-2], prev1 = dp[i-1]
        prev2 = (0, 0)
        prev1 = (0, 0)
        for i in range(1, n - 1):
            take = (prev2[0] + 1, prev2[1] + cost[i])
            notake = prev1
            if take[0] > notake[0] or (take[0] == notake[0] and take[1] < notake[1]):
                cur = take
            else:
                cur = notake
            prev2, prev1 = prev1, cur
        return prev1[1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 11 行：`for i in range(1, n - 1):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 8 行 `return 0`；第 27 行 `return prev1[1]` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：最大化特殊下标数目的最少增加次数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

