---
title: "3320. 统计能获胜的出招序列数"
problem_id: "3320"
slug: "count-the-number-of-winning-sequences"
difficulty: "困难"
category: "动态规划"
tags: ["字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-the-number-of-winning-sequences/"
generated: "2026-12-05"
---

# 3320. 统计能获胜的出招序列数

> **难度**：困难　**主题**：字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-the-number-of-winning-sequences/)

## 一、题意与约束

Alice 和 Bob 正在玩一个幻想战斗游戏，游戏共有 `n` 回合，每回合双方各自都会召唤一个魔法生物：火龙（`F`）、水蛇（`W`）或地精（`E`）。每回合中，双方 <strong>同时</strong>召唤魔法生物，并根据以下规则得分：

- 如果一方召唤火龙而另一方召唤地精，召唤 <strong>火龙</strong>的玩家将获得一分。

- 如果一方召唤水蛇而另一方召唤火龙，召唤 <strong>水蛇</strong>的玩家将获得一分。

- 如果一方召唤地精而另一方召唤水蛇，召唤 <strong>地精</strong>的玩家将获得一分。

- 如果双方召唤相同的生物，那么两个玩家都不会获得分数。

给你一个字符串 `s`，包含 `n` 个字符 `'F'`、`'W'` 和 `'E'`，代表 Alice 每回合召唤的生物序列：

- 如果 `s[i] == 'F'`，Alice 召唤火龙。

- 如果 `s[i] == 'W'`，Alice 召唤水蛇。

- 如果 `s[i] == 'E'`，Alice 召唤地精。

Bob 的出招序列未知，但保证 Bob 不会在连续两个回合中召唤相同的生物。如果在 `n` 轮后 Bob 获得的总分<strong>严格大于</strong> Alice 的总分，则 Bob 战胜 Alice。

返回 Bob 可以用来战胜 Alice 的不同出招序列的数量。

由于答案可能非常大，请返回答案对 `10⁹+ 7` <strong>取余</strong> 后的结果。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "FFF"

<strong>输出：</strong> 3

<strong>解释：</strong>

Bob 可以通过以下 3 种出招序列战胜 Alice：`"WFW"`、`"FWF"` 或 `"WEW"`。注意，其他如 `"WWE"` 或 `"EWW"` 的出招序列是无效的，因为 Bob 不能在连续两个回合中使用相同的生物。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "FWEFW"

<strong>输出：</strong> 18

<strong>解释：</strong>

Bob 可以通过以下出招序列战胜 Alice：`"FWFWF"`、`"FWFWE"`、`"FWEFE"`、`"FWEWE"`、`"FEFWF"`、`"FEFWE"`、`"FEFEW"`、`"FEWFE"`、`"WFEFE"`、`"WFEWE"`、`"WEFWF"`、`"WEFWE"`、`"WEFEF"`、`"WEFEW"`、`"WEWFW"`、`"WEWFE"`、`"EWFWE"` 或 `"EWEWE"`。

<strong>提示：</strong>

- `1 <= s.length <= 1000`

- `s[i]` 是 `'F'`、`'W'` 或 `'E'` 中的一个。

## 二、思考过程

先抓住题目的对象与目标：**统计能获胜的出招序列数**。它被标记为「字符串、动态规划」，难度为「困难」。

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
    def countWinningSequences(self, s: str) -> int:
        MOD = 10**9 + 7
        idx = {'F': 0, 'W': 1, 'E': 2}
        sc = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        for b in range(3):
            for a in range(3):
                if (b - 1) % 3 == a:
                    sc[b][a] = 1
                elif (a - 1) % 3 == b:
                    sc[b][a] = -1
        n = len(s)
        W = 2 * n + 1
        a0 = idx[s[0]]
        dp = [[0] * W for _ in range(3)]
        for b in range(3):
            dp[b][n + sc[b][a0]] = 1
        for i in range(1, n):
            a = idx[s[i]]
            S = [0] * W
            for b in range(3):
                row = dp[b]
                for j in range(W):
                    S[j] += row[j]
            nd = [[0] * W for _ in range(3)]
            for nb in range(3):
                add = sc[nb][a]
                tgt = nd[nb]
                sub = dp[nb]
                lo = n - i
                hi = n + i
                for d in range(lo, hi + 1):
                    v = S[d] - sub[d]
                    if v:
                        tgt[d + add] = (tgt[d + add] + v) % MOD
            dp = nd
        return sum(sum(dp[b][n + 1:]) for b in range(3)) % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 6 行：`for b in range(3):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 37 行 `return sum(sum(dp[b][n + 1:]) for b in range(3)) % MOD` |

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
    A["读题：统计能获胜的出招序列数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

