---
title: "2299. 强密码检验器 II"
problem_id: "2299"
slug: "strong-password-checker-ii"
difficulty: "简单"
category: "字符串"
tags: ["字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/strong-password-checker-ii/"
generated: "2026-12-05"
---

# 2299. 强密码检验器 II

> **难度**：简单　**主题**：字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/strong-password-checker-ii/)

## 一、题意与约束

如果一个密码满足以下所有条件，我们称它是一个 <strong>强</strong> 密码：

- 它有至少 `8` 个字符。

- 至少包含 <strong>一个小写英文</strong> 字母。

- 至少包含 <strong>一个大写英文</strong> 字母。

- 至少包含 <strong>一个数字</strong> 。

- 至少包含 <strong>一个特殊字符</strong> 。特殊字符为：`"!@#$%^&*()-+"` 中的一个。

- 它 <strong>不</strong> 包含 `2` 个连续相同的字符（比方说 `"aab"` 不符合该条件，但是 `"aba"` 符合该条件）。

给你一个字符串 `password` ，如果它是一个 <strong>强</strong> 密码，返回 `true`，否则返回 `false` 。

<strong>示例 1：</strong>

```
输入：password = "IloveLe3tcode!"
输出：true
解释：密码满足所有的要求，所以我们返回 true 。
```

<strong>示例 2：</strong>

```
输入：password = "Me+You--IsMyDream"
输出：false
解释：密码不包含数字，且包含 2 个连续相同的字符。所以我们返回 false 。
```

<strong>示例 3：</strong>

```
输入：password = "1aB!"
输出：false
解释：密码不符合长度要求。所以我们返回 false 。
```

<strong>提示：</strong>

- `1 <= password.length <= 100`

- `password` 包含字母，数字和 `"!@#$%^&*()-+"` 这些特殊字符。

## 二、思考过程

先抓住题目的对象与目标：**强密码检验器 II**。它被标记为「字符串」，难度为「简单」。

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
    def strongPasswordCheckerII(self, password):
        if len(password)<8: return False
        lo=up=dg=sp=False
        special=set('!@#$%^&*()-+')
        for i,ch in enumerate(password):
            if i and ch==password[i-1]: return False
            if ch.islower(): lo=True
            elif ch.isupper(): up=True
            elif ch.isdigit(): dg=True
            elif ch in special: sp=True
        return lo and up and dg and sp
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 6 行：`for i,ch in enumerate(password):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 3 行 `if len(password)<8: return False`；第 7 行 `if i and ch==password[i-1]: return False` |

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
    A["读题：强密码检验器 II"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

