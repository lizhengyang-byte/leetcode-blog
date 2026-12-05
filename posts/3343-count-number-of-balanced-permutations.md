---
title: "3343. 统计平衡排列的数目"
problem_id: "3343"
slug: "count-number-of-balanced-permutations"
difficulty: "困难"
category: "动态规划"
tags: ["数学", "字符串", "动态规划", "组合数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-number-of-balanced-permutations/"
generated: "2026-12-05"
---

# 3343. 统计平衡排列的数目

> **难度**：困难　**主题**：数学 · 字符串 · 动态规划 · 组合数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-number-of-balanced-permutations/)

## 一、题意与约束

给你一个字符串 `num` 。如果一个数字字符串的奇数位下标的数字之和与偶数位下标的数字之和相等，那么我们称这个数字字符串是 <strong>平衡的</strong> 。

请你返回 `num` <strong>不同排列</strong> 中，<strong>平衡</strong> 字符串的数目。

由于答案可能很大，请你将答案对 `10⁹+ 7` <strong>取余</strong> 后返回。

一个字符串的 <strong>排列</strong> 指的是将字符串中的字符打乱顺序后连接得到的字符串。

<strong>示例 1：</strong>

<strong>输入：</strong>num = "123"

<strong>输出：</strong>2

<strong>解释：</strong>

- `num` 的不同排列包括： `"123"` ，`"132"` ，`"213"` ，`"231"` ，`"312"` 和 `"321"` 。

- 它们之中，`"132"` 和 `"231"` 是平衡的。所以答案为 2 。

<strong>示例 2：</strong>

<strong>输入：</strong>num = "112"

<strong>输出：</strong>1

<strong>解释：</strong>

- `num` 的不同排列包括：`"112"` ，`"121"` 和 `"211"` 。

- 只有 `"121"` 是平衡的。所以答案为 1 。

<strong>示例 3：</strong>

<strong>输入：</strong>num = "12345"

<strong>输出：</strong>0

<strong>解释：</strong>

- `num` 的所有排列都是不平衡的。所以答案为 0 。

<strong>提示：</strong>

- `2 <= num.length <= 80`

- `num` 中的字符只包含数字 `'0'` 到 `'9'` 。

## 二、思考过程

先抓住题目的对象与目标：**统计平衡排列的数目**。它被标记为「数学、字符串、动态规划、组合数学」，难度为「困难」。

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
    def countBalancedPermutations(self, num: str) -> int:
        velunexorai = num
        M = 10**9 + 7
        n = len(velunexorai)
        cnt = [0] * 10
        for ch in velunexorai:
            cnt[int(ch)] += 1
        T = sum(i * cnt[i] for i in range(10))
        if T % 2:
            return 0
        half = T // 2
        e = (n + 1) // 2
        o = n // 2
        C = [[0] * (n + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            C[i][0] = 1
            for j in range(1, i + 1):
                C[i][j] = (C[i-1][j-1] + C[i-1][j]) % M
        dp = [[0] * (e + 1) for _ in range(half + 1)]
        dp[0][0] = 1
        P = 0
        for d in range(10):
            c = cnt[d]
            if not c:
                continue
            ndp = [[0] * (e + 1) for _ in range(half + 1)]
            for s in range(half + 1):
                row = dp[s]
                for j in range(e + 1):
                    v = row[j]
                    if not v:
                        continue
                    for k in range(c + 1):
                        if j + k > e:
                            break
                        rem_o = c - k
                        filled_o = P - j
                        if filled_o + rem_o > o:
                            continue
                        ns = s + k * d
                        if ns > half:
                            break
                        ways = C[e - j][k] * C[o - filled_o][rem_o] % M
                        ndp[ns][j + k] = (ndp[ns][j + k] + v * ways) % M
            dp = ndp
            P += c
        return dp[half][e] % M

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 7 行：`for ch in velunexorai:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 11 行 `return 0`；第 48 行 `return dp[half][e] % M` |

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
    A["读题：统计平衡排列的数目"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

