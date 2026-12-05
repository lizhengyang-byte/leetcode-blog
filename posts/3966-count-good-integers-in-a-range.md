---
title: "3966. 统计范围内的好整数"
problem_id: "3966"
slug: "count-good-integers-in-a-range"
difficulty: "困难"
category: "动态规划"
tags: ["数学", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-good-integers-in-a-range/"
generated: "2026-12-05"
---

# 3966. 统计范围内的好整数

> **难度**：困难　**主题**：数学 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-good-integers-in-a-range/)

## 一、题意与约束

给你三个整数 `l`，`r` 和 `k`。

如果一个数字中每一对 <strong>相邻</strong> 数位之间的 <strong>绝对差</strong> 都 <strong>至多</strong> 为 `k`，则称该数字为 <strong>好数</strong>。

返回在范围 `[l, r]`（包含边界）内的 <strong>好</strong> 整数的数量。

值 `x` 和 `y` 之间的 <strong>绝对差</strong> 定义为 `abs(x - y)`。

<strong>示例 1：</strong>

<strong>输入：</strong> l = 10, r = 15, k = 1

<strong>输出：</strong> 3

<strong>解释：</strong>

- 范围内的好整数有 10、11 和 12。

- 对于 10，`abs(1 - 0) = 1`。

- 对于 11，`abs(1 - 1) = 0`。

- 对于 12，`abs(1 - 2) = 1`。

- 所有这些差值都至多为 `k = 1`。因此，答案为 3。

<strong>示例 2：</strong>

<strong>输入：</strong> l = 201, r = 204, k = 2

<strong>输出：</strong> 2

<strong>解释：</strong>

- 范围内的好整数有 201 和 202。

- 对于 201，`abs(2 - 0) = 2` 且 `abs(0 - 1) = 1`。

- 对于 202，`abs(2 - 0) = 2` 且 `abs(0 - 2) = 2`。

- 因此，答案为 2。

<strong>提示：</strong>

- `10 <= l <= r <= 10¹⁵`

- `0 <= k <= 9`

## 二、思考过程

先抓住题目的对象与目标：**统计范围内的好整数**。它被标记为「数学、动态规划」，难度为「困难」。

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
    def goodIntegers(self, l: int, r: int, k: int) -> int:
        def count(X):
            if X <= 0:
                return 0
            digs = list(map(int, str(X)))
            n = len(digs)
            from functools import lru_cache
            memo = {}
            def dfs(pos, prev, tight, started):
                if pos == n:
                    return 1 if started else 0
                key = (pos, prev, tight, started)
                if key in memo:
                    return memo[key]
                up = digs[pos] if tight else 9
                total = 0
                for d in range(0, up + 1):
                    if started:
                        if abs(d - prev) > k:
                            continue
                        total += dfs(pos + 1, d, tight and d == up, True)
                    else:
                        if d == 0:
                            total += dfs(pos + 1, 10, tight and d == up, False)
                        else:
                            total += dfs(pos + 1, d, tight and d == up, True)
                memo[key] = total
                return total
            return dfs(0, 10, True, False)
        return count(r) - count(l - 1)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 19 行：`for d in range(0, up + 1):` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；搜索函数展开状态空间 |
| 返回 | 第 6 行 `return 0`；第 13 行 `return 1 if started else 0` |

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
    A["读题：统计范围内的好整数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

