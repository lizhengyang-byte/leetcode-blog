---
title: "2801. 统计范围内的步进数字数目"
problem_id: "2801"
slug: "count-stepping-numbers-in-range"
difficulty: "困难"
category: "动态规划"
tags: ["字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-stepping-numbers-in-range/"
generated: "2026-12-05"
---

# 2801. 统计范围内的步进数字数目

> **难度**：困难　**主题**：字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-stepping-numbers-in-range/)

## 一、题意与约束

给你两个正整数 `low` 和 `high` ，都用字符串表示，请你统计闭区间 `[low, high]` 内的 <strong>步进数字</strong> 数目。

如果一个整数相邻数位之间差的绝对值都 <strong>恰好</strong> 是 `1` ，那么这个数字被称为 <strong>步进数字</strong> 。

请你返回一个整数，表示闭区间 `[low, high]` 之间步进数字的数目。

由于答案可能很大，请你将它对 `10⁹+ 7` <strong>取余</strong> 后返回。

<strong>注意：</strong>步进数字不能有前导 0 。

<strong>示例 1：</strong>

```
输入：low = "1", high = "11"
输出：10
解释：区间 [1,11] 内的步进数字为 1 ，2 ，3 ，4 ，5 ，6 ，7 ，8 ，9 和 10 。总共有 10 个步进数字。所以输出为 10 。
```

<strong>示例 2：</strong>

```
输入：low = "90", high = "101"
输出：2
解释：区间 [90,101] 内的步进数字为 98 和 101 。总共有 2 个步进数字。所以输出为 2 。
```

<strong>提示：</strong>

- `1 <= int(low) <= int(high) < 10¹⁰⁰`

- `1 <= low.length, high.length <= 100`

- `low` 和 `high` 只包含数字。

- `low` 和 `high` 都不含前导 0 。

## 二、思考过程

先抓住题目的对象与目标：**统计范围内的步进数字数目**。它被标记为「字符串、动态规划」，难度为「困难」。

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
    def countSteppingNumbers(self, low: str, high: str) -> int:
        MOD = 10 ** 9 + 7
        MAXL = max(len(low), len(high)) + 2
        free = [[0] * 10 for _ in range(MAXL)]
        for d in range(10):
            free[0][d] = 1
        for l in range(1, MAXL):
            for d in range(10):
                tot = 0
                if d > 0:
                    tot += free[l - 1][d - 1]
                if d < 9:
                    tot += free[l - 1][d + 1]
                free[l][d] = tot % MOD

        def upto(s):
            L = len(s)
            res = 0
            for l in range(1, L):
                for d in range(1, 10):
                    res += free[l - 1][d]
            res %= MOD
            digs = [int(c) for c in s]
            prev = -1
            for i in range(L):
                start = 1 if i == 0 else 0
                for d in range(start, digs[i]):
                    if i > 0 and abs(d - prev) != 1:
                        continue
                    rem = L - i - 1
                    res += free[rem][d]
                if i > 0 and abs(digs[i] - prev) != 1:
                    return res % MOD
                prev = digs[i]
            return (res + 1) % MOD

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
            return "".join(str(d) for d in digs) if any(digs) else "0"

        a = dec(low)
        if a == "0":
            return upto(high) % MOD
        return (upto(high) - upto(a)) % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 13 处循环；首个循环在第 6 行：`free = [[0] * 10 for _ in range(MAXL)]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 35 行 `return res % MOD`；第 37 行 `return (res + 1) % MOD` |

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
    A["读题：统计范围内的步进数字数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

