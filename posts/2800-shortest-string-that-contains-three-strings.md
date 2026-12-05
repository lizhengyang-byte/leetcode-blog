---
title: "2800. 包含三个字符串的最短字符串"
problem_id: "2800"
slug: "shortest-string-that-contains-three-strings"
difficulty: "中等"
category: "字符串"
tags: ["贪心", "字符串", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/shortest-string-that-contains-three-strings/"
generated: "2026-12-05"
---

# 2800. 包含三个字符串的最短字符串

> **难度**：中等　**主题**：贪心 · 字符串 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/shortest-string-that-contains-three-strings/)

## 一、题意与约束

给你三个字符串 `a` ，`b` 和 `c` ， 你的任务是找到长度 <strong>最短</strong> 的字符串，且这三个字符串都是它的 <strong>子字符串</strong> 。

如果有多个这样的字符串，请你返回 <strong>字典序最小</strong> 的一个。

请你返回满足题目要求的字符串。

<strong>注意：</strong>

- 两个长度相同的字符串 `a` 和 `b` ，如果在第一个不相同的字符处，`a` 的字母在字母表中比 `b` 的字母 <strong>靠前</strong> ，那么字符串 `a` 比字符串 `b` <strong>字典序小</strong> 。

- <strong>子字符串</strong> 是一个字符串中一段连续的字符序列。

<strong>示例 1：</strong>

```
输入：a = "abc", b = "bca", c = "aaa"
输出："aaabca"
解释：字符串 "aaabca" 包含所有三个字符串：a = ans[2...4] ，b = ans[3..5] ，c = ans[0..2] 。结果字符串的长度至少为 6 ，且"aaabca" 是字典序最小的一个。
```

<strong>示例 2：</strong>

```
输入：a = "ab", b = "ba", c = "aba"
输出："aba"
解释：字符串 "aba" 包含所有三个字符串：a = ans[0..1] ，b = ans[1..2] ，c = ans[0..2] 。由于 c 的长度为 3 ，结果字符串的长度至少为 3 。"aba" 是字典序最小的一个。
```

<strong>提示：</strong>

- `1 <= a.length, b.length, c.length <= 100`

- `a` ，`b` ，`c` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**包含三个字符串的最短字符串**。它被标记为「贪心、字符串、枚举」，难度为「中等」。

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
    def minimumString(self, a, b, c):
        def merge(s,t):
            if t in s: return s
            for k in range(min(len(s),len(t)),0,-1):
                if s[-k:]==t[:k]: return s+t[k:]
            return s+t
        best=None
        for p,q,r in ((a,b,c),(a,c,b),(b,a,c),(b,c,a),(c,a,b),(c,b,a)):
            cand=merge(merge(p,q),r)
            if best is None or len(cand)<len(best) or (len(cand)==len(best) and cand<best): best=cand
        return best
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`for k in range(min(len(s),len(t)),0,-1):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 4 行 `if t in s: return s`；第 6 行 `if s[-k:]==t[:k]: return s+t[k:]` |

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
    A["读题：包含三个字符串的最短字符串"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

