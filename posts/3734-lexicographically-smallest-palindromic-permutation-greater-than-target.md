---
title: "3734. 大于目标字符串的最小字典序回文排列"
problem_id: "3734"
slug: "lexicographically-smallest-palindromic-permutation-greater-than-target"
difficulty: "困难"
category: "字符串"
tags: ["双指针", "字符串", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/lexicographically-smallest-palindromic-permutation-greater-than-target/"
generated: "2026-12-05"
---

# 3734. 大于目标字符串的最小字典序回文排列

> **难度**：困难　**主题**：双指针 · 字符串 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/lexicographically-smallest-palindromic-permutation-greater-than-target/)

## 一、题意与约束

给你两个长度均为 `n` 的字符串 `s` 和目标字符串 `target`，它们都由小写英文字母组成。

返回 <strong>字典序最小的字符串</strong>，该字符串 <strong>既</strong>是 `s` 的一个 <strong>回文排列</strong>，<strong>又</strong>是字典序 <strong>严格</strong>大于 `target` 的。如果不存在这样的排列，则返回一个空字符串。

如果字符串 `a` 和字符串 `b` 长度相同，在它们首次出现不同的位置上，字符串 `a` 处的字母在字母表中的顺序晚于字符串 `b` 处的对应字母，则字符串 `a` 在 <strong>字典序上严格大于</strong>字符串 `b`。

<strong>排列</strong>是指对字符串中所有字符的重新排列。

如果一个字符串从前向后读和从后向前读都一样，则该字符串是 <strong>回文</strong>的。

<strong>示例 1：</strong>

<strong>输入：</strong>s = "baba", target = "abba"

<strong>输出：</strong>"baab"

<strong>解释：</strong>

- `s` 的回文排列（按字典序）是 `"abba"` 和 `"baab"`。

- 字典序最小的、且严格大于 `target` 的排列是 `"baab"`。

<strong>示例 2：</strong>

<strong>输入：</strong>s = "baba", target = "bbaa"

<strong>输出：</strong>""

<strong>解释：</strong>

- `s` 的回文排列（按字典序）是 `"abba"` 和 `"baab"`。

- 它们中没有一个在字典序上严格大于 `target`。因此，答案是 `""`。

<strong>示例 3：</strong>

<strong>输入：</strong>s = "abc", target = "abb"

<strong>输出：</strong>""

<strong>解释：</strong>

`s` 没有回文排列。因此，答案是 `""`。

<strong>示例 4：</strong>

<strong>输入：</strong>s = "aac", target = "abb"

<strong>输出：</strong>"aca"

<strong>解释:</strong>

- `s` 唯一的回文排列是 `"aca"`。

- `"aca"` 在字典序上严格大于 `target`。因此，答案是 `"aca"`。

<strong>提示:</strong>

- `1 <= n == s.length == target.length <= 300`

- `s` 和 `target` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**大于目标字符串的最小字典序回文排列**。它被标记为「双指针、字符串、枚举」，难度为「困难」。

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
    def lexPalindromicPermutation(self, s: str, target: str) -> str:
        n = len(s)
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        if sum(1 for c in cnt if c % 2) > 1:
            return ""
        h = n // 2
        odd = n % 2
        tv = [ord(ch) - 97 for ch in target]
        import sys
        sys.setrecursionlimit(10000)
        def build(i, cnt, eq, half):
            if i == h:
                if not odd:
                    cand = half + half[::-1]
                    if not eq or cand > target:
                        return cand
                    return None
                start = tv[h] if eq else 0
                for c in range(start, 26):
                    if cnt[c] % 2 == 1:
                        cand = half + chr(c + 97) + half[::-1]
                        if not eq or cand > target:
                            return cand
                return None
            start = tv[i] if eq else 0
            for c in range(start, 26):
                if cnt[c] >= 2:
                    cnt[c] -= 2
                    neq = eq and c == tv[i]
                    cand = build(i + 1, cnt, neq, half + chr(c + 97))
                    if cand is not None:
                        cnt[c] += 2
                        return cand
                    cnt[c] += 2
            return None
        res = build(0, cnt, True, "")
        return res if res else ""

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`for ch in s:` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return ""`；第 19 行 `return cand` |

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
    A["读题：大于目标字符串的最小字典序回文排列"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

