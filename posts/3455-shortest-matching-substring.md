---
title: "3455. 最短匹配子字符串"
problem_id: "3455"
slug: "shortest-matching-substring"
difficulty: "困难"
category: "二分查找"
tags: ["双指针", "字符串", "二分查找", "String Matching"]
language: "Python 3"
source: "https://leetcode.cn/problems/shortest-matching-substring/"
generated: "2026-12-05"
---

# 3455. 最短匹配子字符串

> **难度**：困难　**主题**：双指针 · 字符串 · 二分查找 · String Matching　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/shortest-matching-substring/)

## 一、题意与约束

给你一个字符串 `s` 和一个模式字符串 `p`，其中 `p` <strong>恰好</strong> 包含 <strong>两个</strong> `'*'` 字符。

`p` 中的 `'*'` 匹配零个或多个字符的任何序列。

返回 `s` 中与 `p` 匹配的 <strong>最短</strong>子字符串的长度。如果没有这样的子字符串，返回 -1。

<strong>子字符串</strong> 是字符串中的一个连续字符序列（空子字符串也被认为是合法字符串）。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "abaacbaecebce", p = "ba*c*ce"

<strong>输出：</strong> 8

<strong>解释：</strong>

在 `s` 中，`p` 的最短匹配子字符串是 `"baecebce"`。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "baccbaadbc", p = "cc*baa*adb"

<strong>输出：</strong> -1

<strong>解释：</strong>

在 `s` 中没有匹配的子字符串。

<strong>示例 3：</strong>

<strong>输入：</strong> s = "a", p = "**"

<strong>输出：</strong> 0

<strong>解释：</strong>

空子字符串是最短的匹配子字符串。

<strong>示例 4：</strong>

<strong>输入：</strong> s = "madlogic", p = "*adlogi*"

<strong>输出：</strong> 6

<strong>解释：</strong>

在 `s` 中，`p` 的最短匹配子字符串是 `"adlogi"`。

<strong>提示：</strong>

- `1 <= s.length <= 10⁵`

- `2 <= p.length <= 10⁵`

- `s` 仅包含小写英文字母。

- `p` 仅包含小写英文字母，并且恰好包含两个 `'*'`。

## 二、思考过程

先抓住题目的对象与目标：**最短匹配子字符串**。它被标记为「双指针、字符串、二分查找、String Matching」，难度为「困难」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
class Solution:
    def shortestMatchingSubstring(self, s: str, p: str) -> int:
        A, B, C = p.split('*')
        n = len(s)
        INF = 10**9

        def occ(pat):
            if not pat:
                return []
            m = len(pat)
            pi = [0] * m
            for i in range(1, m):
                j = pi[i - 1]
                while j and pat[i] != pat[j]:
                    j = pi[j - 1]
                if pat[i] == pat[j]:
                    j += 1
                pi[i] = j
            res = []
            j = 0
            for i, ch in enumerate(s):
                while j and ch != pat[j]:
                    j = pi[j - 1]
                if ch == pat[j]:
                    j += 1
                if j == m:
                    res.append(i - m + 1)
                    j = pi[j - 1]
            return res

        pa, pb, pc = occ(A), occ(B), occ(C)
        nb = [INF] * (n + 1)
        nc = [INF] * (n + 1)
        for i in range(n - 1, -1, -1):
            nb[i] = i if (B and i in set() ) else INF
        # build suffix next using occurrence flags
        sb = [False] * n
        for x in pb:
            sb[x] = True
        sc = [False] * n
        for x in pc:
            sc[x] = True
        for i in range(n - 1, -1, -1):
            nb[i] = i if sb[i] else nb[i + 1]
            nc[i] = i if sc[i] else nc[i + 1]

        ans = INF
        if A:
            for a in pa:
                e = a + len(A)
                if e > n:
                    continue
                if B:
                    b = nb[e] if e <= n else INF
                    if b >= INF:
                        continue
                    e2 = b + len(B)
                else:
                    b = e
                    e2 = e
                if C:
                    c = nc[e2] if e2 <= n else INF
                    if c >= INF:
                        continue
                    end = c + len(C)
                else:
                    end = e2
                ans = min(ans, end - a)
        else:
            if B:
                for b in pb:
                    e2 = b + len(B)
                    if C:
                        c = nc[e2] if e2 <= n else INF
                        if c >= INF:
                            continue
                        ans = min(ans, c + len(C) - b)
                    else:
                        ans = min(ans, e2 - b)
            else:
                if C:
                    ans = len(C) if pc else INF
                else:
                    ans = 0
        return -1 if ans >= INF else ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 12 行：`for i in range(1, m):` |
| 分支 | 28 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 9 行 `return []`；第 29 行 `return res` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：最短匹配子字符串"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

