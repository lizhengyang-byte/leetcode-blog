---
title: "3336. 最大公约数相等的子序列数量"
problem_id: "3336"
slug: "find-the-number-of-subsequences-with-equal-gcd"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "数学", "动态规划", "最大公约数", "数论", "欧几里得算法"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-number-of-subsequences-with-equal-gcd/"
generated: "2026-12-05"
---

# 3336. 最大公约数相等的子序列数量

> **难度**：困难　**主题**：数组 · 数学 · 动态规划 · 最大公约数 · 数论 · 欧几里得算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-number-of-subsequences-with-equal-gcd/)

## 一、题意与约束

给你一个整数数组 `nums`。

请你统计所有满足以下条件的 <strong>非空</strong> 子序列 对 `(seq1, seq2)` 的数量：

- 子序列 `seq1` 和 `seq2` <strong>不相交</strong>，意味着 `nums` 中 <strong>不存在</strong>同时出现在两个序列中的下标。

- `seq1` 元素的 GCD 等于 `seq2` 元素的 GCD。

返回满足条件的子序列对的总数。

由于答案可能非常大，请返回其对 `10⁹+ 7` <strong>取余</strong> 的结果。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,3,4]

<strong>输出：</strong> 10

<strong>解释：</strong>

元素 GCD 等于 1 的子序列对有：

- `([1, 2, 3, 4], [1,2,3, 4])`

- `([1, 2, 3, 4], [1,2,3,4])`

- `([1, 2, 3, 4], [1, 2,3,4])`

- `([1,2, 3, 4], [1, 2,3,4])`

- `([1, 2, 3,4], [1,2,3, 4])`

- `([1,2,3, 4], [1, 2, 3, 4])`

- `([1,2,3, 4], [1, 2, 3,4])`

- `([1,2,3,4], [1, 2, 3, 4])`

- `([1, 2,3,4], [1, 2, 3, 4])`

- `([1, 2,3,4], [1,2, 3, 4])`

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [10,20,30]

<strong>输出：</strong> 2

<strong>解释：</strong>

元素 GCD 等于 10 的子序列对有：

- `([10, 20, 30], [10,20,30])`

- `([10,20,30], [10, 20, 30])`

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [1,1,1,1]

<strong>输出：</strong> 50

<strong>提示：</strong>

- `1 <= nums.length <= 200`

- `1 <= nums[i] <= 200`

## 二、思考过程

先抓住题目的对象与目标：**最大公约数相等的子序列数量**。它被标记为「数组、数学、动态规划、最大公约数」，难度为「困难」。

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
    def subsequencePairCount(self, nums: list[int]) -> int:
        import math
        MOD = 10**9 + 7
        m = max(nums)
        val = [0] * (m + 1)
        for v in nums:
            val[v] += 1
        div = [0] * (m + 1)
        for d in range(1, m + 1):
            s = 0
            for k in range(d, m + 1, d):
                s += val[k]
            div[d] = s
        N = len(nums)
        pw2 = [1] * (N + 1)
        pw3 = [1] * (N + 1)
        for i in range(1, N + 1):
            pw2[i] = pw2[i - 1] * 2 % MOD
            pw3[i] = pw3[i - 1] * 3 % MOD
        F = [[0] * (m + 1) for _ in range(m + 1)]
        for g in range(1, m + 1):
            dg = div[g]
            for h in range(1, m + 1):
                t = g * h // math.gcd(g, h)
                x = div[t] if t <= m else 0
                y = dg - x
                z = div[h] - x
                F[g][h] = (pw3[x] * pw2[y + z] - pw2[x + z] - pw2[x + y] + 1) % MOD
        E = [[0] * (m + 1) for _ in range(m + 1)]
        for g in range(m, 0, -1):
            for h in range(m, 0, -1):
                s = 0
                for a in range(g, m + 1, g):
                    row = E[a]
                    for b in range(h, m + 1, h):
                        if a == g and b == h:
                            continue
                        s += row[b]
                E[g][h] = (F[g][h] - s) % MOD
        return sum(E[g][g] for g in range(1, m + 1)) % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 13 处循环；首个循环在第 8 行：`for v in nums:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 42 行 `return sum(E[g][g] for g in range(1, m + 1)) % MOD` |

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
    A["读题：最大公约数相等的子序列数量"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

