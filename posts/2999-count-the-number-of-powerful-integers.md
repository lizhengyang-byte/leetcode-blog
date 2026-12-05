---
title: "2999. 统计强大整数的数目"
problem_id: "2999"
slug: "count-the-number-of-powerful-integers"
difficulty: "困难"
category: "动态规划"
tags: ["数学", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-the-number-of-powerful-integers/"
generated: "2026-12-05"
---

# 2999. 统计强大整数的数目

> **难度**：困难　**主题**：数学 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-the-number-of-powerful-integers/)

## 一、题意与约束

给你三个整数 `start` ，`finish` 和 `limit` 。同时给你一个下标从 <strong>0</strong> 开始的字符串 `s` ，表示一个 <strong>正</strong> 整数。

如果一个 <strong>正</strong> 整数 `x` 末尾部分是 `s` （换句话说，`s` 是 `x` 的 <strong>后缀</strong>），且 `x` 中的每个数位至多是 `limit` ，那么我们称 `x` 是 <strong>强大的</strong> 。

请你返回区间 `[start..finish]` 内强大整数的 <strong>总数目</strong> 。

如果一个字符串 `x` 是 `y` 中某个下标开始（<strong>包括</strong> `0` ），到下标为 `y.length - 1` 结束的子字符串，那么我们称 `x` 是 `y` 的一个后缀。比方说，`25` 是 `5125` 的一个后缀，但不是 `512` 的后缀。

<strong>示例 1：</strong>

```
输入：start = 1, finish = 6000, limit = 4, s = "124"
输出：5
解释：区间 [1..6000] 内的强大数字为 124 ，1124 ，2124 ，3124 和 4124 。这些整数的各个数位都 <= 4 且 "124" 是它们的后缀。注意 5124 不是强大整数，因为第一个数位 5 大于 4 。
这个区间内总共只有这 5 个强大整数。
```

<strong>示例 2：</strong>

```
输入：start = 15, finish = 215, limit = 6, s = "10"
输出：2
解释：区间 [15..215] 内的强大整数为 110 和 210 。这些整数的各个数位都 <= 6 且 "10" 是它们的后缀。
这个区间总共只有这 2 个强大整数。
```

<strong>示例 3：</strong>

```
输入：start = 1000, finish = 2000, limit = 4, s = "3000"
输出：0
解释：区间 [1000..2000] 内的整数都小于 3000 ，所以 "3000" 不可能是这个区间内任何整数的后缀。
```

<strong>提示：</strong>

- `1 <= start <= finish <= 10¹⁵`

- `1 <= limit <= 9`

- `1 <= s.length <= floor(log<sub>10</sub>(finish)) + 1`

- `s` 数位中每个数字都小于等于 `limit` 。

- `s` 不包含任何前导 0 。

## 二、思考过程

先抓住题目的对象与目标：**统计强大整数的数目**。它被标记为「数学、字符串、动态规划」，难度为「困难」。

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
    def numberOfPowerfulInt(self, start: int, finish: int, limit: int, s: str) -> int:
        ls = len(s)
        sv = int(s)
        pw = 10 ** ls
        def count_len_P(y, P):
            if y < 10 ** (P - 1):
                return 0
            digs = list(map(int, str(y)))
            total = 0
            for i in range(P):
                up = digs[i]
                rest = P - i - 1
                lo_d = 1 if i == 0 else 0
                for d in range(lo_d, up):
                    if d > limit:
                        break
                    total += (limit + 1) ** rest
                if up > limit:
                    return total
            return total + 1
        def count_upto(X):
            if X < sv:
                return 0
            total = 0
            if sv <= X:
                total += 1
            mxlen = len(str(X))
            for L in range(ls + 1, mxlen + 1):
                P = L - ls
                if L < mxlen:
                    total += limit * (limit + 1) ** (P - 1)
                else:
                    hi = min((X - sv) // pw, 10 ** P - 1)
                    total += count_len_P(hi, P)
            return total
        return count_upto(finish) - count_upto(start - 1)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 12 行：`for i in range(P):` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `return 0`；第 21 行 `return total` |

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
    A["读题：统计强大整数的数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

