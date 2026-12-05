---
title: "3981. 统计从两个字符串形成目标字符串的不同方案数"
problem_id: "3981"
slug: "count-distinct-ways-to-form-target-from-two-strings"
difficulty: "困难"
category: "动态规划"
tags: ["字符串", "动态规划", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-distinct-ways-to-form-target-from-two-strings/"
generated: "2026-12-05"
---

# 3981. 统计从两个字符串形成目标字符串的不同方案数

> **难度**：困难　**主题**：字符串 · 动态规划 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-distinct-ways-to-form-target-from-two-strings/)

## 一、题意与约束

给你三个字符串 `word1`、`word2` 和 `target`。

你的任务是计算从 `word1` 和 `word2` 中选择字符以形成 `target` 的方案数，需满足以下条件：

- 对于 `target` 中的每个字符，从 `word1` 或 `word2` 中选择一个匹配的字符。

- 从 `word1` 中选择的下标必须是 <strong>严格</strong>递增的。

- 从 `word2` 中选择的下标必须是 <strong>严格</strong>递增的。

- 必须从 `word1` 和 `word2` <strong>两者</strong>中 <strong>至少</strong>各选择一个字符。

如果对于 `target` 中的 <strong>至少</strong>一个位置，选择的字符来自不同的字符串或不同的下标，则认为两种方案是不同的。

返回方案数。由于答案可能非常大，请返回它<strong>对</strong> `10⁹+ 7` <strong>取余</strong>后的结果。

<strong>示例 1：</strong>

<strong>输入：</strong> word1 = "abc", word2 = "bac", target = "abc"

<strong>输出：</strong> 5

<strong>解释：</strong>

有 5 种形成 `target` 的方案：

- `word1[0] = 'a'`, `word1[1] = 'b'`, `word2[2] = 'c'`

- `word1[0] = 'a'`, `word2[0] = 'b'`, `word1[2] = 'c'`

- `word1[0] = 'a'`, `word2[0] = 'b'`, `word2[2] = 'c'`

- `word2[1] = 'a'`, `word1[1] = 'b'`, `word1[2] = 'c'`

- `word2[1] = 'a'`, `word1[1] = 'b'`, `word2[2] = 'c'`

所有方案都保持了每个字符串内部递增的下标顺序，并且从每个字符串中至少选择了一个字符。

<strong>示例 2：</strong>

<strong>输入：</strong> word1 = "cd", word2 = "cd", target = "ccd"

<strong>输出：</strong> 4

<strong>解释：</strong>

有 4 种形成 `target` 的方案：

- `word1[0] = 'c'`, `word2[0] = 'c'`, `word1[1] = 'd'`

- `word1[0] = 'c'`, `word2[0] = 'c'`, `word2[1] = 'd'`

- `word2[0] = 'c'`, `word1[0] = 'c'`, `word1[1] = 'd'`

- `word2[0] = 'c'`, `word1[0] = 'c'`, `word2[1] = 'd'`

`target` 中的前两个 `'c'` 字符必须分别来自两个字符串。最后一个 `'d'` 可以从任意一个字符串中选择。

<strong>示例 3：</strong>

<strong>输入：</strong> word1 = "xy", word2 = "xy", target = "xyxy"

<strong>输出：</strong> 2

<strong>解释：</strong>

有 2 种形成 `target` 的方案：

- `word1[0] = 'x'`, `word1[1] = 'y'`, `word2[0] = 'x'`, `word2[1] = 'y'`

- `word2[0] = 'x'`, `word2[1] = 'y'`, `word1[0] = 'x'`, `word1[1] = 'y'`

`target` 中的每个 `"xy"` 部分完全来自同一个字符串。

<strong>示例 4：</strong>

<strong>输入：</strong> word1 = "ab", word2 = "cde", target = "ace"

<strong>输出：</strong> 1

<strong>解释：</strong>

唯一的方案是选择 `word1[0] = 'a'`、`word2[0] = 'c'` 和 `word2[2] = 'e'`。因此，答案为 1 。

<strong>提示：</strong>

- `1 <= word1.length, word2.length, target.length <= 100`

- `word1`、`word2` 和 `target` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**统计从两个字符串形成目标字符串的不同方案数**。它被标记为「字符串、动态规划、前缀和」，难度为「困难」。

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
    def interleaveCharacters(self, word1: str, word2: str, target: str) -> int:
        MOD = 10**9 + 7
        n, m, L = len(word1), len(word2), len(target)
        if L > n + m:
            return 0
        S = [[1] * (m + 1) for _ in range(n + 1)]
        for k in range(L - 1, -1, -1):
            ch = target[k]
            cur = [[0] * (m + 1) for _ in range(n + 1)]
            for j in range(m + 1):
                acc = 0
                for i in range(n, -1, -1):
                    cur[i][j] = acc
                    if i > 0 and word1[i - 1] == ch:
                        acc = (acc + S[i][j]) % MOD
            for i in range(n + 1):
                acc = 0
                row = cur[i]
                for j in range(m, -1, -1):
                    row[j] = (row[j] + acc) % MOD
                    if j > 0 and word2[j - 1] == ch:
                        acc = (acc + S[i][j]) % MOD
            S = cur
        tot = S[0][0]
        def single(w):
            N = len(w)
            g = [[0] * (N + 1) for _ in range(L + 1)]
            for i in range(N + 1):
                g[L][i] = 1
            for k in range(L - 1, -1, -1):
                for i in range(N - 1, -1, -1):
                    v = g[k][i + 1]
                    if w[i] == target[k]:
                        v += g[k + 1][i + 1]
                    g[k][i] = v % MOD
            return g[0][0]
        return (tot - single(word1) - single(word2)) % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 8 行：`S = [[1] * (m + 1) for _ in range(n + 1)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return 0`；第 38 行 `return g[0][0]` |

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
    A["读题：统计从两个字符串形成目标字符串的不同方案数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

