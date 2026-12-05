---
title: "3640. 三段式数组 II"
problem_id: "3640"
slug: "trionic-array-ii"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/trionic-array-ii/"
generated: "2026-12-05"
---

# 3640. 三段式数组 II

> **难度**：困难　**主题**：数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/trionic-array-ii/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`。

<strong>三段式子数组</strong> 是一个连续子数组 `nums[l...r]`（满足 `0 <= l < r < n`），并且存在下标 `l < p < q < r`，使得：

- `nums[l...p]` <strong>严格</strong> 递增，

- `nums[p...q]` <strong>严格</strong> 递减，

- `nums[q...r]` <strong>严格</strong> 递增。

请你从数组 `nums` 的所有三段式子数组中找出和最大的那个，并返回其 <strong>最大</strong>和。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [0,-2,-1,-3,0,2,-1]

<strong>输出：</strong>-4

<strong>解释：</strong>

选择 `l = 1`, `p = 2`, `q = 3`, `r = 5`：

- `nums[l...p] = nums[1...2] = [-2, -1]` 严格递增 (`-2 < -1`)。

- `nums[p...q] = nums[2...3] = [-1, -3]` 严格递减 (`-1 > -3`)。

- `nums[q...r] = nums[3...5] = [-3, 0, 2]` 严格递增 (`-3 < 0 < 2`)。

- 和 = `(-2) + (-1) + (-3) + 0 + 2 = -4`。

<strong>示例 2:</strong>

<strong>输入:</strong> nums = [1,4,2,7]

<strong>输出:</strong> 14

<strong>解释:</strong>

选择 `l = 0`, `p = 1`, `q = 2`, `r = 3`：

- `nums[l...p] = nums[0...1] = [1, 4]` 严格递增 (`1 < 4`)。

- `nums[p...q] = nums[1...2] = [4, 2]` 严格递减 (`4 > 2`)。

- `nums[q...r] = nums[2...3] = [2, 7]` 严格递增 (`2 < 7`)。

- 和 = `1 + 4 + 2 + 7 = 14`。

<strong>提示:</strong>

- `4 <= n = nums.length <= 10⁵`

- `-10⁹<= nums[i] <= 10⁹`

- 保证至少存在一个三段式子数组。

## 二、思考过程

先抓住题目的对象与目标：**三段式数组 II**。它被标记为「数组、动态规划」，难度为「困难」。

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
    def maxSumTrionic(self, nums: List[int]) -> int:
        n = len(nums)
        NEG = -10**18
        inc1 = [NEG] * n
        dec2 = [NEG] * n
        inc3 = [NEG] * n
        for i in range(1, n):
            if nums[i] > nums[i-1]:
                inc1[i] = nums[i] + (nums[i-1] if inc1[i-1] == NEG else max(inc1[i-1], nums[i-1]))
                if inc1[i] == nums[i] + nums[i-1] and inc1[i-1] != NEG:
                    inc1[i] = nums[i] + inc1[i-1]
        # recompute cleanly
        inc1 = [NEG] * n
        dec2 = [NEG] * n
        inc3 = [NEG] * n
        for i in range(1, n):
            if nums[i] > nums[i-1]:
                v = inc1[i-1] if inc1[i-1] != NEG else nums[i-1]
                if nums[i-1] > v: v = nums[i-1]
                inc1[i] = v + nums[i]
            if nums[i] < nums[i-1]:
                if inc1[i-1] != NEG:
                    dec2[i] = inc1[i-1] + nums[i]
                if dec2[i-1] != NEG:
                    if dec2[i] == NEG or dec2[i-1] + nums[i] > dec2[i]:
                        dec2[i] = dec2[i-1] + nums[i]
            if nums[i] > nums[i-1]:
                if dec2[i-1] != NEG:
                    inc3[i] = dec2[i-1] + nums[i]
                if inc3[i-1] != NEG:
                    if inc3[i] == NEG or inc3[i-1] + nums[i] > inc3[i]:
                        inc3[i] = inc3[i-1] + nums[i]
        return max(inc3)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 8 行：`for i in range(1, n):` |
| 分支 | 14 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 34 行 `return max(inc3)` |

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
    A["读题：三段式数组 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

