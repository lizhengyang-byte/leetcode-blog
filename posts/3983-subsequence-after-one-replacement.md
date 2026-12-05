---
title: "3983. 一次替换后的子序列"
problem_id: "3983"
slug: "subsequence-after-one-replacement"
difficulty: "中等"
category: "字符串"
tags: ["双指针", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/subsequence-after-one-replacement/"
generated: "2026-12-05"
---

# 3983. 一次替换后的子序列

> **难度**：中等　**主题**：双指针 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/subsequence-after-one-replacement/)

## 一、题意与约束

给你两个由小写英文字母组成的字符串 `s` 和 `t`。

你最多可以选择 `s` 中的一个下标，并将该下标处的字符<strong>替换</strong> 为任意小写英文字母。

如果可以使 `s` 成为 `t` 的一个<strong>子序列</strong>，则返回 `true`；否则返回 `false`。

<strong>子序列</strong> 是指通过删除另一个字符串中的某些字符或不删除任何字符，并且不改变剩余字符相对顺序后得到的字符串。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "cat", t = "chat"

<strong>输出：</strong> true

<strong>解释：</strong>

- 将 `s[1]` 从 `'a'` 替换为 `'h'`，得到字符串 `"cht"`。

- `"cht"` 是 `"chat"` 的子序列，因为可以按顺序匹配 `'c'`、`'h'` 和 `'t'`。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "plane", t = "apple"

<strong>输出：</strong> false

<strong>解释：</strong>

- 字符 `'p'`、`'l'` 和 `'e'` 可以在 `t` 中匹配，但其余字符无法在保持所需顺序的前提下匹配。

- 即使替换 `s` 中的任意一个字符，也无法使 `s` 成为 `t` 的子序列。

<strong>提示：</strong>

- `1 <= s.length, t.length <= 10⁵`

- `s` 和 `t` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**一次替换后的子序列**。它被标记为「双指针、字符串」，难度为「中等」。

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
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        pre = [0] * (m + 1)
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j == n:
                for h in range(i + 1, m + 1):
                    pre[h] = n + 1
                break
            pre[i + 1] = j + 1
            j += 1
        if pre[m] <= n:
            return True

        suf = [-1] * (m + 1)
        suf[m] = n
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j
            j -= 1

        for p in range(m):
            if pre[p] <= n and suf[p + 1] != -1 and suf[p + 1] > pre[p]:
                return True
        return False

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 6 行：`for i in range(m):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 16 行 `return True`；第 31 行 `return True` |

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
    A["读题：一次替换后的子序列"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

