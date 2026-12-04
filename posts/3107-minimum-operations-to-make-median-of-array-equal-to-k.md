---
title: "3107. 使数组中位数等于 K 的最少操作数"
problem_id: "3107"
slug: "minimum-operations-to-make-median-of-array-equal-to-k"
difficulty: "中等"
category: "排序与选择"
tags: ["贪心", "数组", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-make-median-of-array-equal-to-k/"
generated: "2026-12-04"
---

# 3107. 使数组中位数等于 K 的最少操作数

> **难度**：中等　**主题**：贪心 · 数组 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-make-median-of-array-equal-to-k/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个 <strong>非负</strong> 整数 `k` 。一次操作中，你可以选择任一元素 加 `1` 或者减 `1` 。

请你返回将 `nums` <strong>中位数</strong> 变为 `k` 所需要的 <strong>最少</strong> 操作次数。

一个数组的中位数指的是数组按非递减顺序排序后最中间的元素。如果数组长度为偶数，我们选择中间两个数的较大值为中位数。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [2,5,6,8,5], k = 4

<strong>输出：</strong>2

<strong>解释：</strong>我们将 `nums[1]` 和 `nums[4]` 减 `1` 得到 `[2, 4, 6, 8, 4]` 。现在数组的中位数等于 `k` 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [2,5,6,8,5], k = 7

<strong>输出：</strong>3

<strong>解释：</strong>我们将 `nums[1]` 增加 1 两次，并且将 `nums[2]` 增加 1 一次，得到 `[2, 7, 7, 8, 5]` 。

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [1,2,3,4,5,6], k = 4

<strong>输出：</strong>0

<strong>解释：</strong>数组中位数已经等于 `k` 了。

<strong>提示：</strong>

- `1 <= nums.length <= 2 * 10⁵`

- `1 <= nums[i] <= 10⁹`

- `1 <= k <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**使数组中位数等于 K 的最少操作数**。它被标记为「贪心、数组、排序」，难度为「中等」。

第一层思考：排序把无序集合变成可利用的单调结构；很多“第 k 小/相邻差/区间合并”问题在排序后只需一次线性扫描。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **排序与选择**。形式化建模如下：

排序建立全序关系 $\preceq$，使任意相邻元素满足 $a_i\preceq a_{i+1}$。比较排序的决策树下界为
$$T(n)\ge \log_2(n!)=\Theta(n\log n).$$
排序后，第 $k$ 小、相邻差与区间合并都可在线性扫描中解决。

![排序与选择结构示意图](../assets/diagrams/sort.svg)

*图：排序把无序集合变成单调序列。*

## 四、算法设计

1. 确定排序键
2. 排序或维护前 k
3. 线性扫描统计
4. 输出结果

## 五、代码实现

```python3
from typing import List


class Solution:
    def minOperationsToMakeMedianK(self, nums: List[int], k: int) -> int:
        nums.sort()
        n = len(nums)
        m = n // 2
        ans = abs(nums[m] - k)
        for i in range(m):
            if nums[i] > k:
                ans += nums[i] - k
        for i in range(m + 1, n):
            if nums[i] < k:
                ans += k - nums[i]
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 10 行：`for i in range(m):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `return ans` |

代码的骨架是“维护 排序与选择 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

比较排序的每次交换消除一个逆序；排序后全序成立。基于比较的决策树下界由 $n!$ 种可能排列推出。

## 八、复杂度分析

- **时间**：O(n log n)（比较排序）或 O(n + k)（计数排序）
- **空间**：O(n) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 比较器是否满足全序
- 相同键的稳定性
- 第 k 小从 0 还是 1 开始

## 十、算法地图

```mermaid
flowchart LR
    A["读题：使数组中位数等于 K 的最少操作数"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

