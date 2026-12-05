---
title: "3883. 统计满足数位和数组的非递减数组数目"
problem_id: "3883"
slug: "count-non-decreasing-arrays-with-given-digit-sums"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-non-decreasing-arrays-with-given-digit-sums/"
generated: "2026-12-05"
---

# 3883. 统计满足数位和数组的非递减数组数目

> **难度**：困难　**主题**：数组 · 动态规划 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-non-decreasing-arrays-with-given-digit-sums/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `digitSum`。

如果一个长度为 `n` 的数组 `arr` 满足以下条件，则认为它是 <strong>有效</strong> 的：

- `0 <= arr[i] <= 5000`

- 它是 <strong>非递减</strong> 的。

- `arr[i]` 的 <strong>数位和</strong> <strong>等于</strong> `digitSum[i]`。

返回一个整数，表示 <strong>不同的有效数组</strong> 的数量。由于答案可能很大，请将其对 `10⁹+ 7` 取模后返回。

如果一个数组的每个元素都大于或等于它的前一个元素（如果存在），则称该数组是 <strong>非递减</strong> 的。

<strong>示例 1：</strong>

<strong>输入：</strong> digitSum = [25,1]

<strong>输出：</strong> 6

<strong>解释：</strong>

数位和为 25 的数字有 799、889、898、979、988 和 997。

数位和为 1 且可以出现在这些值之后同时保持数组非递减的唯一数字是 1000。

因此，有效数组为 `[799, 1000]`、`[889, 1000]`、`[898, 1000]`、`[979, 1000]`、`[988, 1000]` 和 `[997, 1000]`。

因此，答案是 6。

<strong>示例 2：</strong>

<strong>输入：</strong> digitSum = [1]

<strong>输出：</strong> 4

<strong>解释：</strong>

有效数组为 `[1]`、`[10]`、`[100]` 和 `[1000]`。

因此，答案是 4。

<strong>示例 3：</strong>

<strong>输入：</strong> digitSum = [2,49,23]

<strong>输出：</strong> 0

<strong>解释：</strong>

在范围 [0, 5000] 内没有数位和为 49 的整数。因此，答案是 0。

<strong>提示：</strong>

- `1 <= digitSum.length <= 1000`

- `0 <= digitSum[i] <= 50`

## 二、思考过程

先抓住题目的对象与目标：**统计满足数位和数组的非递减数组数目**。它被标记为「数组、动态规划、前缀和」，难度为「困难」。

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
from bisect import bisect_right
class Solution:
    def countArrays(self, digitSum: list[int]) -> int:
        MOD = 10**9 + 7
        by = [[] for _ in range(51)]
        for v in range(5001):
            by[sum(map(int, str(v)))].append(v)
        vals = [by[d] for d in digitSum]
        prev = vals[0]
        dp = [1] * len(prev)
        for i in range(1, len(vals)):
            cur = vals[i]
            if not cur or not prev:
                return 0
            pref = [0] * (len(prev) + 1)
            for j, c in enumerate(dp):
                pref[j+1] = (pref[j] + c) % MOD
            ndp = []
            ok = False
            for v in cur:
                idx = bisect_right(prev, v)
                c = pref[idx]
                ndp.append(c)
                if c:
                    ok = True
            if not ok:
                return 0
            prev = cur
            dp = ndp
        return sum(dp) % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 5 行：`by = [[] for _ in range(51)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 14 行 `return 0`；第 27 行 `return 0` |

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
    A["读题：统计满足数位和数组的非递减数组数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

