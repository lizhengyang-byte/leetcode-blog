---
title: "3098. 求出所有子序列的能量和"
problem_id: "3098"
slug: "find-the-sum-of-subsequence-powers"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-sum-of-subsequence-powers/"
generated: "2026-12-05"
---

# 3098. 求出所有子序列的能量和

> **难度**：困难　**主题**：数组 · 动态规划 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-sum-of-subsequence-powers/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个 <strong>正</strong> 整数 `k` 。

一个 子序列 的 <strong>能量</strong> 定义为子序列中 <strong>任意</strong> 两个元素的差值绝对值的 <strong>最小值</strong> 。

请你返回 `nums` 中长度 <strong>等于</strong> `k` 的 <strong>所有</strong> 子序列的 <strong>能量和</strong> 。

由于答案可能会很大，将答案对 `10⁹+ 7` <strong>取余</strong> 后返回。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,2,3,4], k = 3

<strong>输出：</strong>4

<strong>解释：</strong>

`nums` 中总共有 4 个长度为 3 的子序列：`[1,2,3]` ，`[1,3,4]` ，`[1,2,4]` 和 `[2,3,4]` 。能量和为 `|2 - 3| + |3 - 4| + |2 - 1| + |3 - 4| = 4` 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [2,2], k = 2

<strong>输出：</strong>0

<strong>解释：</strong>

`nums` 中唯一一个长度为 2 的子序列是 `[2,2]` 。能量和为 `|2 - 2| = 0` 。

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [4,3,-1], k = 2

<strong>输出：</strong>10

<strong>解释：</strong>

`nums` 总共有 3 个长度为 2 的子序列：`[4,3]` ，`[4,-1]` 和 `[3,-1]` 。能量和为 `|4 - 3| + |4 - (-1)| + |3 - (-1)| = 10` 。

<strong>提示：</strong>

- `2 <= n == nums.length <= 50`

- `-10⁸<= nums[i] <= 10⁸`

- `2 <= k <= n`

## 二、思考过程

先抓住题目的对象与目标：**求出所有子序列的能量和**。它被标记为「数组、动态规划、排序」，难度为「困难」。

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
from typing import List
from bisect import bisect_right

class Solution:
    def sumOfPowers(self, nums: List[int], k: int) -> int:
        MOD = 10**9 + 7
        a = sorted(nums)
        n = len(a)
        diffs = sorted({a[j] - a[i] for i in range(n) for j in range(i + 1, n) if a[j] > a[i]})
        ans = 0
        prev = 0
        for d in diffs:
            # count k-subsets with every pair gap >= d
            dp = [[0] * n for _ in range(k + 1)]
            for i in range(n):
                dp[1][i] = 1
            for t in range(2, k + 1):
                pre = [0] * (n + 1)
                for i in range(n):
                    pre[i + 1] = (pre[i] + dp[t - 1][i]) % MOD
                for i in range(n):
                    p = bisect_right(a, a[i] - d, 0, i) - 1
                    if p >= 0:
                        dp[t][i] = pre[p + 1]
            c = sum(dp[k]) % MOD
            ans = (ans + (d - prev) * c) % MOD
            prev = d
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 9 行：`diffs = sorted({a[j] - a[i] for i in range(n) for j in range(i + 1, n) if a[j] > a[i]})` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 28 行 `return ans` |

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
    A["读题：求出所有子序列的能量和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

