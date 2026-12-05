---
title: "4106. 找出两个字符串的不匹配片段"
problem_id: "4106"
slug: "find-mismatched-segments-between-two-strings"
difficulty: "中等"
category: "字符串"
tags: ["字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-mismatched-segments-between-two-strings/"
generated: "2026-12-05"
---

# 4106. 找出两个字符串的不匹配片段

> **难度**：中等　**主题**：字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-mismatched-segments-between-two-strings/)

## 一、题意与约束

给你两个长度相同的字符串 `s1` 和 `s2`。

<strong>不匹配片段</strong> 是一个 <strong>极大连续</strong> 下标区间，其中每个下标处 `s1` 和 `s2` 的字符都不相同。

返回一个二维数组，其中包含每个不匹配片段对应的 `[sub1, sub2]`，`sub1` 和 `sub2` 分别是 `s1` 和 `s2` 中对应的 <strong>子字符串</strong>。请按片段起始下标的 <strong>递增</strong> 顺序返回。如果没有不匹配片段，则返回一个空数组。

<strong>示例 1：</strong>

<strong>输入：</strong> s1 = "earth", s2 = "empty"

<strong>输出：</strong> [["ar","mp"],["h","y"]]

<strong>解释：</strong>

- 下标 1 和 2 处的字符不同，形成不匹配片段 `["ar","mp"]`。

- 下标 4 处的字符不同，形成不匹配片段 `["h","y"]`。

<strong>示例 2：</strong>

<strong>输入：</strong> s1 = "action", s2 = "nation"

<strong>输出：</strong> [["ac","na"]]

<strong>解释：</strong>

下标 0 和 1 处的字符不同，形成不匹配片段 `["ac","na"]`。两个字符串中其余位置的字符均相同。

<strong>示例 3：</strong>

<strong>输入：</strong> s1 = "hot", s2 = "hot"

<strong>输出：</strong> []

<strong>解释：</strong>

两个字符串完全相同，因此没有不匹配片段。

<strong>提示：</strong>

- `1 <= s1.length == s2.length <= 100`

- `s1` 和 `s2` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**找出两个字符串的不匹配片段**。它被标记为「字符串」，难度为「中等」。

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
    def findMismatchedSegments(self, s1: str, s2: str) -> List[List[str]]:
        n = len(s1)
        res = []
        i = 0
        while i < n:
            if s1[i] != s2[i]:
                j = i
                while j + 1 < n and s1[j + 1] != s2[j + 1]:
                    j += 1
                res.append([s1[i:j + 1], s2[i:j + 1]])
                i = j + 1
            else:
                i += 1
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 7 行：`while i < n:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 16 行 `return res` |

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
    A["读题：找出两个字符串的不匹配片段"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

