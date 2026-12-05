---
title: "3863. 将一个字符串排序的最小操作次数"
problem_id: "3863"
slug: "minimum-operations-to-sort-a-string"
difficulty: "中等"
category: "字符串"
tags: ["字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-sort-a-string/"
generated: "2026-12-05"
---

# 3863. 将一个字符串排序的最小操作次数

> **难度**：中等　**主题**：字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-sort-a-string/)

## 一、题意与约束

给你一个由小写英文字母组成的字符串 `s`。

在一次操作中，你可以选择 `s` 的任意 <strong>子字符串</strong>（但 <strong>不能</strong> 是整个字符串），并将其按 <strong>非降序字母顺序</strong> 进行 <strong>排序</strong>。

返回使 `s` 按 <strong>非降序</strong> 排列所需的 <strong>最小</strong> 操作次数。如果无法做到，则返回 -1。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "dog"

<strong>输出：</strong> 1

<strong>解释：</strong>

- 将子字符串 `"og"` 排序为 `"go"`。

- 现在，`s = "dgo"`，已按升序排列。因此，答案是 1。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "card"

<strong>输出：</strong> 2

<strong>解释：</strong>

- 将子字符串 `"car"` 排序为 `"acr"`，得到 `s = "acrd"`。

- 将子字符串 `"rd"` 排序为 `"dr"`，得到 `s = "acdr"`，已按升序排列。因此，答案是 2。

<strong>示例 3：</strong>

<strong>输入：</strong> s = "gf"

<strong>输出：</strong> -1

<strong>解释：</strong>

- 在给定提示下，无法对 `s` 进行排序。因此，答案是 -1。

<strong>提示：</strong>

- `1 <= s.length <= 10⁵`

- `s` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**将一个字符串排序的最小操作次数**。它被标记为「字符串」，难度为「中等」。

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
    def minOperations(self, s: str) -> int:
        t = ''.join(sorted(s))
        n = len(s)
        if s == t:
            return 0
        p = 0
        while p < n and s[p] == t[p]:
            p += 1
        q = n - 1
        while q >= 0 and s[q] == t[q]:
            q -= 1
        if p < q and not (p == 0 and q == n - 1):
            return 1
        if n == 2:
            return -1
        mx = max(s)
        mn = min(s)
        if s[0] == mx and s.count(mx) == 1 and s[-1] == mn and s.count(mn) == 1:
            return 3
        return 2

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 9 行：`while p < n and s[p] == t[p]:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return 0`；第 15 行 `return 1` |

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
    A["读题：将一个字符串排序的最小操作次数"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

