---
title: "2452. 距离字典两次编辑以内的单词"
problem_id: "2452"
slug: "words-within-two-edits-of-dictionary"
difficulty: "中等"
category: "树与递归"
tags: ["字典树", "数组", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/words-within-two-edits-of-dictionary/"
generated: "2026-12-05"
---

# 2452. 距离字典两次编辑以内的单词

> **难度**：中等　**主题**：字典树 · 数组 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/words-within-two-edits-of-dictionary/)

## 一、题意与约束

给你两个字符串数组 `queries` 和 `dictionary` 。数组中所有单词都只包含小写英文字母，且长度都相同。

一次 <strong>编辑</strong> 中，你可以从 `queries` 中选择一个单词，将任意一个字母修改成任何其他字母。从 `queries` 中找到所有满足以下条件的字符串：<strong>不超过</strong> 两次编辑内，字符串与 `dictionary` 中某个字符串相同。

请你返回<em></em>`queries` 中的单词列表，这些单词距离 `dictionary` 中的单词 <strong>编辑次数</strong> 不超过 <strong>两次</strong> 。单词返回的顺序需要与 `queries` 中原本顺序相同。

<strong>示例 1：</strong>

```
输入：queries = ["word","note","ants","wood"], dictionary = ["wood","joke","moat"]
输出：["word","note","wood"]
解释：
- 将 "word" 中的 'r' 换成 'o' ，得到 dictionary 中的单词 "wood" 。
- 将 "note" 中的 'n' 换成 'j' 且将 't' 换成 'k' ，得到 "joke" 。
- "ants" 需要超过 2 次编辑才能得到 dictionary 中的单词。
- "wood" 不需要修改（0 次编辑），就得到 dictionary 中相同的单词。
所以我们返回 ["word","note","wood"] 。
```

<strong>示例 2：</strong>

```
输入：queries = ["yes"], dictionary = ["not"]
输出：[]
解释：
"yes" 需要超过 2 次编辑才能得到 "not" 。
所以我们返回空数组。
```

<strong>提示：</strong>

- `1 <= queries.length, dictionary.length <= 100`

- `n == queries[i].length == dictionary[j].length`

- `1 <= n <= 100`

- 所有 `queries[i]` 和 `dictionary[j]` 都只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**距离字典两次编辑以内的单词**。它被标记为「字典树、数组、字符串」，难度为「中等」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3
class Solution:
    def twoEditWords(self, queries, dictionary):
        res=[]
        for q in queries:
            for d in dictionary:
                if sum(a!=b for a,b in zip(q,d))<=2:
                    res.append(q); break
        return res
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 4 行：`for q in queries:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return res` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：距离字典两次编辑以内的单词"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

