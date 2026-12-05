---
title: "2972. 统计移除递增子数组的数目 II"
problem_id: "2972"
slug: "count-the-number-of-incremovable-subarrays-ii"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "双指针", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-the-number-of-incremovable-subarrays-ii/"
generated: "2026-12-05"
---

# 2972. 统计移除递增子数组的数目 II

> **难度**：困难　**主题**：数组 · 双指针 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-the-number-of-incremovable-subarrays-ii/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的 <strong>正</strong> 整数数组 `nums` 。

如果 `nums` 的一个子数组满足：移除这个子数组后剩余元素 <strong>严格递增</strong> ，那么我们称这个子数组为 <strong>移除递增</strong> 子数组。比方说，`[5, 3, 4, 6, 7]` 中的 `[3, 4]` 是一个移除递增子数组，因为移除该子数组后，`[5, 3, 4, 6, 7]` 变为 `[5, 6, 7]` ，是严格递增的。

请你返回 `nums` 中 <strong>移除递增</strong> 子数组的总数目。

<strong>注意</strong> ，剩余元素为空的数组也视为是递增的。

<strong>子数组</strong> 指的是一个数组中一段非空且连续的元素序列。

<strong>示例 1：</strong>

```
输入：nums = [1,2,3,4]
输出：10
解释：10 个移除递增子数组分别为：[1], [2], [3], [4], [1,2], [2,3], [3,4], [1,2,3], [2,3,4] 和 [1,2,3,4]。移除任意一个子数组后，剩余元素都是递增的。注意，空数组不是移除递增子数组。
```

<strong>示例 2：</strong>

```
输入：nums = [6,5,7,8]
输出：7
解释：7 个移除递增子数组分别为：[5], [6], [5,7], [6,5], [5,7,8], [6,5,7] 和 [6,5,7,8] 。
nums 中只有这 7 个移除递增子数组。
```

<strong>示例 3：</strong>

```
输入：nums = [8,7,6,6]
输出：3
解释：3 个移除递增子数组分别为：[8,7,6], [7,6,6] 和 [8,7,6,6] 。注意 [8,7] 不是移除递增子数组因为移除 [8,7] 后 nums 变为 [6,6] ，它不是严格递增的。
```

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**统计移除递增子数组的数目 II**。它被标记为「数组、双指针、二分查找」，难度为「困难」。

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
    def incremovableSubarrayCount(self, nums: List[int]) -> int:
        n = len(nums)
        pref = 0
        while pref + 1 < n and nums[pref] < nums[pref + 1]:
            pref += 1
        s = n - 1
        while s - 1 >= 0 and nums[s - 1] < nums[s]:
            s -= 1
        total = 0
        last = pref + 1
        if last > n - 1:
            last = n - 1
        for l in range(0, last + 1):
            qmin = l + 1
            if s > qmin:
                qmin = s
            if l > 0 and qmin < n:
                lo, hi = qmin, n
                while lo < hi:
                    mid = (lo + hi) // 2
                    if nums[mid] > nums[l - 1]:
                        hi = mid
                    else:
                        lo = mid + 1
                qmin = lo
            total += n - qmin + 1
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`while pref + 1 < n and nums[pref] < nums[pref + 1]:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 29 行 `return total` |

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
    A["读题：统计移除递增子数组的数目 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

