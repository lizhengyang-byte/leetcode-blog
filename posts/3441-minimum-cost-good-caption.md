---
title: "3441. 变成好标题的最少代价"
problem_id: "3441"
slug: "minimum-cost-good-caption"
difficulty: "困难"
category: "动态规划"
tags: ["字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-good-caption/"
generated: "2026-12-05"
---

# 3441. 变成好标题的最少代价

> **难度**：困难　**主题**：字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-good-caption/)

## 一、题意与约束

给你一个长度为 `n` 的字符串 `caption` 。如果字符串中 <strong>每一个</strong> 字符都位于连续出现 <strong>至少 3 次</strong> 的组中，那么我们称这个字符串是 <strong>好</strong> 标题。

比方说：

- `"aaabbb"` 和 `"aaaaccc"` 都是 <strong>好</strong> 标题。

- `"aabbb"` 和 `"ccccd"` 都 <strong>不是</strong> 好标题。

你可以对字符串执行以下操作 <strong>任意</strong> 次：

选择一个下标 `i`（其中 `0 <= i < n` ）然后将该下标处的字符变为：

- 该字符在字母表中 <strong>前</strong> 一个字母（前提是 `caption[i] != 'a'` ）

- 该字符在字母表中 <strong>后</strong> 一个字母（`caption[i] != 'z'` ）

你的任务是用 <strong>最少</strong> 操作次数将 `caption` 变为 <strong>好</strong> 标题。如果存在 <strong>多种</strong> 好标题，请返回它们中 <strong>字典序最小</strong> 的一个。如果 <strong>无法</strong> 得到好标题，请你返回一个空字符串 `""` 。

在字符串 `a` 和 `b` 中，如果两个字符串第一个不同的字符处，字符串 `a` 的字母比 `b` 的字母在字母表里出现的顺序更早，那么我们称字符串 `a` 的 <strong>字典序</strong> 比 `b` <strong>小</strong> 。如果两个字符串前 `min(a.length, b.length)` 个字符都相同，那么较短的一个字符串字典序比另一个字符串小。

<strong>示例 1：</strong>

<strong>输入：</strong>caption = "cdcd"

<strong>输出：</strong>"cccc"

<strong>解释：</strong>

无法用少于 2 个操作将字符串变为好标题。2 次操作得到好标题的方案包括：

- `"dddd"` ：将 `caption[0]` 和 `caption[2]` 变为它们后一个字符 `'d'` 。

- `"cccc"` ：将 `caption[1]` 和 `caption[3]` 变为它们前一个字符 `'c'` 。

由于 `"cccc"` 字典序比 `"dddd"` 小，所以返回 `"cccc"` 。

<strong>示例 2：</strong>

<strong>输入：</strong>caption = "aca"

<strong>输出：</strong>"aaa"

<strong>解释：</strong>

无法用少于 2 个操作将字符串变为好标题。2 次操作得到好标题的方案包括：

- 操作 1：将 `caption[1]` 变为 `'b'` ，`caption = "aba"` 。

- 操作 2：将 `caption[1]` 变为 `'a'` ，`caption = "aaa"` 。

所以返回 `"aaa"` 。

<strong>示例 3：</strong>

<strong>输入：</strong>caption = "bc"

<strong>输出：</strong>""

<strong>解释：</strong>

由于字符串的长度小于 3 ，无法将字符串变为好标题。

<strong>提示：</strong>

- `1 <= caption.length <= 5 * 10⁴`

- `caption` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**变成好标题的最少代价**。它被标记为「字符串、动态规划」，难度为「困难」。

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
from array import array
class Solution:
    def minCostGoodCaption(self, caption: str) -> str:
        n = len(caption)
        if n < 3:
            return ""
        INF = 10**15
        f = [None] * (n + 1)
        last = array('q', [INF]) * 78
        for c in range(26):
            last[c * 3 + 2] = 0
        f[n] = last
        val = [ord(ch) - 97 for ch in caption]
        for i in range(n - 1, 0, -1):
            nxt = f[i + 1]
            b1 = INF; b2 = INF; bc = -1
            x = val[i]
            for c in range(26):
                v = (x - c if x >= c else c - x) + nxt[c * 3]
                if v < b1:
                    b2 = b1; b1 = v; bc = c
                elif v < b2:
                    b2 = v
            cur = array('q', [INF]) * 78
            for c in range(26):
                co = x - c
                if co < 0: co = -co
                base = c * 3
                cur[base] = co + nxt[base + 1]
                cur[base + 1] = co + nxt[base + 2]
                same = co + nxt[base + 2]
                other = b1 if bc != c else b2
                cur[base + 2] = same if same < other else other
            f[i] = cur
        best = INF
        c0 = -1
        for c in range(26):
            co = val[0] - c
            if co < 0: co = -co
            v = co + f[1][c * 3]
            if v < best:
                best = v; c0 = c
        if best >= INF:
            return ""
        res = [chr(97 + c0)]
        c = c0; cnt = 1; i = 1
        while i < n:
            co = abs(val[i] - c)
            if cnt < 3:
                ncnt = cnt + 1
                a1 = f[i][c * 3 + cnt - 1]
                b1 = f[i + 1][c * 3 + ncnt - 1]
                if a1 < INF and b1 < INF and a1 == co + b1:
                    res.append(chr(97 + c))
                    cnt = ncnt; i += 1; continue
                return ""
            chosen = -1
            lhs = f[i][c * 3 + 2]
            for d in range(26):
                ncnt = 3 if d == c else 1
                cd = abs(val[i] - d)
                b1 = f[i + 1][d * 3 + ncnt - 1]
                if lhs < INF and b1 < INF and lhs == cd + b1:
                    chosen = d; break
            if chosen < 0:
                return ""
            oldc = c
            res.append(chr(97 + chosen))
            c = chosen
            cnt = 3 if chosen == oldc else 1
            i += 1
        return ''.join(res) if cnt == 3 else ""

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 10 行：`for c in range(26):` |
| 分支 | 17 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 6 行 `return ""`；第 44 行 `return ""` |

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
    A["读题：变成好标题的最少代价"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

