---
title: "3995. 转换字符串的最小成本 III"
problem_id: "3995"
slug: "minimum-cost-to-convert-string-iii"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-to-convert-string-iii/"
generated: "2026-12-05"
---

# 3995. 转换字符串的最小成本 III

> **难度**：困难　**主题**：数组 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-to-convert-string-iii/)

## 一、题意与约束

给你两个字符串 `source` 和 `target`。

同时给你一个二维字符串数组 `rules`，其中 `rules[i] = [pattern<sub>i</sub>, replacement<sub>i</sub>]`，以及一个整数数组 `costs`，其中 `costs[i]` 是应用 `rules[i]` 的基本成本。两个数组长度相同。此外，`pattern<sub>i</sub>` 和 `replacement<sub>i</sub>` 的长度也相同。

你可以 <strong>任意</strong> 次数地应用 <strong>任意</strong> 规则。每次应用规则 `rule[i]` 的过程如下：

- 选择当前字符串的一个下标 `l`，使得从 `l` 到 `l + pattern<sub>i</sub>.length - 1` 的位置范围存在于当前字符串中，并且这些位置中 <strong>没有</strong> 任何一个在之前的规则应用中被使用过。

- 对于 `pattern<sub>i</sub>` 每个下标 `j`，字符 `pattern<sub>i</sub>[j]` 必须 <strong>等于</strong> 当前字符串位置 `l + j` 处的字符，或者是 `'*'`。

- 将该范围内的字符替换为 `replacement<sub>i</sub>`。替换内容将 <strong>完全</strong> 按照给定的使用，且不包含通配符。

- 这次规则应用的成本是 `costs[i]` <strong>加上</strong> `pattern<sub>i</sub>` 中 `'*'` 字符的数量。

- 一旦某个字符位置在某次规则应用中被使用，它就 <strong>不能</strong> 在 <strong>后续</strong> 的任何规则应用中被再次使用。

因为每个 `pattern<sub>i</sub>` 和 `replacement<sub>i</sub>` 的长度都相同，所以在每次规则应用之后，字符的位置都会保留。

返回将 `source` 转换为 `target` 所需的 <strong>最小</strong> 总成本。如果无法完成转换，则返回 -1。

<strong>示例 1：</strong>

<strong>输入：</strong> source = "hello", target = "world", rules = [["he","wo"],["llo","rld"]], costs = [3,4]

<strong>输出：</strong> 7

<strong>解释：</strong>

- 应用 `rules[0]`，将 `"he"` 替换为 `"wo"`，成本为 3，字符串变为 `"wollo"`。

- 应用 `rules[1]`，将 `"llo"` 替换为 `"rld"`，成本为 4，字符串变为 `"world"`。

- 总成本为 `3 + 4 = 7`。

<strong>示例 2：</strong>

<strong>输入：</strong> source = "cat", target = "dog", rules = [["c*t","dog"]], costs = [2]

<strong>输出：</strong> 3

<strong>解释：</strong>

- 应用 `rules[0]` 将 `"cat"` 替换为 `"dog"`。通配符 `'*'` 匹配 `'a'`，在基本成本 2 的基础上增加 1。

- 总成本为 `2 + 1 = 3`。

<strong>示例 3：</strong>

<strong>输入：</strong> source = "test", target = "next", rules = [["*e*t","next"]], costs = [4]

<strong>输出：</strong> 6

<strong>解释：</strong>

- 应用 `rules[0]` 将 `"test"` 替换为 `"next"`。第一个通配符匹配 `'t'`，第二个通配符匹配 `'s'`，在基本成本 4 的基础上增加 2。

- 总成本为 `4 + 2 = 6`。

<strong>示例 4：</strong>

<strong>输入：</strong> source = "ab", target = "bc", rules = [["a*","bd"]], costs = [9]

<strong>输出：</strong> -1

<strong>解释：</strong>

没有任何规则应用序列可以将 `source` 转换为 `target`，因此答案是 -1。

<strong>提示：</strong>

- `1 <= source.length, target.length <= 5000`

- `source` 和 `target` 仅由小写英文字母组成。

- `1 <= rules.length == costs.length <= 200`

- `rules[i] = [pattern<sub>i</sub>, replacement<sub>i</sub>]`

- `1 <= pattern<sub>i</sub>.length == replacement<sub>i</sub>.length <= 20`

- `pattern<sub>i</sub>` 至少包含一个小写英文字母，且最多包含 5 个 `'*'` 字符。

- `replacement<sub>i</sub>` 仅包含小写英文字母。

- `1 <= costs[i] <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**转换字符串的最小成本 III**。它被标记为「数组、字符串、动态规划」，难度为「困难」。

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
    def minCost(self, source: str, target: str, rules: list[list[str]], costs: list[int]) -> int:
        n = len(source)
        INF = float('inf')
        dp = [INF] * (n + 1)
        dp[0] = 0
        rl = []
        for (p, r), c in zip(rules, costs):
            rl.append((p, r, c + p.count('*'), len(p)))
        for i in range(n):
            if dp[i] == INF:
                continue
            if source[i] == target[i] and dp[i + 1] > dp[i]:
                dp[i + 1] = dp[i]
            for p, r, c, L in rl:
                if i + L > n:
                    continue
                ok = True
                for j in range(L):
                    pc = p[j]
                    if pc != '*' and pc != source[i + j]:
                        ok = False
                        break
                if not ok:
                    continue
                if target[i:i + L] != r:
                    continue
                v = dp[i] + c
                if v < dp[i + L]:
                    dp[i + L] = v
        return -1 if dp[n] == INF else dp[n]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 9 行：`for (p, r), c in zip(rules, costs):` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 32 行 `return -1 if dp[n] == INF else dp[n]` |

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
    A["读题：转换字符串的最小成本 III"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

