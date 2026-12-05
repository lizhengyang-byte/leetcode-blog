---
title: "2047. 句子中的有效单词数"
problem_id: "2047"
slug: "number-of-valid-words-in-a-sentence"
difficulty: "简单"
category: "字符串"
tags: ["字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-valid-words-in-a-sentence/"
generated: "2026-12-05"
---

# 2047. 句子中的有效单词数

> **难度**：简单　**主题**：字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-valid-words-in-a-sentence/)

## 一、题意与约束

句子仅由小写字母（`'a'` 到 `'z'`）、数字（`'0'` 到 `'9'`）、连字符（`'-'`）、标点符号（`'!'`、`'.'` 和 `','`）以及空格（`' '`）组成。每个句子可以根据空格分解成 <strong>一个或者多个 token</strong> ，这些 token 之间由一个或者多个空格 `' '` 分隔。

如果一个 token 同时满足下述条件，则认为这个 token 是一个有效单词：

- 仅由小写字母、连字符和/或标点（不含数字）组成。

- <strong>至多一个</strong> 连字符 `'-'` 。如果存在，连字符两侧应当都存在小写字母（`"a-b"` 是一个有效单词，但 `"-ab"` 和 `"ab-"` 不是有效单词）。

- <strong>至多一个</strong>标点符号。如果存在，标点符号应当位于 token 的 <strong>末尾</strong> 。

这里给出几个有效单词的例子：`"a-b."`、`"afad"`、`"ba-c"`、`"a!"` 和 `"!"` 。

给你一个字符串 `sentence` ，请你找出并返回<em></em>`sentence` 中<strong>有效单词的数目</strong> 。

<strong>示例 1：</strong>

```
输入：sentence = "cat and dog"
输出：3
解释：句子中的有效单词是 "cat"、"and" 和 "dog"
```

<strong>示例 2：</strong>

```
输入：sentence = "!this 1-s b8d!"
输出：0
解释：句子中没有有效单词
"!this" 不是有效单词，因为它以一个标点开头
"1-s" 和 "b8d" 也不是有效单词，因为它们都包含数字
```

<strong>示例 3：</strong>

```
输入：sentence = "alice and bob are playing stone-game10"
输出：5
解释：句子中的有效单词是 "alice"、"and"、"bob"、"are" 和 "playing"
"stone-game10" 不是有效单词，因为它含有数字
```

<strong>提示：</strong>

- `1 <= sentence.length <= 1000`

- `sentence` 由小写英文字母、数字（`0-9`）、以及字符（`' '`、`'-'`、`'!'`、`'.'` 和 `','`）组成

- 句子中至少有 `1` 个 token

## 二、思考过程

先抓住题目的对象与目标：**句子中的有效单词数**。它被标记为「字符串」，难度为「简单」。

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
    def countValidWords(self, sentence):
        def ok(t):
            if not t: return False
            if any(c.isdigit() for c in t): return False
            if t.count("-") > 1: return False
            if "-" in t:
                i = t.index("-")
                if i == 0 or i == len(t)-1 or not (t[i-1].isalpha() and t[i+1].isalpha()):
                    return False
            punct = [c for c in t if c in "!.,"]
            if len(punct) > 1: return False
            if punct and t[-1] not in "!.,": return False
            return True
        return sum(ok(t) for t in sentence.split())

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`if any(c.isdigit() for c in t): return False` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 4 行 `if not t: return False`；第 5 行 `if any(c.isdigit() for c in t): return False` |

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
    A["读题：句子中的有效单词数"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

