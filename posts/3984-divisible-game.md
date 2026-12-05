---
title: "3984. 可整除游戏"
problem_id: "3984"
slug: "divisible-game"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "数学", "动态规划", "枚举", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/divisible-game/"
generated: "2026-12-05"
---

# 3984. 可整除游戏

> **难度**：中等　**主题**：数组 · 数学 · 动态规划 · 枚举 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/divisible-game/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`。

Alice 和 Bob 正在玩一个游戏。Alice 会选择：

- 一个整数 `k`，满足 `k > 1`。

- 两个整数 `l` 和 `r`，满足 `0 <= l <= r < n`。

初始时，Alice 和 Bob 的分数都为 0。

对于区间 `[l, r]`（包含两端）中的每个下标 `i`：

- 如果 `nums[i]` 能被 `k` 整除，则 Alice 的分数<strong>增加</strong> `nums[i]`。

- 否则，Bob 的分数 <strong>增加</strong> `nums[i]`。

<strong>分数差</strong>定义为 Alice 的分数 <strong>减去</strong> Bob 的分数。

Alice 希望 <strong>最大化</strong> 分数差。如果有多个 `k` 可以达到<strong>最大</strong>分数差，她会选择其中 <strong>最小</strong>的 `k`。

返回<strong>最大</strong>分数差与所选 `k` 的 <strong>乘积</strong> 。由于结果可能很大，请返回其对 `10⁹+ 7` 取余数后的结果。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,4,6,8]

<strong>输出：</strong> 36

<strong>解释：</strong>

- Alice 可以选择 `k = 2`、`l = 1` 和 `r = 3`。

- `nums[1..3]` 中的所有值都能被 2 整除，因此 Alice 的分数为 `4 + 6 + 8 = 18`，Bob 的分数为 0。

- 分数差为 18，这是可能达到的最大值。在所有能达到该分数差的 `k` 中，最小的是 2。

- 因此，答案为 `18 * 2 = 36`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [2,1,2]

<strong>输出：</strong> 6

<strong>解释：</strong>

- Alice 可以选择 `k = 2`、`l = 0` 和 `r = 2`。

- `nums[0]` 和 `nums[2]` 能被 2 整除，因此 Alice 的分数为 `2 + 2 = 4`。`nums[1]` 不能被 2 整除，因此 Bob 的分数为 1。

- 分数差为 `4 - 1 = 3`，这是可能达到的最大值。在所有能达到该分数差的 `k` 中，最小的是 2。

- 因此，答案为 `3 * 2 = 6`。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [1]

<strong>输出：</strong> 1000000005

<strong>解释：</strong>

- Alice 必须选择某个 `k > 1`。最小可选值为 `k = 2`。

- 由于 `nums[0]` 不能被 2 整除，Alice 的分数为 0，而 Bob 的分数为 1。

- 分数差为 -1，这是可能达到的最大值。

- 因此，答案为 `-1 * 2 = -2`。对 `10⁹+ 7` 取余数后等于 1000000005。

<strong>提示：</strong>

- `1 <= nums.length <= 1000`

- `1 <= nums[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**可整除游戏**。它被标记为「数组、数学、动态规划、枚举」，难度为「中等」。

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
MOD = 10**9 + 7

class Solution:
    def divisibleGame(self, nums: list[int]) -> int:
        cand = {2}
        for x in nums:
            d = 2
            while d * d <= x:
                if x % d == 0:
                    cand.add(d)
                    if d * d != x:
                        cand.add(x // d)
                d += 1
            if x > 1:
                cand.add(x)

        bestDiff = None
        bestK = 2
        for k in cand:
            cur = 0
            bk = -10**18
            for x in nums:
                v = x if x % k == 0 else -x
                cur = max(v, cur + v)
                bk = max(bk, cur)
            if bestDiff is None or bk > bestDiff or (bk == bestDiff and k < bestK):
                bestDiff = bk
                bestK = k
        return (bestDiff * bestK) % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for x in nums:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 29 行 `return (bestDiff * bestK) % MOD` |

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
    A["读题：可整除游戏"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

