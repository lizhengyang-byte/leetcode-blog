---
title: "3994. 划分数组的最少相邻交换次数"
problem_id: "3994"
slug: "minimum-adjacent-swaps-to-partition-array"
difficulty: "中等"
category: "数组与序列"
tags: ["贪心", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-adjacent-swaps-to-partition-array/"
generated: "2026-12-05"
---

# 3994. 划分数组的最少相邻交换次数

> **难度**：中等　**主题**：贪心 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-adjacent-swaps-to-partition-array/)

## 一、题意与约束

给你一个整数数组 `nums` 和两个整数 `a` 和 `b`，满足 `a < b`。

如果一个数组可以按顺序分成三个 <strong>连续</strong> 的部分，并且满足以下条件，则称其为 <strong>好数组</strong>：

- 第一部分中的每个元素都 <strong>小于</strong> `a`。

- 第二部分中的每个元素都 <strong>在</strong> 闭区间 `[a, b]` 内。

- 第三部分中的每个元素都 <strong>大于</strong> `b`。

这三个部分中的任意一个都 <strong>可以</strong> 为空。

在一次 <strong>相邻交换</strong> 中，你可以交换 `nums` 的两个 <strong>相邻</strong> 元素。

返回使 `nums` 成为好数组所需的 <strong>最少</strong> 相邻交换次数。由于答案可能非常大，请将其对 `10⁹+ 7` <strong>取余</strong> 后返回。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,3,2,4,5,6], a = 3, b = 4

<strong>输出：</strong> 1

<strong>解释：</strong>

- 交换 `nums[1]` 和 `nums[2]`。数组变为 `[1, 2, 3, 4, 5, 6]`。

- 这个数组是好数组，因为它可以分为 `[1, 2]`、`[3, 4]` 和 `[5, 6]`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [9,7,5,3], a = 4, b = 8

<strong>输出：</strong> 5

<strong>解释：</strong>

一种最佳交换序列如下：

- 交换 `nums[2]` 和 `nums[3]`。数组变为 `[9, 7, 3, 5]`。

- 交换 `nums[1]` 和 `nums[2]`。数组变为 `[9, 3, 7, 5]`。

- 交换 `nums[0]` 和 `nums[1]`。数组变为 `[3, 9, 7, 5]`。

- 交换 `nums[1]` 和 `nums[2]`。数组变为 `[3, 7, 9, 5]`。

- 交换 `nums[2]` 和 `nums[3]`。数组变为 `[3, 7, 5, 9]`。

- 这个数组是好数组，因为它可以分为 `[3]`、`[7, 5]` 和 `[9]`。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [3,7,5,9], a = 4, b = 8

<strong>输出：</strong> 0

<strong>解释：</strong>

该数组已经是好数组。不需要交换。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `1 <= a < b <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**划分数组的最少相邻交换次数**。它被标记为「贪心、数组」，难度为「中等」。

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

class Solution:
    def minAdjacentSwaps(self, nums: List[int], a: int, b: int) -> int:
        MOD = 10 ** 9 + 7
        cnt = [0, 0, 0]
        ans = 0
        for x in nums:
            if x < a:
                c = 0
            elif x <= b:
                c = 1
            else:
                c = 2
            # inversions: previous elements with category > c
            if c == 0:
                ans += cnt[1] + cnt[2]
            elif c == 1:
                ans += cnt[2]
            cnt[c] += 1
            ans %= MOD
        return ans % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`for x in nums:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 21 行 `return ans % MOD` |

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
    A["读题：划分数组的最少相邻交换次数"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

