---
title: "1813. 句子相似性 III"
problem_id: "1813"
slug: "sentence-similarity-iii"
difficulty: "中等"
category: "字符串"
tags: ["数组", "双指针", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/sentence-similarity-iii/"
generated: "2026-12-05"
---

# 1813. 句子相似性 III

> **难度**：中等　**主题**：数组 · 双指针 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/sentence-similarity-iii/)

## 一、题意与约束

给定两个字符串 `sentence1` 和 `sentence2`，每个表示由一些单词组成的一个句子。句子是一系列由 <strong>单个</strong>空格分隔的 <strong>单词</strong>，且开头和结尾没有多余空格。每个单词都只包含大写和小写英文字母。

如果两个句子 `s1` 和 `s2` ，可以通过往其中一个句子插入一个任意的句子（可以是空句子）而得到另一个句子，那么我们称这两个句子是 <strong>相似的</strong> 。<strong>注意</strong>，插入的句子必须与现有单词用空白隔开。 

比方说，

- `s1 = "Hello Jane"` 与 `s2 = "Hello my name is Jane"`，我们可以往 `s1` 中 `"Hello"` 和 `"Jane"` 之间插入 `"my name is"` 得到 `s2` 。

- `s1 = "Frog cool"` 与 `s2 = "Frogs are cool"` 不是相似的，因为尽管往 `s1` 中插入 `"s are"`，它没有与 `"Frog"` 用空格隔开。

给你两个句子 `sentence1` 和 `sentence2` ，如果<em></em>`sentence1` 和<em></em>`sentence2` 是 <strong>相似</strong> 的，请你返回 `true` ，否则返回 `false` 。

<strong>示例 1：</strong>

<strong>输入：</strong>sentence1 = "My name is Haley", sentence2 = "My Haley"

<strong>输出：</strong>true

<strong>解释：</strong>可以往 `sentence2` 中 "My" 和 "Haley" 之间插入 "name is" ，得到 `sentence1` 。

<strong>示例 2：</strong>

<strong>输入：</strong>sentence1 = "of", sentence2 = "A lot of words"

<strong>输出：</strong>false

<strong>解释：</strong>没法往这两个句子中的一个句子只插入一个句子就得到另一个句子。

<strong>示例 3：</strong>

<strong>输入：</strong>sentence1 = "Eating right now", sentence2 = "Eating"

<strong>输出：</strong>true

<strong>解释：</strong>可以往 `sentence2` 的结尾插入 "right now" 得到 `sentence1` 。

<strong>提示：</strong>

- `1 <= sentence1.length, sentence2.length <= 100`

- `sentence1` 和 `sentence2` 都只包含大小写英文字母和空格。

- `sentence1` 和 `sentence2` 中的单词都只由单个空格隔开。

## 二、思考过程

先抓住题目的对象与目标：**句子相似性 III**。它被标记为「数组、双指针、字符串」，难度为「中等」。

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
    def areSentencesSimilar(self, sentence1, sentence2):
        a = sentence1.split()
        b = sentence2.split()
        if len(a) < len(b):
            a, b = b, a
        i = 0
        while i < len(b) and a[i] == b[i]:
            i += 1
        j = 0
        while j < len(b) - i and a[-1 - j] == b[-1 - j]:
            j += 1
        return i + j == len(b)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 8 行：`while i < len(b) and a[i] == b[i]:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `return i + j == len(b)` |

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
    A["读题：句子相似性 III"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

