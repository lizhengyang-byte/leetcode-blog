---
title: "2827. 范围中美丽整数的数目"
problem_id: "2827"
slug: "number-of-beautiful-integers-in-the-range"
difficulty: "困难"
category: "动态规划"
tags: ["数学", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-beautiful-integers-in-the-range/"
generated: "2026-12-05"
---

# 2827. 范围中美丽整数的数目

> **难度**：困难　**主题**：数学 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-beautiful-integers-in-the-range/)

## 一、题意与约束

给你正整数 `low` ，`high` 和 `k` 。

如果一个数满足以下两个条件，那么它是 <strong>美丽的</strong> ：

- 偶数数位的数目与奇数数位的数目相同。

- 这个整数可以被 `k` 整除。

请你返回范围 `[low, high]` 中美丽整数的数目。

<strong>示例 1：</strong>

```
输入：low = 10, high = 20, k = 3
输出：2
解释：给定范围中有 2 个美丽数字：[12,18]
- 12 是美丽整数，因为它有 1 个奇数数位和 1 个偶数数位，而且可以被 k = 3 整除。
- 18 是美丽整数，因为它有 1 个奇数数位和 1 个偶数数位，而且可以被 k = 3 整除。
以下是一些不是美丽整数的例子：
- 16 不是美丽整数，因为它不能被 k = 3 整除。
- 15 不是美丽整数，因为它的奇数数位和偶数数位的数目不相等。
给定范围内总共有 2 个美丽整数。
```

<strong>示例 2：</strong>

```
输入：low = 1, high = 10, k = 1
输出：1
解释：给定范围中有 1 个美丽数字：[10]
- 10 是美丽整数，因为它有 1 个奇数数位和 1 个偶数数位，而且可以被 k = 1 整除。
给定范围内总共有 1 个美丽整数。
```

<strong>示例 3：</strong>

```
输入：low = 5, high = 5, k = 2
输出：0
解释：给定范围中有 0 个美丽数字。
- 5 不是美丽整数，因为它的奇数数位和偶数数位的数目不相等。
```

<strong>提示：</strong>

- `0 < low <= high <= 10⁹`

- `0 < k <= 20`

## 二、思考过程

先抓住题目的对象与目标：**范围中美丽整数的数目**。它被标记为「数学、动态规划」，难度为「困难」。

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
    def numberOfBeautifulIntegers(self, low: int, high: int, k: int) -> int:
        MOD = 10 ** 9 + 7

        def count_upto(N):
            if N <= 0:
                return 0
            digs = [int(c) for c in str(N)]
            L = len(digs)
            memo = {}

            def dfs(pos, diff, rem, tight, started):
                if pos == L:
                    return 1 if started and diff == 0 and rem == 0 else 0
                key = (pos, diff, rem, tight, started)
                if key in memo:
                    return memo[key]
                up = digs[pos] if tight else 9
                tot = 0
                for d in range(up + 1):
                    nt = tight and d == up
                    if not started and d == 0:
                        tot += dfs(pos + 1, 0, 0, nt, False)
                    else:
                        nd = diff + (1 if d % 2 == 0 else -1)
                        tot += dfs(pos + 1, nd, (rem * 10 + d) % k, nt, True)
                memo[key] = tot
                return tot

            return dfs(0, 0, 0, True, False)

        return count_upto(high) - count_upto(low - 1)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 9 行：`digs = [int(c) for c in str(N)]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；搜索函数展开状态空间 |
| 返回 | 第 8 行 `return 0`；第 15 行 `return 1 if started and diff == 0 and rem == 0 else 0` |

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
    A["读题：范围中美丽整数的数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

