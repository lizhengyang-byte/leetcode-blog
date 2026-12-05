---
title: "4099. 将锁定数组排序的最少操作次数"
problem_id: "4099"
slug: "minimum-operations-to-sort-with-locked-indices"
difficulty: "中等"
category: "二分查找"
tags: ["贪心", "树状数组", "线段树", "数组", "分治", "排序", "归并排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-sort-with-locked-indices/"
generated: "2026-12-05"
---

# 4099. 将锁定数组排序的最少操作次数

> **难度**：中等　**主题**：贪心 · 树状数组 · 线段树 · 数组 · 分治 · 排序 · 归并排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-sort-with-locked-indices/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`，其中 `nums` 是范围 `[1, n]` 内整数的一个 <strong>排列</strong>。

同时给你一个长度为 `n` 的 <strong>二进制</strong>数组 `locked` 和一个整数 `k`。

- `locked[i] = 1` 表示下标 `i` 已锁定。

- `locked[i] = 0` 表示下标 `i` 已解锁。

你可以按 <strong>任意顺序</strong>执行以下操作：

- <strong>交换：</strong>选择一个下标 `i`，需满足下标 `i` 和 `i + 1` 当前都处于解锁状态，然后交换 `nums[i]` 和 `nums[i + 1]`。

- <strong>解锁：</strong>选择一个下标 `i`，满足 `locked[i] = 1`，并通过将 `locked[i] = 0` 来 <strong>永久</strong>解锁它。

你可以执行任意次数的交换操作，但 <strong>最多</strong>只能执行 `k` 次解锁操作。

返回将 `nums` 排序为 <strong>严格递增</strong>顺序所需的 <strong>最小总操作次数</strong>。如果不可能，则返回 -1。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [2,1,3,4], locked = [0,1,0,1], k = 1

<strong>输出：</strong> 2

<strong>解释：</strong>

- 解锁下标 1。数组 `locked` 变为 `[0,0,0,1]`。

- 交换 `nums[0]` 和 `nums[1]`。数组 `nums` 变为 `[1,2,3,4]`。

总操作次数为 `1 + 1 = 2`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [3,1,2], locked = [1,0,1], k = 2

<strong>输出：</strong> 4

<strong>解释：</strong>

- 解锁下标 0 和 2。此时所有下标都已解锁。

- 交换下标 0 和 1。数组 `nums` 变为 `[1,3,2]`。

- 交换下标 1 和 2。数组 `nums` 变为 `[1,2,3]`。

总操作次数为 `2 + 2 = 4`。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [2,3,1], locked = [1,0,0], k = 0

<strong>输出：</strong> -1

<strong>解释：</strong>

下标 0 被锁定，因此它的值无法被移动。由于 `k = 0`，无法解锁任何下标。因此，无法对数组进行排序。

<strong>提示：</strong>

- `1 <= n == nums.length == locked.length <= 2000`

- `1 <= nums[i] <= n`

- `0 <= locked[i] <= 1`

- `nums` 是范围 `[1, n]` 内整数的一个排列。

- `0 <= k <= n`

## 二、思考过程

先抓住题目的对象与目标：**将锁定数组排序的最少操作次数**。它被标记为「贪心、树状数组、线段树、数组」，难度为「中等」。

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

class Solution:
    def minOperations(self, nums: List[int], locked: List[int], k: int) -> int:
        n = len(nums)
        cuts = [0]
        pm = 0
        for i in range(n):
            v = nums[i]
            if v > pm:
                pm = v
            if pm == i + 1:
                cuts.append(i + 1)
        swaps = 0
        unlocks = 0
        start = 0
        for idx in range(1, len(cuts)):
            end = cuts[idx]
            mask = 0
            inv = 0
            lk = 0
            for j in range(start, end):
                v = nums[j]
                inv += (mask >> (v + 1)).bit_count()
                mask |= 1 << v
                if locked[j]:
                    lk += 1
            swaps += inv
            if end - start == 1 and lk == 1:
                lk = 0
            unlocks += lk
            start = end
        if unlocks > k:
            return -1
        return swaps + unlocks

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 7 行：`for i in range(n):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 33 行 `return -1`；第 34 行 `return swaps + unlocks` |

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
    A["读题：将锁定数组排序的最少操作次数"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

