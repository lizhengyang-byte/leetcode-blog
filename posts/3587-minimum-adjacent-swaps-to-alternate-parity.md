---
title: "3587. 最小相邻交换至奇偶交替"
problem_id: "3587"
slug: "minimum-adjacent-swaps-to-alternate-parity"
difficulty: "中等"
category: "数组与序列"
tags: ["贪心", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-adjacent-swaps-to-alternate-parity/"
generated: "2026-12-04"
---

# 3587. 最小相邻交换至奇偶交替

> **难度**：中等　**主题**：贪心 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-adjacent-swaps-to-alternate-parity/)

## 一、题意与约束

给你一个由互不相同的整数组成的数组 `nums` 。

在一次操作中，你可以交换任意两个 <strong>相邻</strong>元素。

在一个排列中，当所有相邻元素的奇偶性交替出现，我们认为该排列是 <strong>有效排列</strong>。这意味着每对相邻元素中一个是偶数，一个是奇数。

请返回将 `nums` 变成任意一种 <strong>有效排列</strong> 所需的最小相邻交换次数。

如果无法重排 `nums` 来获得有效排列，则返回 `-1`。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [2,4,6,5,7]

<strong>输出：</strong>3

<strong>解释：</strong>

将 5 和 6 交换，数组变成 `[2,4,5,6,7]`

将 5 和 4 交换，数组变成 `[2,5,4,6,7]`

将 6 和 7 交换，数组变成 `[2,5,4,7,6]`。此时是一个有效排列。因此答案是 3。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [2,4,5,7]

<strong>输出：</strong> 1

<strong>解释：</strong>

将 4 和 5 交换，数组变成 `[2,5,4,7]`。此时是一个有效排列。因此答案是 1。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [1,2,3]

<strong>输出：</strong> 0

<strong>解释：</strong>

数组已经是有效排列，因此不需要任何操作。

<strong>示例 4：</strong>

<strong>输入：</strong> nums = [4,5,6,8]

<strong>输出：</strong>-1

<strong>解释：</strong>

没有任何一种排列可以满足奇偶交替的要求，因此返回 -1。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `nums` 中的所有元素都是 <strong>唯一</strong> 的

## 二、思考过程

先抓住题目的对象与目标：**最小相邻交换至奇偶交替**。它被标记为「贪心、数组」，难度为「中等」。

第一层思考：数组问题的第一抓手是下标与区间。先明确要维护的是前缀、后缀、窗口还是差分，再决定扫描方向。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数组与序列**。形式化建模如下：

数组 $a_0,\ldots,a_{n-1}$ 的前缀和定义为
$$S_i=\sum_{j<i}a_j,\qquad \sum_{j=l}^{r-1}a_j=S_r-S_l.$$
差分是其逆运算：区间加 $x$ 只需修改 $d_l+=x,\ d_r-=x$，最后前缀还原。

![数组与序列结构示意图](../assets/diagrams/array.svg)

*图：前缀和：区间和化为两个前缀之差。*

## 四、算法设计

1. 确定扫描方向
2. 维护前缀/差分/窗口
3. 逐元素更新
4. 输出区间结果

## 五、代码实现

```python3
from typing import List

class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        E = [i for i, x in enumerate(nums) if x % 2 == 0]
        O = [i for i, x in enumerate(nums) if x % 2 == 1]
        n = len(nums)
        if abs(len(E) - len(O)) > 1:
            return -1

        def cost(evens_first):
            A = E if evens_first else O
            slots = range(0, n, 2)
            return sum(abs(a - b) for a, b in zip(A, slots))

        if n % 2 == 0:
            return min(cost(True), cost(False))
        return cost(len(E) > len(O))

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`E = [i for i, x in enumerate(nums) if x % 2 == 0]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `return -1`；第 14 行 `return sum(abs(a - b) for a, b in zip(A, slots))` |

代码的骨架是“维护 数组与序列 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀和归纳：$S_{i+1}=S_i+a_i$，故任意区间和可由两个前缀相减得到；差分与前缀互为逆运算。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空数组
- 单元素
- 下标越界与负数下标

## 十、算法地图

```mermaid
flowchart LR
    A["读题：最小相邻交换至奇偶交替"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

