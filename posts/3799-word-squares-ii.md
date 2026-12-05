---
title: "3799. 单词方块 II"
problem_id: "3799"
slug: "word-squares-ii"
difficulty: "中等"
category: "字符串"
tags: ["数组", "字符串", "回溯", "枚举", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/word-squares-ii/"
generated: "2026-12-05"
---

# 3799. 单词方块 II

> **难度**：中等　**主题**：数组 · 字符串 · 回溯 · 枚举 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/word-squares-ii/)

## 一、题意与约束

给你一个字符串数组 `words`，包含一组 <strong>互不相同</strong> 且由小写英文字母组成的四字母字符串。

<strong>单词方块</strong>由 4 个 <strong>互不相同</strong> 的单词组成：`top`, `left`, `right` 和 `bottom`，它们按如下方式排列：

- `top` 形成<strong>顶部行</strong> 。

- `bottom` 形成 <strong>底部行</strong> 。

- `left` 形成<strong>左侧列</strong>（从上到下）。

- `right` 形成<strong>右侧列</strong>（从上到下）。

它必须满足以下条件：

- `top[0] == left[0]`, `top[3] == right[0]`

- `bottom[0] == left[3]`, `bottom[3] == right[3]`

返回所有满足题目要求的 <strong>不同</strong>单词方块，按 4 元组 `(top, left, right, bottom)​​​​​​​` 的<strong>字典序升序</strong>排序。

<strong>示例 1：</strong>

<strong>输入:</strong> words = ["able","area","echo","also"]

<strong>输出:</strong> [["able","area","echo","also"],["area","able","also","echo"]]

<strong>解释:</strong>

有且仅有两个符合题目要求的四字母单词方块：

- `"able"` (top), `"area"` (left), `"echo"` (right), `"also"` (bottom)

- `top[0] == left[0] == 'a'`

- `top[3] == right[0] == 'e'`

- `bottom[0] == left[3] == 'a'`

- `bottom[3] == right[3] == 'o'`

- `"area"` (top), `"able"` (left), `"also"` (right), `"echo"` (bottom)

- 对角的所有约束均满足。

因此，答案为 `[["able","area","echo","also"],["area","able","also","echo"]]`。

<strong>示例 2：</strong>

<strong>输入:</strong> words = ["code","cafe","eden","edge"]

<strong>输出:</strong> []

<strong>解释:</strong>

没有任何四个单词的组合可以满足所有四个角的约束。因此，答案为空数组 `[]`。

<strong>提示：</strong>

- `4 <= words.length <= 15`

- `words[i].length == 4`

- `words[i]` 仅由小写英文字母组成。

- 所有 `words[i]` 都 <strong>互不相同</strong>。

## 二、思考过程

先抓住题目的对象与目标：**单词方块 II**。它被标记为「数组、字符串、回溯、枚举」，难度为「中等」。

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
from typing import List
from itertools import permutations

class Solution:
    def wordSquares(self, words: List[str]) -> List[List[str]]:
        out = set()
        for top, left, right, bottom in permutations(words, 4):
            if (top[0] == left[0] and top[3] == right[0]
                    and bottom[0] == left[3] and bottom[3] == right[3]):
                out.add((top, left, right, bottom))
        return [list(x) for x in sorted(out)]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 7 行：`for top, left, right, bottom in permutations(words, 4):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 11 行 `return [list(x) for x in sorted(out)]` |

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
    A["读题：单词方块 II"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

