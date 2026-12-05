---
title: "3106. 满足距离约束且字典序最小的字符串"
problem_id: "3106"
slug: "lexicographically-smallest-string-after-operations-with-constraint"
difficulty: "中等"
category: "字符串"
tags: ["贪心", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/lexicographically-smallest-string-after-operations-with-constraint/"
generated: "2026-12-05"
---

# 3106. 满足距离约束且字典序最小的字符串

> **难度**：中等　**主题**：贪心 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/lexicographically-smallest-string-after-operations-with-constraint/)

## 一、题意与约束

给你一个字符串 `s` 和一个整数 `k` 。

定义函数 `distance(s<sub>1</sub>, s<sub>2</sub>)` ，用于衡量两个长度为 `n` 的字符串 `s<sub>1</sub>` 和 `s<sub>2</sub>` 之间的距离，即：

- 字符 `'a'` 到 `'z'` 按 <strong>循环</strong>顺序排列，对于区间 `[0, n - 1]` 中的 `i` ，计算所有「 `s<sub>1</sub>[i]` 和 `s<sub>2</sub>[i]` 之间<strong>最小距离</strong>」的 <strong>和</strong>。

例如，`distance("ab", "cd") == 4` ，且 `distance("a", "z") == 1` 。

你可以对字符串 `s` 执行<strong>任意次</strong>操作。在每次操作中，可以将 `s` 中的一个字母 <strong>改变</strong>为<strong>任意</strong>其他小写英文字母。

返回一个字符串，表示在执行一些操作后你可以得到的 <strong>字典序最小</strong> 的字符串 `t` ，且满足 `distance(s, t) <= k` 。

<strong>示例 1：</strong>

```
输入：s = "zbbz", k = 3
输出："aaaz"
解释：在这个例子中，可以执行以下操作：
将 s[0] 改为 'a' ，s 变为 "abbz" 。
将 s[1] 改为 'a' ，s 变为 "aabz" 。
将 s[2] 改为 'a' ，s 变为 "aaaz" 。
"zbbz" 和 "aaaz" 之间的距离等于 k = 3 。
可以证明 "aaaz" 是在任意次操作后能够得到的字典序最小的字符串。
因此，答案是 "aaaz" 。
```

<strong>示例 2：</strong>

```
输入：s = "xaxcd", k = 4
输出："aawcd"
解释：在这个例子中，可以执行以下操作：
将 s[0] 改为 'a' ，s 变为 "aaxcd" 。
将 s[2] 改为 'w' ，s 变为 "aawcd" 。
"xaxcd" 和 "aawcd" 之间的距离等于 k = 4 。
可以证明 "aawcd" 是在任意次操作后能够得到的字典序最小的字符串。
因此，答案是 "aawcd" 。
```

<strong>示例 3：</strong>

```
输入：s = "lol", k = 0
输出："lol"
解释：在这个例子中，k = 0，更改任何字符都会使得距离大于 0 。
因此，答案是 "lol" 。
```

<strong>提示：</strong>

- `1 <= s.length <= 100`

- `0 <= k <= 2000`

- `s` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**满足距离约束且字典序最小的字符串**。它被标记为「贪心、字符串」，难度为「中等」。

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
    def getSmallestString(self, s: str, k: int) -> str:
        res = list(s)
        for i, ch in enumerate(res):
            if k == 0:
                break
            d = ord(ch) - 97
            dist = min(d, 26 - d)
            if k >= dist:
                res[i] = "a"
                k -= dist
            else:
                res[i] = chr(ord(ch) - k)
                k = 0
        return "".join(res)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 4 行：`for i, ch in enumerate(res):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 15 行 `return "".join(res)` |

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
    A["读题：满足距离约束且字典序最小的字符串"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

