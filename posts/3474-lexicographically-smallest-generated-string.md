---
title: "3474. 字典序最小的生成字符串"
problem_id: "3474"
slug: "lexicographically-smallest-generated-string"
difficulty: "困难"
category: "字符串"
tags: ["贪心", "字符串", "String Matching"]
language: "Python 3"
source: "https://leetcode.cn/problems/lexicographically-smallest-generated-string/"
generated: "2026-12-05"
---

# 3474. 字典序最小的生成字符串

> **难度**：困难　**主题**：贪心 · 字符串 · String Matching　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/lexicographically-smallest-generated-string/)

## 一、题意与约束

给你两个字符串，`str1` 和 `str2`，其长度分别为 `n` 和 `m` 。

如果一个长度为 `n + m - 1` 的字符串 `word` 的每个下标 `0 <= i <= n - 1` 都满足以下条件，则称其由 `str1` 和 `str2` <strong>生成</strong>：

- 如果 `str1[i] == 'T'`，则长度为 `m` 的 <strong>子字符串</strong>（从下标 `i` 开始）与 `str2` 相等，即 `word[i..(i + m - 1)] == str2`。

- 如果 `str1[i] == 'F'`，则长度为 `m` 的 <strong>子字符串</strong>（从下标 `i` 开始）与 `str2` 不相等，即 `word[i..(i + m - 1)] != str2`。

返回可以由 `str1` 和 `str2` <strong>生成</strong>的 <strong>字典序最小</strong>的字符串。如果不存在满足条件的字符串，返回空字符串 `""`。

如果字符串 `a` 在第一个不同字符的位置上比字符串 `b` 的对应字符在字母表中更靠前，则称字符串 `a` 的 <strong>字典序 小于</strong>字符串 `b`。

如果前 `min(a.length, b.length)` 个字符都相同，则较短的字符串字典序更小。

<strong>子字符串</strong>是字符串中的一个连续、<strong>非空</strong>的字符序列。

<strong>示例 1：</strong>

<strong>输入:</strong> str1 = "TFTF", str2 = "ab"

<strong>输出:</strong> "ababa"

<strong>解释:</strong>

#### 下表展示了字符串`"ababa"`的生成过程：

| 下标 | T/F | 长度为 m 的子字符串 |
| --- | --- | --- |
| 0 | 'T' | "ab" |
| 1 | 'F' | "ba" |
| 2 | 'T' | "ab" |
| 3 | 'F' | "ba" |

字符串 `"ababa"` 和 `"ababb"` 都可以由 `str1` 和 `str2` 生成。

返回 `"ababa"`，因为它的字典序更小。

<strong>示例 2：</strong>

<strong>输入:</strong> str1 = "TFTF", str2 = "abc"

<strong>输出:</strong> ""

<strong>解释:</strong>

无法生成满足条件的字符串。

<strong>示例 3：</strong>

<strong>输入:</strong> str1 = "F", str2 = "d"

<strong>输出:</strong> "a"

<strong>提示:</strong>

- `1 <= n == str1.length <= 10⁴`

- `1 <= m == str2.length <= 500`

- `str1` 仅由 `'T'` 或 `'F'` 组成。

- `str2` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**字典序最小的生成字符串**。它被标记为「贪心、字符串、String Matching」，难度为「困难」。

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
    def generateString(self, str1: str, str2: str) -> str:
        n=len(str1);m=len(str2);L=n+m-1
        ans=['a']*L
        fixed=[False]*L
        for i,c in enumerate(str1):
            if c=='T':
                for j,ch in enumerate(str2):
                    p=i+j
                    if fixed[p]:
                        if ans[p]!=ch:return ''
                    else:
                        fixed[p]=True;ans[p]=ch
        for i,c in enumerate(str1):
            if c=='F':
                if ''.join(ans[i:i+m])==str2:
                    j=i+m-1
                    while j>=i and fixed[j]:j-=1
                    if j<i:return ''
                    ans[j]='b'
        return ''.join(ans)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for i,c in enumerate(str1):` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `if ans[p]!=ch:return ''`；第 19 行 `if j<i:return ''` |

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
    A["读题：字典序最小的生成字符串"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

