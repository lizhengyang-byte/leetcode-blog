---
title: "3165. 不包含相邻元素的子序列的最大和"
problem_id: "3165"
slug: "maximum-sum-of-subsequence-with-non-adjacent-elements"
difficulty: "困难"
category: "动态规划"
tags: ["线段树", "数组", "分治", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-sum-of-subsequence-with-non-adjacent-elements/"
generated: "2026-12-05"
---

# 3165. 不包含相邻元素的子序列的最大和

> **难度**：困难　**主题**：线段树 · 数组 · 分治 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-sum-of-subsequence-with-non-adjacent-elements/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个二维数组 `queries`，其中 `queries[i] = [pos<sub>i</sub>, x<sub>i</sub>]`。

对于每个查询 `i`，首先将 `nums[pos<sub>i</sub>]` 设置为 `x<sub>i</sub>`，然后计算查询 `i` 的答案，该答案为 `nums` 中 <strong>不包含相邻元素</strong>的 子序列 的 <strong>最大</strong>和。

返回所有查询的答案之和。

由于最终答案可能非常大，返回其对 `10⁹+ 7` <strong>取余</strong> 的结果。

<strong>子序列</strong> 是指从另一个数组中删除一些或不删除元素而不改变剩余元素顺序得到的数组。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [3,5,9], queries = [[1,-2],[0,-3]]

<strong>输出：</strong>21

<strong>解释：</strong>

执行第 1 个查询后，`nums = [3,-2,9]`，不包含相邻元素的子序列的最大和为 `3 + 9 = 12`。

执行第 2 个查询后，`nums = [-3,-2,9]`，不包含相邻元素的子序列的最大和为 9 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [0,-1], queries = [[0,-5]]

<strong>输出：</strong>0

<strong>解释：</strong>

执行第 1 个查询后，`nums = [-5,-1]`，不包含相邻元素的子序列的最大和为 0（选择空子序列）。

<strong>提示：</strong>

- `1 <= nums.length <= 5 * 10⁴`

- `-10⁵<= nums[i] <= 10⁵`

- `1 <= queries.length <= 5 * 10⁴`

- `queries[i] == [pos<sub>i</sub>, x<sub>i</sub>]`

- `0 <= pos<sub>i</sub><= nums.length - 1`

- `-10⁵<= x<sub>i</sub><= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**不包含相邻元素的子序列的最大和**。它被标记为「线段树、数组、分治、动态规划」，难度为「困难」。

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
    def maximumSumSubsequence(self, nums: List[int], queries: List[List[int]]) -> int:
        MOD = 10**9 + 7
        NEG = -(1 << 60)
        n = len(nums)
        size = 1
        while size < n:
            size <<= 1
        t = [(0, NEG, NEG, NEG)] * (2 * size)
        def comb(A, B):
            a00, a01, a10, a11 = A
            b00, b01, b10, b11 = B
            c00 = max(a00 + max(b00, b10), a01 + b00)
            c01 = max(a00 + max(b01, b11), a01 + b01)
            c10 = max(a10 + max(b00, b10), a11 + b00)
            c11 = max(a10 + max(b01, b11), a11 + b01)
            return (c00, c01, c10, c11)
        for i in range(n):
            v = nums[i]
            t[size + i] = (0, NEG, NEG, v)
        for i in range(n, size):
            t[size + i] = (0, NEG, NEG, NEG)
        for i in range(size - 1, 0, -1):
            t[i] = comb(t[2 * i], t[2 * i + 1])
        total = 0
        for pos, x in queries:
            i = size + pos
            t[i] = (0, NEG, NEG, x)
            i //= 2
            while i:
                t[i] = comb(t[2 * i], t[2 * i + 1])
                i //= 2
            root = t[1]
            best = max(root)
            total = (total + best) % MOD
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 8 行：`while size < n:` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 18 行 `return (c00, c01, c10, c11)`；第 37 行 `return total` |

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
    A["读题：不包含相邻元素的子序列的最大和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

