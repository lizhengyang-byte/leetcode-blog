---
title: "2719. 统计整数数目"
problem_id: "2719"
slug: "count-of-integers"
difficulty: "困难"
category: "动态规划"
tags: ["数学", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-of-integers/"
generated: "2026-12-05"
---

# 2719. 统计整数数目

> **难度**：困难　**主题**：数学 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-of-integers/)

## 一、题意与约束

给你两个数字字符串 `num1` 和 `num2` ，以及两个整数 `max_sum` 和 `min_sum` 。如果一个整数 `x` 满足以下条件，我们称它是一个好整数：

- `num1 <= x <= num2`

- `min_sum <= digit_sum(x) <= max_sum`.

请你返回好整数的数目。答案可能很大，请返回答案对 `10⁹+ 7` 取余后的结果。

注意，`digit_sum(x)` 表示 `x` 各位数字之和。

<strong>示例 1：</strong>

```
输入：num1 = "1", num2 = "12", min_sum = 1, max_sum = 8
输出：11
解释：总共有 11 个整数的数位和在 1 到 8 之间，分别是 1,2,3,4,5,6,7,8,10,11 和 12 。所以我们返回 11 。
```

<strong>示例 2：</strong>

```
输入：num1 = "1", num2 = "5", min_sum = 1, max_sum = 5
输出：5
解释：数位和在 1 到 5 之间的 5 个整数分别为 1,2,3,4 和 5 。所以我们返回 5 。
```

<strong>提示：</strong>

- `1 <= num1 <= num2 <= 10²²`

- `1 <= min_sum <= max_sum <= 400`

## 二、思考过程

先抓住题目的对象与目标：**统计整数数目**。它被标记为「数学、字符串、动态规划」，难度为「困难」。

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
    def count(self, num1: str, num2: str, min_sum: int, max_sum: int) -> int:
        MOD = 10 ** 9 + 7

        def count_upto(s):
            digs = [int(c) for c in s]
            n = len(digs)
            memo = {}

            def dfs(pos, sm, tight):
                if sm > max_sum:
                    return 0
                if pos == n:
                    return 1 if sm >= min_sum else 0
                key = (pos, sm, tight)
                if key in memo:
                    return memo[key]
                up = digs[pos] if tight else 9
                tot = 0
                for d in range(up + 1):
                    tot += dfs(pos + 1, sm + d, tight and d == up)
                memo[key] = tot % MOD
                return memo[key]

            return dfs(0, 0, True)

        def dec(s):
            digs = [int(c) for c in s]
            i = len(digs) - 1
            while i >= 0 and digs[i] == 0:
                digs[i] = 9
                i -= 1
            if i >= 0:
                digs[i] -= 1
            while len(digs) > 1 and digs[0] == 0:
                digs.pop(0)
            if digs == [0]:
                return "0"
            return "".join(str(d) for d in digs)

        a = dec(num1)
        if a == "0":
            return count_upto(num2) % MOD
        return (count_upto(num2) - count_upto(a)) % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`digs = [int(c) for c in s]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；搜索函数展开状态空间 |
| 返回 | 第 13 行 `return 0`；第 15 行 `return 1 if sm >= min_sum else 0` |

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
    A["读题：统计整数数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

