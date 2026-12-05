---
title: "4091. 统计神奇子字符串对 II"
problem_id: "4091"
slug: "count-magical-substring-pairs-ii"
difficulty: "困难"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/count-magical-substring-pairs-ii/"
generated: "2026-12-05"
---

# 4091. 统计神奇子字符串对 II

> **难度**：困难　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-magical-substring-pairs-ii/)

## 一、题意与约束

给你一个长度为 `n` 且仅由小写英文字母组成的字符串 `s`。

对于满足 `0 <= i <= j < k < n` 的每一个下标三元组 `(i, j, k)`，定义：

- `s1 = s[i..j]`

- `s2 = s[j + 1..k]`

如果 `s1` 中<strong>不同</strong>字符的数量<strong>等于</strong> `s2` 中<strong>不同</strong>字符的数量，则称这对<strong>子字符串</strong> `(s1, s2)` 是<strong>神奇</strong>的。

返回满足 `(s1, s2)` 是<strong>神奇</strong>对的<strong>三元组</strong> `(i, j, k)` 的数量。

<strong>子字符串</strong>是字符串中连续的<strong>非空</strong>字符序列。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "aba"

<strong>输出：</strong> 2

<strong>解释：</strong>

有 2 个有效的三元组：

| 编号 | (i, j, k) | s1 | s2 | distinct(s1) | distinct(s2) |
| --- | --- | --- | --- | --- | --- |
| 1 | (0, 0, 1) | "a" | "b" | 1 | 1 |
| 2 | (1, 1, 2) | "b" | "a" | 1 | 1 |

<strong>示例 2：</strong>

<strong>输入：</strong> s = "kkk"

<strong>输出：</strong> 4

<strong>解释：</strong>

有 4 个有效的三元组：

| 编号 | (i, j, k) | s1 | s2 | distinct(s1) | distinct(s2) |
| --- | --- | --- | --- | --- | --- |
| 1 | (0, 0, 1) | "k" | "k" | 1 | 1 |
| 2 | (0, 0, 2) | "k" | "kk" | 1 | 1 |
| 3 | (0, 1, 2) | "kk" | "k" | 1 | 1 |
| 4 | (1, 1, 2) | "k" | "k" | 1 | 1 |

<strong>示例 3：</strong>

<strong>输入：</strong> s = "abcac"

<strong>输出：</strong> 7

<strong>解释：</strong>

有 7 个有效的三元组：

| 编号 | (i, j, k) | s1 | s2 | distinct(s1) | distinct(s2) |
| --- | --- | --- | --- | --- | --- |
| 1 | (0, 0, 1) | "a" | "b" | 1 | 1 |
| 2 | (1, 1, 2) | "b" | "c" | 1 | 1 |
| 3 | (2, 2, 3) | "c" | "a" | 1 | 1 |
| 4 | (3, 3, 4) | "a" | "c" | 1 | 1 |
| 5 | (0, 1, 3) | "ab" | "ca" | 2 | 2 |
| 6 | (0, 1, 4) | "ab" | "cac" | 2 | 2 |
| 7 | (1, 2, 4) | "bc" | "ac" | 2 | 2 |

<strong>提示：</strong>

- `2 <= s.length <= 10⁵`

- `s` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**统计神奇子字符串对 II**。它被标记为「基础算法」，难度为「困难」。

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
    def countMagicalPairs(self, s: str) -> int:
        n = len(s)
        codes = [ord(ch) - 97 for ch in s]
        nextsame = [n] * n
        seen = [n] * 26
        for i in range(n - 1, -1, -1):
            c = codes[i]
            nextsame[i] = seen[c]
            seen[c] = i
        last = [-1] * 26
        nxt = [n] * 26
        for i in range(n):
            c = codes[i]
            if nxt[c] == n:
                nxt[c] = i
        total = 0
        for j in range(n - 1):
            c = codes[j]
            last[c] = j
            if nxt[c] == j:
                nxt[c] = nextsame[j]
            P = sorted((x for x in last if x >= 0), reverse=True)
            Q = sorted((x for x in nxt if x < n))
            lp = len(P)
            lq = len(Q)
            m = lp if lp < lq else lq
            for d in range(m):
                hi = P[d]
                lo = P[d + 1] if d + 1 < lp else -1
                qlo = Q[d]
                qhi = Q[d + 1] if d + 1 < lq else n
                total += (hi - lo) * (qhi - qlo)
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 5 行：`codes = [ord(ch) - 97 for ch in s]` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 35 行 `return total` |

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
    A["读题：统计神奇子字符串对 II"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

