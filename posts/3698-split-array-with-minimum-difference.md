---
title: "3698. 分割数组得到最小绝对差"
problem_id: "3698"
slug: "split-array-with-minimum-difference"
difficulty: "中等"
category: "数组与序列"
tags: ["数组", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/split-array-with-minimum-difference/"
generated: "2026-12-04"
---

# 3698. 分割数组得到最小绝对差

> **难度**：中等　**主题**：数组 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/split-array-with-minimum-difference/)

## 一、题意与约束

给你一个整数数组 `nums`。

将数组 <strong>恰好</strong>分成两个子数组 `left` 和 `right` ，使得 `left` <strong>严格递增</strong>，`right` <strong>严格递减</strong> 。

返回 `left` 与 `right` 的元素和之间 <strong>绝对差值的最小可能值</strong>。如果不存在有效的分割方案，则返回 `-1` 。

<strong>子数组</strong>是数组中连续的非空元素序列。

当数组中每个元素都严格大于其前一个元素（如果存在）时，称该数组为严格递增。

当数组中每个元素都严格小于其前一个元素（如果存在）时，称该数组为严格递减。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,3,2]

<strong>输出：</strong> 2

<strong>解释：</strong>

| i | left | right | 是否有效 | left 和 | right 和 | 绝对差值 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | [1] | [3, 2] | 是 | 1 | 5 | |1 - 5| = 4 |
| 1 | [1, 3] | [2] | 是 | 4 | 2 | |4 - 2| = 2 |

因此，最小绝对差值为 2。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,2,4,3]

<strong>输出：</strong> 4

<strong>解释：</strong>

| i | left | right | 是否有效 | left 和 | right 和 | 绝对差值 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | [1] | [2, 4, 3] | 否 | 1 | 9 | - |
| 1 | [1, 2] | [4, 3] | 是 | 3 | 7 | |3 - 7| = 4 |
| 2 | [1, 2, 4] | [3] | 是 | 7 | 3 | |7 - 3| = 4 |

因此，最小绝对差值为 4。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [3,1,2]

<strong>输出：</strong> -1

<strong>解释：</strong>

不存在有效的分割方案，因此答案为 -1。

<strong>提示：</strong>

- `2 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**分割数组得到最小绝对差**。它被标记为「数组、前缀和」，难度为「中等」。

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
    def splitArray(self, nums: List[int]) -> int:
        n = len(nums)
        inc_end = 0
        for i in range(1, n):
            if nums[i] > nums[i - 1]:
                inc_end = i
            else:
                break
        dec_start = n - 1
        for i in range(n - 2, -1, -1):
            if nums[i] > nums[i + 1]:
                dec_start = i
            else:
                break
        pre = [0] * (n + 1)
        for i in range(n):
            pre[i + 1] = pre[i] + nums[i]
        total = pre[n]
        best = None
        lo = max(0, dec_start - 1)
        hi = min(n - 2, inc_end)
        for i in range(lo, hi + 1):
            d = abs(2 * pre[i + 1] - total)
            if best is None or d < best:
                best = d
        return -1 if best is None else best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for i in range(1, n):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 28 行 `return -1 if best is None else best` |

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
    A["读题：分割数组得到最小绝对差"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

