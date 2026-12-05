---
title: "2968. 执行操作使频率分数最大"
problem_id: "2968"
slug: "apply-operations-to-maximize-frequency-score"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "二分查找", "前缀和", "排序", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/apply-operations-to-maximize-frequency-score/"
generated: "2026-12-05"
---

# 2968. 执行操作使频率分数最大

> **难度**：困难　**主题**：数组 · 二分查找 · 前缀和 · 排序 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/apply-operations-to-maximize-frequency-score/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的整数数组 `nums` 和一个整数 `k` 。

你可以对数组执行 <strong>至多</strong> `k` 次操作：

- 从数组中选择一个下标 `i` ，将 `nums[i]` <strong>增加</strong> 或者 <strong>减少</strong> `1` 。

最终数组的频率分数定义为数组中众数的 <strong>频率</strong> 。

请你返回你可以得到的 <strong>最大</strong> 频率分数。

众数指的是数组中出现次数最多的数。一个元素的频率指的是数组中这个元素的出现次数。

<strong>示例 1：</strong>

```
输入：nums = [1,2,6,4], k = 3
输出：3
解释：我们可以对数组执行以下操作：
- 选择 i = 0 ，将 nums[0] 增加 1 。得到数组 [2,2,6,4] 。
- 选择 i = 3 ，将 nums[3] 减少 1 ，得到数组 [2,2,6,3] 。
- 选择 i = 3 ，将 nums[3] 减少 1 ，得到数组 [2,2,6,2] 。
元素 2 是最终数组中的众数，出现了 3 次，所以频率分数为 3 。
3 是所有可行方案里的最大频率分数。
```

<strong>示例 2：</strong>

```
输入：nums = [1,4,4,2,4], k = 0
输出：3
解释：我们无法执行任何操作，所以得到的频率分数是原数组中众数的频率 3 。
```

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `0 <= k <= 10¹⁴`

## 二、思考过程

先抓住题目的对象与目标：**执行操作使频率分数最大**。它被标记为「数组、二分查找、前缀和、排序」，难度为「困难」。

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
    def maxFrequencyScore(self, nums: List[int], k: int) -> int:
        nums.sort()
        n = len(nums)
        pref = [0] * (n + 1)
        for i in range(n):
            pref[i + 1] = pref[i] + nums[i]
        def cost(l, r):
            mid = (l + r) // 2
            median = nums[mid]
            left = median * (mid - l) - (pref[mid] - pref[l])
            right = (pref[r + 1] - pref[mid + 1]) - median * (r - mid)
            return left + right
        ans = 1
        l = 0
        for r in range(n):
            while cost(l, r) > k:
                l += 1
            if r - l + 1 > ans:
                ans = r - l + 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 7 行：`for i in range(n):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 14 行 `return left + right`；第 22 行 `return ans` |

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
    A["读题：执行操作使频率分数最大"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

