---
title: "3854. 使数组奇偶交替的最少操作"
problem_id: "3854"
slug: "minimum-operations-to-make-array-parity-alternating"
difficulty: "中等"
category: "数组与序列"
tags: ["贪心", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-make-array-parity-alternating/"
generated: "2026-12-05"
---

# 3854. 使数组奇偶交替的最少操作

> **难度**：中等　**主题**：贪心 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-make-array-parity-alternating/)

## 一、题意与约束

给你一个整数数组 `nums`。

如果对于每一个下标 `i`（其中 `0 <= i < n - 1`），`nums[i]` 和 `nums[i + 1]` 具有不同的奇偶性（一个是偶数，另一个是奇数），则该数组被称为 <strong>奇偶交替</strong> 的。

在一次操作中，你可以选择任意下标 `i`，并将 `nums[i]` 增加 1 或减少 1。

返回一个长度为 2 的整数数组 `answer`，其中：

- `answer[0]` 是使数组变为奇偶交替所需的 <strong>最少</strong> 操作次数。

- `answer[1]` 是在所有通过执行 <strong>恰好</strong> `answer[0]` 次操作获得的奇偶交替数组中，`max(nums) - min(nums)` 的 <strong>最小</strong> 可能值。

长度为 1 的数组被认为是奇偶交替的。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [-2,-3,1,4]

<strong>输出：</strong> [2,6]

<strong>解释：</strong>

执行以下操作：

- 将 `nums[2]` 增加 1，得到 `nums = [-2, -3, 2, 4]`。

- 将 `nums[3]` 减少 1，得到 `nums = [-2, -3, 2, 3]`。

得到的数组是奇偶交替的，且 `max(nums) - min(nums) = 3 - (-3) = 6` 是所有使用恰好 2 次操作可获得的奇偶交替数组中的最小值。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [0,2,-2]

<strong>输出：</strong> [1,3]

<strong>解释：</strong>

执行以下操作：

- 将 `nums[1]` 减少 1，得到 `nums = [0, 1, -2]`。

得到的数组是奇偶交替的，且 `max(nums) - min(nums) = 1 - (-2) = 3` 是所有使用恰好 1 次操作可获得的奇偶交替数组中的最小值。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [7]

<strong>输出：</strong> [0,0]

<strong>解释：</strong>

不需要任何操作。数组已经是奇偶交替的，且 `max(nums) - min(nums) = 7 - 7 = 0`，这是可能的最小值。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `-10⁹<= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**使数组奇偶交替的最少操作**。它被标记为「贪心、数组」，难度为「中等」。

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
    def makeParityAlternating(self, nums: List[int]) -> List[int]:
        n = len(nums)
        BIG = 10**18

        def cost_pattern(target_first):
            # target parity: index i -> (target_first if i even else 1-target_first)
            bad = 0
            for i in range(n):
                want = target_first if i % 2 == 0 else 1 - target_first
                if (nums[i] & 1) != want:
                    bad += 1
            return bad

        cost0 = cost_pattern(0)
        cost1 = cost_pattern(1)
        best_cost = min(cost0, cost1)

        def build(target_first):
            fixed = []
            variables = []
            for i in range(n):
                want = target_first if i % 2 == 0 else 1 - target_first
                if (nums[i] & 1) != want:
                    variables.append(nums[i] - 1)
                else:
                    fixed.append(nums[i])
            return fixed, variables

        def range_for(target_first):
            fixed, variables = build(target_first)
            if not fixed and not variables:
                return 0
            opts0 = []
            if fixed:
                opts0.append(fixed[0])
            if variables:
                opts0.append(variables[0])
                opts0.append(variables[0] + 2)
            # r == 0
            for k in opts0:
                ok = True
                for f in fixed:
                    if f != k:
                        ok = False
                        break
                if ok:
                    for a in variables:
                        if a != k and a + 2 != k:
                            ok = False
                            break
                if ok:
                    return 0
            # r == 1
            for o in opts0:
                for k in (o - 1, o):
                    ok = True
                    for f in fixed:
                        if f != k and f != k + 1:
                            ok = False
                            break
                    if ok:
                        for a in variables:
                            if a != k and a != k + 1 and a + 2 != k and a + 2 != k + 1:
                                ok = False
                                break
                    if ok:
                        return 1
            lo_val = min(fixed) if fixed else 10**18
            hi_val = max(fixed) if fixed else -10**18
            for a in variables:
                if a < lo_val:
                    lo_val = a
                if a + 2 > hi_val:
                    hi_val = a + 2
            low = 2
            high = hi_val - lo_val + 2

            def feasible(r):
                lo = -BIG
                hi = BIG
                for f in fixed:
                    t = f - r
                    if t > lo:
                        lo = t
                    if f < hi:
                        hi = f
                    if lo > hi:
                        return False
                for a in variables:
                    t = a - r
                    if t > lo:
                        lo = t
                    if a + 2 < hi:
                        hi = a + 2
                    if lo > hi:
                        return False
                return lo <= hi

            if not feasible(high):
                return high
            while low < high:
                mid = (low + high) // 2
                if feasible(mid):
                    high = mid
                else:
                    low = mid + 1
            return low

        ans1 = None
        if cost0 == best_cost:
            ans1 = range_for(0)
        if cost1 == best_cost:
            v = range_for(1)
            if ans1 is None or v < ans1:
                ans1 = v
        return [best_cost, ans1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 13 处循环；首个循环在第 10 行：`for i in range(n):` |
| 分支 | 33 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 14 行 `return bad`；第 29 行 `return fixed, variables` |

代码的骨架是“维护 数组与序列 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀和归纳：$S_{i+1}=S_i+a_i$，故任意区间和可由两个前缀相减得到；差分与前缀互为逆运算。

## 八、复杂度分析

- **时间**：O(n²) 或更高（存在嵌套扫描）
- **空间**：O(n) 或 O(n²)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空数组
- 单元素
- 下标越界与负数下标

## 十、算法地图

```mermaid
flowchart LR
    A["读题：使数组奇偶交替的最少操作"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

