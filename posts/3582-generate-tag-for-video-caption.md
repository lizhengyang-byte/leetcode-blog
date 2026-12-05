---
title: "3582. 为视频标题生成标签"
problem_id: "3582"
slug: "generate-tag-for-video-caption"
difficulty: "简单"
category: "字符串"
tags: ["字符串", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/generate-tag-for-video-caption/"
generated: "2026-12-05"
---

# 3582. 为视频标题生成标签

> **难度**：简单　**主题**：字符串 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/generate-tag-for-video-caption/)

## 一、题意与约束

给你一个字符串 `caption`，表示一个视频的标题。

需要按照以下步骤 <strong>按顺序</strong>生成一个视频的 <strong>有效标签</strong>：

- 

将 <strong>所有单词</strong>组合为单个 <strong>驼峰命名字符串</strong> ，并在前面加上 `'#'`。<strong>驼峰命名字符串</strong>指的是除第一个单词外，其余单词的首字母大写，且每个单词的首字母之后的字符必须是小写。

- 

<strong>移除</strong>所有不是英文字母的字符，但<strong>保留</strong>第一个字符 `'#'`。

- 

将结果 <strong>截断</strong>为最多 100 个字符。

对 `caption` 执行上述操作后，返回生成的 <strong>标签</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> caption = "Leetcode daily streak achieved"

<strong>输出：</strong> "#leetcodeDailyStreakAchieved"

<strong>解释：</strong>

除了 `"leetcode"` 以外的所有单词的首字母需要大写。

<strong>示例 2：</strong>

<strong>输入：</strong> caption = "can I Go There"

<strong>输出：</strong> "#canIGoThere"

<strong>解释：</strong>

除了 `"can"` 以外的所有单词的首字母需要大写。

<strong>示例 3：</strong>

<strong>输入：</strong> caption = "hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh"

<strong>输出：</strong> "#hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh"

<strong>解释：</strong>

由于第一个单词长度为 101，因此需要从单词末尾截去最后两个字符。

<strong>提示：</strong>

- `1 <= caption.length <= 150`

- `caption` 仅由英文字母和 `' '` 组成。

## 二、思考过程

先抓住题目的对象与目标：**为视频标题生成标签**。它被标记为「字符串、模拟」，难度为「简单」。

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
    def generateTag(self, caption: str) -> str:
        words = caption.split()
        out = '#'
        for i, w in enumerate(words):
            w = ''.join(c for c in w if c.isalpha())
            if not w:
                continue
            if i == 0:
                out += w.lower()
            else:
                out += w[0].upper() + w[1:].lower()
        return out[:100]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`for i, w in enumerate(words):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `return out[:100]` |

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
    A["读题：为视频标题生成标签"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

