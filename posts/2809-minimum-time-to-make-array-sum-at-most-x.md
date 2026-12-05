---
title: "2809. 使数组和小于等于 x 的最少时间"
problem_id: "2809"
slug: "minimum-time-to-make-array-sum-at-most-x"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-time-to-make-array-sum-at-most-x/"
generated: "2026-12-05"
---

# 2809. 使数组和小于等于 x 的最少时间

> **难度**：困难　**主题**：数组 · 动态规划 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-time-to-make-array-sum-at-most-x/)

## 一、题意与约束

给你两个长度相等下标从 <strong>0</strong> 开始的整数数组 `nums1` 和 `nums2` 。每一秒，对于所有下标 `0 <= i < nums1.length` ，`nums1[i]` 的值都增加 `nums2[i]` 。操作 <strong>完成后</strong> ，你可以进行如下操作：

- 选择任一满足 `0 <= i < nums1.length` 的下标 `i` ，并使 `nums1[i] = 0` 。

同时给你一个整数 `x` 。

请你返回使 `nums1` 中所有元素之和 <strong>小于等于</strong> `x` 所需要的 <strong>最少</strong> 时间，如果无法实现，那么返回 `-1` 。

<strong>示例 1：</strong>

```
输入：nums1 = [1,2,3], nums2 = [1,2,3], x = 4
输出：3
解释：
第 1 秒，我们对 i = 0 进行操作，得到 nums1 = [0,2+2,3+3] = [0,4,6] 。
第 2 秒，我们对 i = 1 进行操作，得到 nums1 = [0+1,0,6+3] = [1,0,9] 。
第 3 秒，我们对 i = 2 进行操作，得到 nums1 = [1+1,0+2,0] = [2,2,0] 。
现在 nums1 的和为 4 。不存在更少次数的操作，所以我们返回 3 。
```

<strong>示例 2：</strong>

```
输入：nums1 = [1,2,3], nums2 = [3,3,3], x = 4
输出：-1
解释：不管如何操作，nums1 的和总是会超过 x 。
```

<strong>提示：</strong>

- `1 <= nums1.length <= 10³`

- `1 <= nums1[i] <= 10³`

- `0 <= nums2[i] <= 10³`

- `nums1.length == nums2.length`

- `0 <= x <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**使数组和小于等于 x 的最少时间**。它被标记为「数组、动态规划、排序」，难度为「困难」。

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

class Solution:
    def minimumTime(self, nums1: List[int], nums2: List[int], x: int) -> int:
        n = len(nums1)
        pairs = sorted(zip(nums2, nums1))
        sum1 = sum(nums1)
        sum2 = sum(nums2)
        NEG = float('-inf')
        dp = [NEG] * (n + 1)
        dp[0] = 0
        for i in range(n):
            b, a = pairs[i]
            for j in range(i + 1, 0, -1):
                prev = dp[j - 1]
                if prev == NEG:
                    continue
                cand = prev + a + j * b
                if cand > dp[j]:
                    dp[j] = cand
        for t in range(n + 1):
            if sum1 + t * sum2 - dp[t] <= x:
                return t
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 11 行：`for i in range(n):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 22 行 `return t`；第 23 行 `return -1` |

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
    A["读题：使数组和小于等于 x 的最少时间"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

