---
title: "3704. 统计和为 N 的无零数对"
problem_id: "3704"
slug: "count-no-zero-pairs-that-sum-to-n"
difficulty: "困难"
category: "动态规划"
tags: ["数学", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-no-zero-pairs-that-sum-to-n/"
generated: "2026-12-05"
---

# 3704. 统计和为 N 的无零数对

> **难度**：困难　**主题**：数学 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-no-zero-pairs-that-sum-to-n/)

## 一、题意与约束

一个 <strong>无零</strong>整数是一个十进制表示中 <strong>不包含数字</strong> 0 的 <strong>正</strong> 整数。

给定一个整数 `n`，计算满足以下条件的数对 `(a, b)` 的数量：

- `a` 和 `b` 都是 <strong>无零</strong>整数。

- `a + b = n`

返回一个整数，表示此类数对的数量。

<strong>示例 1:</strong>

<strong>输入:</strong> n = 2

<strong>输出:</strong> 1

<strong>解释:</strong>

唯一的数对是 `(1, 1)`。

<strong>示例 2:</strong>

<strong>输入:</strong> n = 3

<strong>输出:</strong> 2

<strong>解释:</strong>

数对有 `(1, 2)` 和 `(2, 1)`。

<strong>示例 3:</strong>

<strong>输入:</strong> n = 11

<strong>输出:</strong> 8

<strong>解释:</strong>

数对有 `(2, 9)`、`(3, 8)`、`(4, 7)`、`(5, 6)`、`(6, 5)`、`(7, 4)`、`(8, 3)` 和 `(9, 2)`。请注意，`(1, 10)` 和 `(10, 1)` 不满足条件，因为 10 在其十进制表示中包含 0。

<strong>提示:</strong>

- `2 <= n <= 10¹⁵`

## 二、思考过程

先抓住题目的对象与目标：**统计和为 N 的无零数对**。它被标记为「数学、动态规划」，难度为「困难」。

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
from functools import lru_cache

class Solution:
    def countNoZeroPairs(self, n: int) -> int:
        digits = list(map(int, str(n)))
        L = len(digits)

        @lru_cache(None)
        def dp(pos, carry, a_on, b_on, a_start, b_start):
            if pos == L:
                return 1 if carry == 0 and a_start and b_start else 0
            di = digits[L - 1 - pos]
            total = 0

            def opts(on, start):
                if on:
                    return [(d, True, True) for d in range(1, 10)] + [(0, False, start)]
                return [(0, False, start)]

            for da, aon2, ast2 in opts(a_on, a_start):
                for db, bon2, bst2 in opts(b_on, b_start):
                    s = da + db + carry
                    if s % 10 == di:
                        total += dp(pos + 1, s // 10, aon2, bon2, ast2, bst2)
            return total

        return dp(0, 0, True, True, False, False)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 17 行：`return [(d, True, True) for d in range(1, 10)] + [(0, False, start)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return 1 if carry == 0 and a_start and b_start else 0`；第 17 行 `return [(d, True, True) for d in range(1, 10)] + [(0, False, sta` |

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
    A["读题：统计和为 N 的无零数对"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

