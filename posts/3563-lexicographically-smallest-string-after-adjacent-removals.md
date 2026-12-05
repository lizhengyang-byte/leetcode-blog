---
title: "3563. 移除相邻字符后字典序最小的字符串"
problem_id: "3563"
slug: "lexicographically-smallest-string-after-adjacent-removals"
difficulty: "困难"
category: "动态规划"
tags: ["字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/lexicographically-smallest-string-after-adjacent-removals/"
generated: "2026-12-05"
---

# 3563. 移除相邻字符后字典序最小的字符串

> **难度**：困难　**主题**：字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/lexicographically-smallest-string-after-adjacent-removals/)

## 一、题意与约束

给你一个由小写英文字母组成的字符串 `s`。

你可以进行以下操作任意次（包括零次）：

- 移除字符串中 <strong>任意</strong>一对 <strong>相邻</strong>字符，这两个字符在字母表中是 <strong>连续</strong>的，无论顺序如何（例如，`'a'` 和 `'b'`，或者 `'b'` 和 `'a'`）。

- 将剩余字符左移以填补空隙。

返回经过最优操作后可以获得的 <strong>字典序最小</strong>的字符串。

当且仅当在第一个不同的位置上，字符串 `a` 的字母在字母表中出现的位置早于字符串 `b` 的字母，则认为字符串 `a` 的 <strong>字典序小于</strong>字符串 `b`，。

如果 `min(a.length, b.length)` 个字符都相同，则较短的字符串字典序更小。

<strong>注意：</strong>字母表被视为循环的，因此 `'a'` 和 `'z'` 也视为连续。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "abc"

<strong>输出：</strong> "a"

<strong>解释：</strong>

- 从字符串中移除 `"bc"`，剩下 `"a"`。

- 无法进行更多操作。因此，经过所有可能的移除后，字典序最小的字符串是 `"a"`。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "bcda"

<strong>输出：</strong> ""

<strong>解释：</strong>

- 从字符串中移除 `"cd"`，剩下 `"ba"`。

- 从字符串中移除 `"ba"`，剩下 `""`。

- 无法进行更多操作。因此，经过所有可能的移除后，字典序最小的字符串是 `""`。

<strong>示例 3：</strong>

<strong>输入：</strong> s = "zdce"

<strong>输出：</strong> "zdce"

<strong>解释：</strong>

- 从字符串中移除 `"dc"`，剩下 `"ze"`。

- 无法对 `"ze"` 进行更多操作。

- 然而，由于 `"zdce"` 的字典序小于 `"ze"`。因此，经过所有可能的移除后，字典序最小的字符串是 `"zdce"`。

<strong>提示：</strong>

- `1 <= s.length <= 250`

- `s` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**移除相邻字符后字典序最小的字符串**。它被标记为「字符串、动态规划」，难度为「困难」。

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
    def lexicographicallySmallestString(self, s: str) -> str:
        n = len(s)
        ok = [[False] * n for _ in range(n)]
        # ok[l][r] inclusive; empty interval handled separately
        for l in range(n):
            pass
        def good(l, r):
            return l > r or ok[l][r]
        def adj(a, b):
            d = abs(ord(a) - ord(b))
            return d == 1 or d == 25
        for length in range(2, n + 1, 2):
            for l in range(0, n - length + 1):
                r = l + length - 1
                for k in range(l + 1, r + 1, 2):
                    if adj(s[l], s[k]) and good(l + 1, k - 1) and good(k + 1, r):
                        ok[l][r] = True
                        break
        from functools import lru_cache
        @lru_cache(None)
        def f(pos):
            if pos >= n or good(pos, n - 1):
                return ''
            best = None
            for i in range(pos, n):
                if good(pos, i - 1):
                    cand = s[i] + f(i + 1)
                    if best is None or cand < best:
                        best = cand
            return best
        return f(0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 4 行：`ok = [[False] * n for _ in range(n)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `return l > r or ok[l][r]`；第 12 行 `return d == 1 or d == 25` |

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
    A["读题：移除相邻字符后字典序最小的字符串"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

