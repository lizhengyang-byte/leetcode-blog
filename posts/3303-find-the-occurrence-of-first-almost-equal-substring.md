---
title: "3303. 第一个几乎相等子字符串的下标"
problem_id: "3303"
slug: "find-the-occurrence-of-first-almost-equal-substring"
difficulty: "困难"
category: "字符串"
tags: ["字符串", "String Matching", "KMP 算法"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-occurrence-of-first-almost-equal-substring/"
generated: "2026-12-05"
---

# 3303. 第一个几乎相等子字符串的下标

> **难度**：困难　**主题**：字符串 · String Matching · KMP 算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-occurrence-of-first-almost-equal-substring/)

## 一、题意与约束

给你两个字符串 `s` 和 `pattern` 。

如果一个字符串 `x` 修改 <strong>至多</strong> 一个字符会变成 `y` ，那么我们称它与 `y` <strong>几乎相等</strong> 。

请你返回 `s` 中下标 <strong>最小</strong> 的 子字符串 ，它与 `pattern` <strong>几乎相等</strong> 。如果不存在，返回 `-1` 。

<strong>子字符串</strong> 是字符串中的一个 <strong>非空</strong>、连续的字符序列。

<strong>示例 1：</strong>

<strong>输入：</strong>s = "abcdefg", pattern = "bcdffg"

<strong>输出：</strong>1

<strong>解释：</strong>

将子字符串 `s[1..6] == "bcdefg"` 中 `s[4]` 变为 `"f"` ，得到 `"bcdffg"` 。

<strong>示例 2：</strong>

<strong>输入：</strong>s = "ababbababa", pattern = "bacaba"

<strong>输出：</strong>4

<strong>解释：</strong>

将子字符串 `s[4..9] == "bababa"` 中 `s[6]` 变为 `"c"` ，得到 `"bacaba"` 。

<strong>示例 3：</strong>

<strong>输入：</strong>s = "abcd", pattern = "dba"

<strong>输出：</strong>-1

<strong>示例 4：</strong>

<strong>输入：</strong>s = "dde", pattern = "d"

<strong>输出：</strong>0

<strong>提示：</strong>

- `1 <= pattern.length < s.length <= 10⁵`

- `s` 和 `pattern` 都只包含小写英文字母。

<strong>进阶：</strong>如果题目变为 <strong>至多</strong> `k` 个 <strong>连续</strong> 字符可以被修改，你可以想出解法吗？

## 二、思考过程

先抓住题目的对象与目标：**第一个几乎相等子字符串的下标**。它被标记为「字符串、String Matching、KMP 算法」，难度为「困难」。

第一层思考：字符串问题的核心是“前缀/后缀/模式”的复用。哈希、KMP、字典树或后缀结构都是把重复比较压缩成可复用的信息。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **字符串**。形式化建模如下：

字符串 $s=s_0s_1\cdots s_{n-1}$ 的前缀函数定义为
$$\pi[i]=\max\lbrace k<i: s[0..k-1]=s[i-k+1..i]\rbrace.$$
它刻画“既是前缀又是后缀”的最长长度，使模式匹配在均摊 $O(n)$ 内完成。

![字符串结构示意图](../assets/diagrams/string.svg)

*图：前缀复用：预处理模式，文本指针不回溯。*

## 四、算法设计

1. 确定前缀/模式结构
2. 预处理哈希或前缀函数
3. 线性扫描匹配
4. 汇总匹配位置

## 五、代码实现

```python3
class Solution:
    def minStartingIndex(self, s: str, pattern: str) -> int:
        n, m = len(s), len(pattern)
        if m > n:
            return -1
        BASE = 911382323
        MASK = (1 << 64) - 1
        def build(t):
            h = [0] * (len(t) + 1)
            p = [1] * (len(t) + 1)
            for i, ch in enumerate(t):
                h[i + 1] = ((h[i] * BASE) + ord(ch)) & MASK
                p[i + 1] = (p[i] * BASE) & MASK
            return h, p
        hs, ps = build(s)
        hp, pp = build(pattern)
        def sub(h, p, l, r):
            return (h[r] - h[l] * p[r - l]) & MASK
        ph = hp[m]
        for i in range(n - m + 1):
            lo, hi = 0, m
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if sub(hs, ps, i, i + mid) == sub(hp, pp, 0, mid):
                    lo = mid
                else:
                    hi = mid - 1
            k = lo
            if k == m:
                return i
            rem = m - k - 1
            if rem == 0 or sub(hs, ps, i + k + 1, i + m) == sub(hp, pp, k + 1, m):
                return i
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 11 行：`for i, ch in enumerate(t):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return -1`；第 14 行 `return h, p` |

代码的骨架是“维护 字符串 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀函数保持“最长真前缀等于后缀”的定义；失配时沿 border 链回退不会跳过可行长度。

## 八、复杂度分析

- **时间**：O(n)（一次扫描）或 O(n log n)
- **空间**：O(n)（前缀/后缀结构）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空串
- 大小写与字符集
- 前缀函数下标偏移

## 十、算法地图

```mermaid
flowchart LR
    A["读题：第一个几乎相等子字符串的下标"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

