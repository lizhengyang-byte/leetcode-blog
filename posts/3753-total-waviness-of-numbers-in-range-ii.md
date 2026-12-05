---
title: "3753. 范围内总波动值 II"
problem_id: "3753"
slug: "total-waviness-of-numbers-in-range-ii"
difficulty: "困难"
category: "动态规划"
tags: ["数学", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/total-waviness-of-numbers-in-range-ii/"
generated: "2026-12-05"
---

# 3753. 范围内总波动值 II

> **难度**：困难　**主题**：数学 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/total-waviness-of-numbers-in-range-ii/)

## 一、题意与约束

给你两个整数 `num1` 和 `num2`，表示一个 <strong>闭</strong> 区间 `[num1, num2]`。

一个数字的 <strong>波动值</strong> 定义为该数字中 <strong>峰</strong> 和 <strong>谷</strong> 的总数：

- 如果一个数位 <strong>严格大于</strong> 其两个相邻数位，则该数位为 <strong>峰</strong>。

- 如果一个数位 <strong>严格小于</strong> 其两个相邻数位，则该数位为 <strong>谷</strong>。

- 数字的第一个和最后一个数位 <strong>不能</strong> 是峰或谷。

- 任何少于 3 位的数字，其波动值均为 0。

返回范围 `[num1, num2]` 内所有数字的波动值之和。

<strong>示例 1：</strong>

<strong>输入：</strong> num1 = 120, num2 = 130

<strong>输出：</strong> 3

<strong>解释：</strong>

在范围 `[120, 130]` 内：

- `120`：中间数位 2 是峰，波动值 = 1。

- `121`：中间数位 2 是峰，波动值 = 1。

- `130`：中间数位 3 是峰，波动值 = 1。

- 范围内所有其他数字的波动值均为 0。

因此，总波动值为 `1 + 1 + 1 = 3`。

<strong>示例 2：</strong>

<strong>输入：</strong> num1 = 198, num2 = 202

<strong>输出：</strong> 3

<strong>解释：</strong>

在范围 `[198, 202]` 内：

- `198`：中间数位 9 是峰，波动值 = 1。

- `201`：中间数位 0 是谷，波动值 = 1。

- `202`：中间数位 0 是谷，波动值 = 1。

- 范围内所有其他数字的波动值均为 0。

因此，总波动值为 `1 + 1 + 1 = 3`。

<strong>示例 3：</strong>

<strong>输入：</strong> num1 = 4848, num2 = 4848

<strong>输出：</strong> 2

<strong>解释：</strong>

数字 `4848`：第二个数位 8 是峰，第三个数位 4 是谷，波动值为 2。

<strong>提示：</strong>

- `1 <= num1 <= num2 <= 10¹⁵`

## 二、思考过程

先抓住题目的对象与目标：**范围内总波动值 II**。它被标记为「数学、动态规划」，难度为「困难」。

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
    def totalWaviness(self, num1: int, num2: int) -> int:
        def pref(N):
            if N <= 0:
                return 0
            ds = list(map(int, str(N)))
            L = len(ds)

            @lru_cache(None)
            def dfs(pos, prev2, prev1, tight):
                if pos == L:
                    return 1, 0
                lim = ds[pos] if tight else 9
                cnt = tot = 0
                for d in range(lim + 1):
                    nt = tight and d == lim
                    if prev1 == -1:
                        if d == 0:
                            c, s = dfs(pos + 1, -1, -1, nt)
                        else:
                            c, s = dfs(pos + 1, -1, d, nt)
                        cnt += c
                        tot += s
                    else:
                        add = 1 if prev2 != -1 and ((prev2 < prev1 > d) or (prev2 > prev1 < d)) else 0
                        c, s = dfs(pos + 1, prev1, d, nt)
                        cnt += c
                        tot += s + add * c
                return cnt, tot

            return dfs(0, -1, -1, True)[1]

        return pref(num2) - pref(num1 - 1)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 17 行：`for d in range(lim + 1):` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 7 行 `return 0`；第 14 行 `return 1, 0` |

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
    A["读题：范围内总波动值 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

