---
title: "3869. 统计区间内奇妙数的数目"
problem_id: "3869"
slug: "count-fancy-numbers-in-a-range"
difficulty: "困难"
category: "动态规划"
tags: ["数学", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-fancy-numbers-in-a-range/"
generated: "2026-12-05"
---

# 3869. 统计区间内奇妙数的数目

> **难度**：困难　**主题**：数学 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-fancy-numbers-in-a-range/)

## 一、题意与约束

给你两个整数 `l` 和 `r`。

如果一个整数的数位形成一个 <strong>严格单调</strong> 序列，即数位是 <strong>严格递增</strong> 或 <strong>严格递减</strong> 的，那么这个整数被称为 <strong>好数</strong>。所有一位数都被认为是好数。

如果一个整数是好数，或者它的 <strong>数位和</strong> 是好数，那么这个整数被称为 <strong>奇妙数</strong>。

返回一个整数，表示在区间 `[l, r]`（包含边界）内的奇妙数的数量。

如果一个序列中的每个元素都 <strong>严格大于</strong> 其前一个元素（如果存在），则该序列被称为 <strong>严格递增</strong>。

如果一个序列中的每个元素都 <strong>严格小于</strong> 其前一个元素（如果存在），则该序列被称为 <strong>严格递减</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> l = 8, r = 10

<strong>输出：</strong> 3

<strong>解释：</strong>

- 8 和 9 是一位数，所以它们是好数，因此也是奇妙数。

- 10 的数位为 `[1, 0]`，形成了一个严格递减的序列，所以 10 是好数，因此也是奇妙数。

因此，答案是 3。

<strong>示例 2：</strong>

<strong>输入：</strong> l = 12340, r = 12341

<strong>输出：</strong> 1

<strong>解释：</strong>

- 12340

- 12340 不是好数，因为 `[1, 2, 3, 4, 0]` 不是严格单调的。

- 数位和为 `1 + 2 + 3 + 4 + 0 = 10`。

- 10 是好数，因为它的数位为 `[1, 0]`，是严格递减的。因此，12340 是奇妙数。

- 12341

- 12341 不是好数，因为 `[1, 2, 3, 4, 1]` 不是严格单调的。

- 数位和为 `1 + 2 + 3 + 4 + 1 = 11`。

- 11 不是好数，因为它的数位为 `[1, 1]`，不是严格单调的。因此，12341 不是奇妙数。

因此，答案是 1。

<strong>示例 3：</strong>

<strong>输入：</strong> l = 123456788, r = 123456788

<strong>输出：</strong> 0

<strong>解释：</strong>

- 123456788 不是好数，因为它的数位不是严格单调的。

- 数位和为 `1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 8 = 44`。

- 44 不是好数，因为它的数位为 `[4, 4]`，不是严格单调的。因此，123456788 不是奇妙数。

因此，答案是 0。

<strong>提示：</strong>

- `1 <= l <= r <= 10¹⁵`

## 二、思考过程

先抓住题目的对象与目标：**统计区间内奇妙数的数目**。它被标记为「数学、动态规划」，难度为「困难」。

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
    def countFancy(self, l: int, r: int) -> int:
        def good(x):
            s = str(x)
            if len(s) == 1:
                return True
            inc = all(s[i] < s[i+1] for i in range(len(s)-1))
            dec = all(s[i] > s[i+1] for i in range(len(s)-1))
            return inc or dec
        gsum = set(s for s in range(0, 150) if good(s))
        goodnums = set()
        def inc(cur, start):
            if cur:
                goodnums.add(cur)
            for d in range(start, 10):
                inc(cur * 10 + d, d + 1)
        inc(0, 1)
        def dec(cur, start):
            if cur:
                goodnums.add(cur)
            for d in range(start, -1, -1):
                dec(cur * 10 + d, d - 1)
        dec(0, 9)
        goodnums.discard(0)
        def f(X):
            if X <= 0:
                return 0
            digits = list(map(int, str(X)))
            L = len(digits)
            memo = {}
            def dp(pos, sm, tight):
                if pos == L:
                    return 1 if sm in gsum else 0
                key = (pos, sm, tight)
                if key in memo:
                    return memo[key]
                lim = digits[pos] if tight else 9
                total = 0
                for d in range(lim + 1):
                    total += dp(pos + 1, sm + d, tight and d == lim)
                memo[key] = total
                return total
            cnt = dp(0, 0, True) - 1
            for v in goodnums:
                if v <= X:
                    ss = sum(map(int, str(v)))
                    if ss not in gsum:
                        cnt += 1
            return cnt
        return f(r) - f(l - 1)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 7 行：`inc = all(s[i] < s[i+1] for i in range(len(s)-1))` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 6 行 `return True`；第 9 行 `return inc or dec` |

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
    A["读题：统计区间内奇妙数的数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

