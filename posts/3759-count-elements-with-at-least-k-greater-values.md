---
title: "3759. 统计合格元素的数目"
problem_id: "3759"
slug: "count-elements-with-at-least-k-greater-values"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "二分查找", "分治", "快速选择", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-elements-with-at-least-k-greater-values/"
generated: "2026-12-05"
---

# 3759. 统计合格元素的数目

> **难度**：中等　**主题**：数组 · 二分查找 · 分治 · 快速选择 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-elements-with-at-least-k-greater-values/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `k`。

如果数组 `nums` 中的某个元素满足以下条件，则称其为 <strong>合格元素</strong>：存在 <strong>至少</strong> `k` 个元素 <strong>严格大于</strong>它。

返回一个整数，表示数组 `nums` 中合格元素的总数。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [3,1,2], k = 1

<strong>输出：</strong> 2

<strong>解释：</strong>

元素 1 和 2 均有至少 `k = 1` 个元素大于它们。

没有元素比 3 更大。因此答案是 2。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [5,5,5], k = 2

<strong>输出：</strong> 0

<strong>解释：</strong>

由于所有元素都等于 5，没有任何元素比其他元素大。因此答案是 0。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `0 <= k < n`

## 二、思考过程

先抓住题目的对象与目标：**统计合格元素的数目**。它被标记为「数组、二分查找、分治、快速选择」，难度为「中等」。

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
from typing import List
import bisect

class Solution:
    def countElements(self, nums: List[int], k: int) -> int:
        a = sorted(nums)
        n = len(a)
        ans = 0
        for x in a:
            if n - bisect.bisect_right(a, x) >= k:
                ans += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 9 行：`for x in a:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return ans` |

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
    A["读题：统计合格元素的数目"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

