---
title: "3692. 众数频率字符"
problem_id: "3692"
slug: "majority-frequency-characters"
difficulty: "简单"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/majority-frequency-characters/"
generated: "2026-12-04"
---

# 3692. 众数频率字符

> **难度**：简单　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/majority-frequency-characters/)

## 一、题意与约束

给你一个由小写英文字母组成的字符串 `s`。

对于一个值 `k`，<strong>频率组</strong> 是在 `s` 中恰好出现 `k` 次的字符集合。

<strong>众数频率组</strong> 是包含 <strong>不同</strong>字符数量最多的频率组。

返回一个字符串，包含众数频率组中的所有字符，字符的顺序 <strong>不限</strong>。如果两个或多个频率组的大小并列最大，则选择其频率 `k` <strong>较大</strong>的那个组。

<strong>示例 1:</strong>

<strong>输入:</strong> s = "aaabbbccdddde"

<strong>输出:</strong> "ab"

<strong>解释:</strong>

| 频率 (k) | 组中不同字符 | 组大小 | 是否众数? |
| --- | --- | --- | --- |
| 4 | {d} | 1 | 否 |
| 3 | {a, b} | 2 | 是 |
| 2 | {c} | 1 | 否 |
| 1 | {e} | 1 | 否 |

字符 `'a'` 和 `'b'` 的频率相同，都为 3，它们在众数频率组中。

<strong>示例 2:</strong>

<strong>输入:</strong> s = "abcd"

<strong>输出:</strong> "abcd"

<strong>解释:</strong>

| 频率 (k) | 组中不同字符 | 组大小 | 是否众数? |
| --- | --- | --- | --- |
| 1 | {a, b, c, d} | 4 | 是 |

所有字符的频率都相同，都为 1，它们都在众数频率组中。

<strong>示例 3:</strong>

<strong>输入:</strong> s = "pfpfgi"

<strong>输出:</strong> "fp"

<strong>解释:</strong>

| 频率 (k) | 组中不同字符 | 组大小 | 是否众数? |
| --- | --- | --- | --- |
| 2 | {p, f} | 2 | 是 |
| 1 | {g, i} | 2 | 否 (组大小并列，选择频率更大的 k = 2) |

字符 `'p'` 和 `'f'` 的频率相同，都为 2，它们在众数频率组中。频率为 1 的组大小并列，但我们选择频率更高的组 2。

<strong>提示:</strong>

- `1 <= s.length <= 100`

- `s` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**众数频率字符**。它被标记为「基础算法」，难度为「简单」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3
class Solution:
    def majorityFrequencyGroup(self, s: str) -> str:
        from collections import Counter
        c = Counter(s)
        groups = {}
        for ch, f in c.items():
            groups.setdefault(f, []).append(ch)
        bestf = None
        bestsize = -1
        for f, chars in groups.items():
            sz = len(chars)
            if sz > bestsize or (sz == bestsize and f > bestf):
                bestf, bestsize = f, sz
        return ''.join(groups[bestf])

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`for ch, f in c.items():` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 14 行 `return ''.join(groups[bestf])` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：众数频率字符"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

