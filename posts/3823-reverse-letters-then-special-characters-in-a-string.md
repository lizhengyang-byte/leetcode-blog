---
title: "3823. 反转一个字符串里的字母后反转特殊字符"
problem_id: "3823"
slug: "reverse-letters-then-special-characters-in-a-string"
difficulty: "简单"
category: "字符串"
tags: ["双指针", "字符串", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/reverse-letters-then-special-characters-in-a-string/"
generated: "2026-12-05"
---

# 3823. 反转一个字符串里的字母后反转特殊字符

> **难度**：简单　**主题**：双指针 · 字符串 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/reverse-letters-then-special-characters-in-a-string/)

## 一、题意与约束

给你一个由小写英文字母和特殊字符组成的字符串 `s`。

你的任务是 <strong>按顺序</strong> 执行以下操作：

- <strong>反转</strong><strong>小写字母</strong>，并将它们放回原来字母所占据的位置。

- <strong>反转</strong><strong>特殊字符</strong>，并将它们放回原来特殊字符所占据的位置。

返回执行反转操作后的结果字符串。

<strong>示例 1：</strong>

<strong>输入：</strong> s = ")ebc#da@f("

<strong>输出：</strong> "(fad@cb#e)"

<strong>解释：</strong>

- 字符串中的字母为 `['e', 'b', 'c', 'd', 'a', 'f']`：

- 反转它们得到 `['f', 'a', 'd', 'c', 'b', 'e']`

- `s` 变为 `")fad#cb@e("`

- 字符串中的特殊字符为 `[')', '#', '@', '(']`：

- 反转它们得到 `['(', '@', '#', ')']`

- `s` 变为 `"(fad@cb#e)"`

<strong>示例 2：</strong>

<strong>输入：</strong> s = "z"

<strong>输出：</strong> "z"

<strong>解释：</strong>

字符串仅包含一个字母，反转它不会改变字符串。没有特殊字符。

<strong>示例 3：</strong>

<strong>输入：</strong> s = "!@#$%^&*()"

<strong>输出：</strong> ")(*&^%$#@!"

<strong>解释：</strong>

字符串不包含字母。字符串全部由特殊字符组成，因此反转特殊字符即反转整个字符串。

<strong>提示：</strong>

- `1 <= s.length <= 100`

- `s` 仅由小写英文字母和 `"!@#$%^&*()"` 中的特殊字符组成。

## 二、思考过程

先抓住题目的对象与目标：**反转一个字符串里的字母后反转特殊字符**。它被标记为「双指针、字符串、模拟」，难度为「简单」。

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
    def reverseByType(self, s: str) -> str:
        letters = [c for c in s if c.islower()][::-1]
        specs = [c for c in s if not c.islower()][::-1]
        li = si = 0
        out = []
        for c in s:
            if c.islower():
                out.append(letters[li]); li += 1
            else:
                out.append(specs[si]); si += 1
        return "".join(out)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 3 行：`letters = [c for c in s if c.islower()][::-1]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return "".join(out)` |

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
    A["读题：反转一个字符串里的字母后反转特殊字符"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

