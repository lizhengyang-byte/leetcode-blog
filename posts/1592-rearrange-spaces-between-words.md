---
title: "1592. 重新排列单词间的空格"
problem_id: "1592"
slug: "rearrange-spaces-between-words"
difficulty: "简单"
category: "字符串"
tags: ["字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/rearrange-spaces-between-words/"
generated: "2026-12-05"
---

# 1592. 重新排列单词间的空格

> **难度**：简单　**主题**：字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/rearrange-spaces-between-words/)

## 一、题意与约束

给你一个字符串 `text` ，该字符串由若干被空格包围的单词组成。每个单词由一个或者多个小写英文字母组成，并且两个单词之间至少存在一个空格。题目测试用例保证 `text` <strong>至少包含一个单词</strong> 。

请你重新排列空格，使每对相邻单词之间的空格数目都 <strong>相等</strong> ，并尽可能 <strong>最大化</strong> 该数目。如果不能重新平均分配所有空格，请 <strong>将多余的空格放置在字符串末尾</strong> ，这也意味着返回的字符串应当与原 `text` 字符串的长度相等。

返回 <strong>重新排列空格后的字符串</strong> 。

<strong>示例 1：</strong>

```
输入：text = " this is a sentence "
输出："this is a sentence"
解释：总共有 9 个空格和 4 个单词。可以将 9 个空格平均分配到相邻单词之间，相邻单词间空格数为：9 / (4-1) = 3 个。
```

<strong>示例 2：</strong>

```
输入：text = " practice makes perfect"
输出："practice makes perfect "
解释：总共有 7 个空格和 3 个单词。7 / (3-1) = 3 个空格加上 1 个多余的空格。多余的空格需要放在字符串的末尾。
```

<strong>示例 3：</strong>

```
输入：text = "hello world"
输出："hello world"
```

<strong>示例 4：</strong>

```
输入：text = " walks udp package into bar a"
输出："walks udp package into bar a "
```

<strong>示例 5：</strong>

```
输入：text = "a"
输出："a"
```

<strong>提示：</strong>

- `1 <= text.length <= 100`

- `text` 由小写英文字母和 `' '` 组成

- `text` 中至少包含一个单词

## 二、思考过程

先抓住题目的对象与目标：**重新排列单词间的空格**。它被标记为「字符串」，难度为「简单」。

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
    def reorderSpaces(self, text: str) -> str:
        words = text.split()
        spaces = len(text) - sum(len(w) for w in words)
        if len(words) == 1:
            return words[0] + ' ' * spaces
        between = spaces // (len(words) - 1)
        extra = spaces % (len(words) - 1)
        return (' ' * between).join(words) + ' ' * extra
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 4 行：`spaces = len(text) - sum(len(w) for w in words)` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return words[0] + ' ' * spaces`；第 9 行 `return (' ' * between).join(words) + ' ' * extra` |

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
    A["读题：重新排列单词间的空格"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

