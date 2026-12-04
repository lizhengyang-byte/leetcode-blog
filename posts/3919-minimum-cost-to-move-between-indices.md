---
title: "3919. 在下标间移动的最小代价"
problem_id: "3919"
slug: "minimum-cost-to-move-between-indices"
difficulty: "中等"
category: "数组与序列"
tags: ["贪心", "数组", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-to-move-between-indices/"
generated: "2026-12-04"
---

# 3919. 在下标间移动的最小代价

> **难度**：中等　**主题**：贪心 · 数组 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-to-move-between-indices/)

## 一、题意与约束

给你一个整数数组 `nums`，`nums` 是 <strong>严格递增</strong> 的。

对于每个下标 `x`，设 `closest(x)` 为使得 `abs(nums[x] - nums[y])` <strong>最小化</strong> 的 <strong>相邻</strong> 下标 `y`。如果两个 <strong>相邻</strong> 下标的差值相同，则选择 <strong>较小</strong> 的下标。

从任意下标 `x` 出发，你可以通过以下两种方式移动：

- 移动到任意下标 `y`，代价为 `abs(nums[x] - nums[y])`，或者

- 移动到 `closest(x)`，代价为 1。

同时给你一个二维整数数组 `queries`，其中每个 `queries[i] = [l<sub>i</sub>, r<sub>i</sub>]`。

对于每个查询，计算从下标 `l<sub>i</sub>` 移动到下标 `r<sub>i</sub>` 的 <strong>最小总代价</strong>。

返回一个整数数组 `ans`，其中 `ans[i]` 是第 `i` 个查询的答案。

两个值 `x` 和 `y` 之间的 <strong>绝对差</strong> 定义为 `abs(x - y)`。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [-5,-2,3], queries = [[0,2],[2,0],[1,2]]

<strong>输出：</strong> [6,2,5]

<strong>解释：</strong>​​​​​​

- 最近的下标分别是 `[1, 0, 1]`。

- 对于 `[0, 2]`，路径 `0 → 1 → 2` 包含一次从下标 0 到 1 的最近移动，代价为 1，以及一次从下标 1 到 2 的移动，代价为 `|-2 - 3| = 5`，总代价为 `1 + 5 = 6`。

- 对于 `[2, 0]`，路径 `2 → 1 → 0` 包含两次最近移动，分别从下标 2 到 1 和从下标 1 到 0，每次代价为 1，总代价为 2。

- 对于 `[1, 2]`，从下标 1 直接移动到下标 2 的代价为 `|-2 - 3| = 5`，这是最优的。

因此，`ans = [6, 2, 5]`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [0,2,3,9], queries = [[3,0],[1,2],[2,0]]

<strong>输出：</strong> [4,1,3]

<strong>解释：</strong>

- 最近的下标分别是 `[1, 2, 1, 2]`。

- 对于 `[3, 0]`，路径 `3 → 2 → 1 → 0` 包含两次最近移动，分别从下标 3 到 2 和从 2 到 1，每次代价为 1，以及一次从 1 到 0 的移动，代价为 `|2 - 0| = 2`，总代价为 `1 + 1 + 2 = 4`。

- 对于 `[1, 2]`，从下标 1 到 2 的最近移动代价为 1。

- 对于 `[2, 0]`，路径 `2 → 1 → 0` 包含一次从下标 2 到 1 的最近移动，代价为 1，以及一次从 1 到 0 的移动，代价为 `|2 - 0| = 2`，总代价为 `1 + 2 = 3`。

因此，`ans = [4, 1, 3]`。

<strong>提示：</strong>

- `2 <= nums.length <= 10⁵`

- `-10⁹<= nums[i] <= 10⁹`

- `nums` 严格递增

- `1 <= queries.length <= 10⁵`

- `queries[i] = [l<sub>i</sub>, r<sub>i</sub>]`

- `0 <= l<sub>i</sub>, r<sub>i</sub>< nums.length`

## 二、思考过程

先抓住题目的对象与目标：**在下标间移动的最小代价**。它被标记为「贪心、数组、前缀和」，难度为「中等」。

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
    def minCost(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        c = [0] * n
        for x in range(n):
            if x == 0:
                c[x] = 1
            elif x == n - 1:
                c[x] = n - 2
            else:
                left = nums[x] - nums[x - 1]
                right = nums[x + 1] - nums[x]
                c[x] = x - 1 if left <= right else x + 1

        F = [0] * (n - 1)  # edge i -> i+1
        B = [0] * (n - 1)  # edge i+1 -> i
        for i in range(n - 1):
            g = nums[i + 1] - nums[i]
            F[i] = 1 if c[i] == i + 1 else g
            B[i] = 1 if c[i + 1] == i else g

        prefF = [0] * n
        prefB = [0] * n
        for i in range(n - 1):
            prefF[i + 1] = prefF[i] + F[i]
            prefB[i + 1] = prefB[i] + B[i]

        ans = []
        for l, r in queries:
            if l == r:
                ans.append(0)
            elif l < r:
                ans.append(prefF[r] - prefF[l])
            else:
                ans.append(prefB[l] - prefB[r])
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for x in range(n):` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 37 行 `return ans` |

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
    A["读题：在下标间移动的最小代价"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

