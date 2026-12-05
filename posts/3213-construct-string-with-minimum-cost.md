---
title: "3213. 最小代价构造字符串"
problem_id: "3213"
slug: "construct-string-with-minimum-cost"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "字符串", "动态规划", "后缀数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/construct-string-with-minimum-cost/"
generated: "2026-12-05"
---

# 3213. 最小代价构造字符串

> **难度**：困难　**主题**：数组 · 字符串 · 动态规划 · 后缀数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/construct-string-with-minimum-cost/)

## 一、题意与约束

给你一个字符串 `target`、一个字符串数组 `words` 以及一个整数数组 `costs`，这两个数组长度相同。

设想一个空字符串 `s`。

你可以执行以下操作任意次数（包括 <strong>零</strong>次）：

- 选择一个在范围 `[0, words.length - 1]` 的索引 `i`。

- 将 `words[i]` 追加到 `s`。

- 该操作的成本是 `costs[i]`。

返回使 `s` 等于 `target` 的 <strong>最小</strong> 成本。如果不可能，返回 `-1`。

<strong>示例 1：</strong>

<strong>输入：</strong> target = "abcdef", words = ["abdef","abc","d","def","ef"], costs = [100,1,1,10,5]

<strong>输出：</strong> 7

<strong>解释：</strong>

- 选择索引 1 并以成本 1 将 `"abc"` 追加到 `s`，得到 `s = "abc"`。

- 选择索引 2 并以成本 1 将 `"d"` 追加到 `s`，得到 `s = "abcd"`。

- 选择索引 4 并以成本 5 将 `"ef"` 追加到 `s`，得到 `s = "abcdef"`。

<strong>示例 2：</strong>

<strong>输入：</strong> target = "aaaa", words = ["z","zz","zzz"], costs = [1,10,100]

<strong>输出：</strong> -1

<strong>解释：</strong>

无法使 `s` 等于 `target`，因此返回 -1。

<strong>提示：</strong>

- `1 <= target.length <= 5 * 10⁴`

- `1 <= words.length == costs.length <= 5 * 10⁴`

- `1 <= words[i].length <= target.length`

- 所有 `words[i].length` 的总和小于或等于 `5 * 10⁴`

- `target` 和 `words[i]` 仅由小写英文字母组成。

- `1 <= costs[i] <= 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**最小代价构造字符串**。它被标记为「数组、字符串、动态规划、后缀数组」，难度为「困难」。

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
from typing import List

class Solution:
    def minimumCost(self, target: str, words: List[str], costs: List[int]) -> int:
        lengths = {len(w) for w in words}
        maxlen = max(lengths)
        n = len(target)
        INF = 10**18
        if maxlen <= len(lengths):
            nxt = [{}]
            val = [INF]
            for w, c in zip(words, costs):
                o = 0
                for ch in w:
                    x = ord(ch) - 97
                    p = nxt[o].get(x)
                    if p is None:
                        p = len(nxt)
                        nxt[o][x] = p
                        nxt.append({})
                        val.append(INF)
                    o = p
                if c < val[o]:
                    val[o] = c
            dp = [INF] * (n + 1)
            dp[0] = 0
            for i in range(n):
                base = dp[i]
                if base >= INF:
                    continue
                o = 0
                j = i
                while j < n:
                    p = nxt[o].get(ord(target[j]) - 97)
                    if p is None:
                        break
                    o = p
                    j += 1
                    c = val[o]
                    if c < INF:
                        v = base + c
                        if v < dp[j]:
                            dp[j] = v
            return -1 if dp[n] >= INF else dp[n]

        MOD = (1 << 64) - 1
        BASE = 911382323
        best = {}
        for w, c in zip(words, costs):
            h = 0
            for ch in w:
                h = (h * BASE + ord(ch) - 96) & MOD
            key = (len(w), h)
            old = best.get(key)
            if old is None or c < old:
                best[key] = c
        pw = [1] * (n + 1)
        pre = [0] * (n + 1)
        for i, ch in enumerate(target):
            pw[i + 1] = (pw[i] * BASE) & MOD
            pre[i + 1] = (pre[i] * BASE + ord(ch) - 96) & MOD
        dp = [INF] * (n + 1)
        dp[0] = 0
        lens = sorted(lengths)
        for i in range(n):
            base = dp[i]
            if base >= INF:
                continue
            pi = pre[i]
            rem = n - i
            for L in lens:
                if L > rem:
                    break
                j = i + L
                h = (pre[j] - pi * pw[L]) & MOD
                c = best.get((L, h))
                if c is not None:
                    v = base + c
                    if v < dp[j]:
                        dp[j] = v
        return -1 if dp[n] >= INF else dp[n]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 5 行：`lengths = {len(w) for w in words}` |
| 分支 | 14 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 44 行 `return -1 if dp[n] >= INF else dp[n]`；第 81 行 `return -1 if dp[n] >= INF else dp[n]` |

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
    A["读题：最小代价构造字符串"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **动态规划** 的迁移训练。深读要追问“状态为什么这样定义”。把状态看作对历史信息的压缩：只要两个历史前缀在状态上等价，后续决策就完全一致。于是状态数决定时间下界，转移数决定每格代价；滚动数组不是技巧，而是证明某一维只被相邻层依赖。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
