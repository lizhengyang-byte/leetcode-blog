---
title: "3892. 产生至少 K 个峰值的最少操作次数"
problem_id: "3892"
slug: "minimum-operations-to-achieve-at-least-k-peaks"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-achieve-at-least-k-peaks/"
generated: "2026-12-05"
---

# 3892. 产生至少 K 个峰值的最少操作次数

> **难度**：困难　**主题**：数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-achieve-at-least-k-peaks/)

## 一、题意与约束

给你一个长度为 `n` 的循环整数数组 `nums`。

如果下标 `i` 对应的值 <strong>严格大于</strong>其相邻元素，则该下标是一个 <strong>峰值</strong>：

- 如果 `i > 0`，下标 `i` 的 <strong>前一个</strong>相邻元素是 `nums[i - 1]`，否则是 `nums[n - 1]`。

- 如果 `i < n - 1`，下标 `i` 的 <strong>后一个</strong>相邻元素是 `nums[i + 1]`，否则是 `nums[0]`。

你可以执行以下操作 <strong>任意</strong>次数：

- 选择任意下标 `i` 并将 `nums[i]` <strong>增加</strong> 1。

返回使数组包含 <strong>至少</strong> `k` 个峰值所需的 <strong>最小</strong>操作数。如果不可能，返回 -1。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [2,1,2], k = 1

<strong>输出：</strong> 1

<strong>解释：</strong>

- 为了实现至少 `k = 1` 个峰值，我们可以将 `nums[2] = 2` 增加到 3。

- 执行此操作后，`nums[2] = 3` 严格大于其相邻元素 `nums[0] = 2` 和 `nums[1] = 1`。

- 因此，所需的最小操作数是 1。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [4,5,3,6], k = 2

<strong>输出：</strong> 0

<strong>解释：</strong>

- 数组在零次操作下已经包含至少 `k = 2` 个峰值。

- 下标 1：`nums[1] = 5` 严格大于其相邻元素 `nums[0] = 4` 和 `nums[2] = 3`。

- 下标 3：`nums[3] = 6` 严格大于其相邻元素 `nums[2] = 3` 和 `nums[0] = 4`。

- 因此，所需的最小操作数是 0。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [3,7,3], k = 2

<strong>输出：</strong> -1

<strong>解释：</strong>

在这个数组中不可能有至少 `k = 2` 个峰值。因此，答案是 -1。

<strong>提示：</strong>

- `2 <= n == nums.length <= 5000`

- `-10⁵<= nums[i] <= 10⁵`

- `0 <= k <= n`

## 二、思考过程

先抓住题目的对象与目标：**产生至少 K 个峰值的最少操作次数**。它被标记为「数组、动态规划」，难度为「困难」。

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
    def minOperations(self, nums: list[int], k: int) -> int:
        n = len(nums)
        if k == 0:
            return 0
        if k > n // 2:
            return -1
        INF = 10**18
        cost = [0] * n
        for i in range(n):
            need = max(nums[i - 1], nums[(i + 1) % n]) + 1
            cost[i] = max(0, need - nums[i])

        def solve(l, r, t):
            if t == 0:
                return 0
            if r - l + 1 < 2 * t - 1:
                return INF
            NEG = INF
            # dp0: not chosen at previous position, dp1: chosen
            dp0 = [0] + [INF] * t
            dp1 = [INF] * (t + 1)
            for p in range(l, r + 1):
                nd0 = [min(dp0[x], dp1[x]) for x in range(t + 1)]
                nd1 = [INF] * (t + 1)
                for x in range(1, t + 1):
                    if dp0[x - 1] < INF:
                        nd1[x] = dp0[x - 1] + cost[p]
                dp0, dp1 = nd0, nd1
            return min(dp0[t], dp1[t])

        ans = solve(1, n - 1, k)
        if k >= 1:
            ans = min(ans, cost[0] + solve(2, n - 2, k - 1))
        return -1 if ans >= INF else ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 10 行：`for i in range(n):` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return 0`；第 7 行 `return -1` |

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
    A["读题：产生至少 K 个峰值的最少操作次数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

