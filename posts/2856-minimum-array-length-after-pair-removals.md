---
title: "2856. 删除数对后的最小数组长度"
problem_id: "2856"
slug: "minimum-array-length-after-pair-removals"
difficulty: "中等"
category: "二分查找"
tags: ["贪心", "数组", "哈希表", "双指针", "二分查找", "计数"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-array-length-after-pair-removals/"
generated: "2026-12-05"
---

# 2856. 删除数对后的最小数组长度

> **难度**：中等　**主题**：贪心 · 数组 · 哈希表 · 双指针 · 二分查找 · 计数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-array-length-after-pair-removals/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的 <strong>非递减</strong> 整数数组 `nums` 。

你可以执行以下操作任意次：

- 选择 <strong>两个</strong>下标 `i` 和 `j` ，满足 `nums[i] < nums[j]` 。

- 将 `nums` 中下标在 `i` 和 `j` 处的元素删除。剩余元素按照原来的顺序组成新的数组，下标也重新从 <strong>0</strong> 开始编号。

请你返回一个整数，表示执行以上操作任意次后（可以执行 <strong>0</strong> 次），`nums` 数组的 <strong>最小</strong> 数组长度。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,2,3,4]

<strong>输出：</strong>0

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1716779983-AHhkVn-tcase1.gif)

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [1,1,2,2,3,3]

<strong>输出：</strong>0

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1716779979-GyQhVf-tcase2.gif)

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [1000000000,1000000000]

<strong>输出：</strong>2

<strong>解释：</strong>

由于两个数字相等，不能删除它们。

<strong>示例 4：</strong>

<strong>输入：</strong>nums = [2,3,4,4,4]

<strong>输出：</strong>1

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1716779940-qRRlHk-tcase3.gif)

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `nums` 是 <strong>非递减</strong> 数组。

## 二、思考过程

先抓住题目的对象与目标：**删除数对后的最小数组长度**。它被标记为「贪心、数组、哈希表、双指针」，难度为「中等」。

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
from collections import Counter

class Solution:
    def minLengthAfterRemovals(self, nums: List[int]) -> int:
        f = max(Counter(nums).values())
        n = len(nums)
        return max(2 * f - n, n % 2)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 7 行 `return max(2 * f - n, n % 2)` |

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
    A["读题：删除数对后的最小数组长度"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

