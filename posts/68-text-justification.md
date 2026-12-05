---
title: "68. 文本左右对齐"
problem_id: "68"
slug: "text-justification"
difficulty: "困难"
category: "字符串"
tags: ["数组", "字符串", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/text-justification/"
generated: "2026-12-05"
---

# 68. 文本左右对齐

> **难度**：困难　**主题**：数组 · 字符串 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/text-justification/)

## 一、题意与约束

给定一个单词数组 `words` 和一个长度 `maxWidth` ，重新排版单词，使其成为每行恰好有 `maxWidth` 个字符，且左右两端对齐的文本。

你应该使用 “<strong>贪心算法</strong>” 来放置给定的单词；也就是说，尽可能多地往每行中放置单词。必要时可用空格 `' '` 填充，使得每行恰好有 <em>maxWidth</em> 个字符。

要求尽可能均匀分配单词间的空格数量。如果某一行单词间的空格不能均匀分配，则左侧放置的空格数要多于右侧的空格数。

文本的最后一行应为左对齐，且单词之间不插入<strong>额外的</strong>空格。

<strong>注意:</strong>

- 单词是指由非空格字符组成的字符序列。

- 每个单词的长度大于 0，小于等于 <em>maxWidth</em>。

- 输入单词数组 `words` 至少包含一个单词。

<strong>示例 1:</strong>

```
输入: words = ["This", "is", "an", "example", "of", "text", "justification."], maxWidth = 16
输出:
[
 "This is an",
 "example of text",
 "justification. "
]
```

<strong>示例 2:</strong>

```
输入:words = ["What","must","be","acknowledgment","shall","be"], maxWidth = 16
输出:
[
 "What must be",
 "acknowledgment ",
 "shall be "
]
解释: 注意最后一行的格式应为 "shall be " 而不是 "shall be",
 因为最后一行应为左对齐，而不是左右两端对齐。 
 第二行同样为左对齐，这是因为这行只包含一个单词。
```

<strong>示例 3:</strong>

```
输入:words = ["Science","is","what","we","understand","well","enough","to","explain","to","a","computer.","Art","is","everything","else","we","do"]，maxWidth = 20
输出:
[
 "Science is what we",
 "understand well",
 "enough to explain to",
 "a computer. Art is",
 "everything else we",
 "do "
]
```

<strong>提示:</strong>

- `1 <= words.length <= 300`

- `1 <= words[i].length <= 20`

- `words[i]` 由小写英文字母和符号组成

- `1 <= maxWidth <= 100`

- `words[i].length <= maxWidth`

## 二、思考过程

先抓住题目的对象与目标：**文本左右对齐**。它被标记为「数组、字符串、模拟」，难度为「困难」。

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
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        res = []
        line = []
        length = 0
        for w in words:
            if length + len(w) + len(line) > maxWidth:
                gaps = len(line) - 1
                if gaps == 0:
                    res.append(line[0].ljust(maxWidth))
                else:
                    spaces = maxWidth - length
                    base, extra = divmod(spaces, gaps)
                    parts = []
                    for i, word in enumerate(line[:-1]):
                        parts.append(word + ' ' * (base + (1 if i < extra else 0)))
                    parts.append(line[-1])
                    res.append(''.join(parts))
                line = []
                length = 0
            line.append(w)
            length += len(w)
        res.append(' '.join(line).ljust(maxWidth))
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`for w in words:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 24 行 `return res` |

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
    A["读题：文本左右对齐"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

