---
title: "3756. 连接非零数字并乘以其数字和 II"
problem_id: "3756"
slug: "concatenate-non-zero-digits-and-multiply-by-sum-ii"
difficulty: "中等"
category: "字符串"
tags: ["数学", "字符串", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/concatenate-non-zero-digits-and-multiply-by-sum-ii/"
generated: "2026-12-05"
---

# 3756. 连接非零数字并乘以其数字和 II

> **难度**：中等　**主题**：数学 · 字符串 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/concatenate-non-zero-digits-and-multiply-by-sum-ii/)

## 一、题意与约束

给你一个长度为 `m` 的字符串 `s`，其中仅包含数字。另给你一个二维整数数组 `queries`，其中 `queries[i] = [l<sub>i</sub>, r<sub>i</sub>]`。

对于每个 `queries[i]`，提取 <strong>子串</strong> `s[l<sub>i</sub>..r<sub>i</sub>]`，然后执行以下操作：

- 将子串中所有 <strong>非零数字</strong>按照原始顺序连接起来，形成一个新的整数 `x`。如果没有非零数字，则 `x = 0`。

- 令 `sum` 为 `x` 中所有数字的 <strong>数字和</strong>。答案为 `x * sum`。

返回一个整数数组 `answer`，其中 `answer[i]` 是第 `i` 个查询的答案。

由于答案可能非常大，请返回其对 `10⁹+ 7` 取余数的结果。

<strong>子串</strong>是字符串中的一个连续、<strong>非空</strong>字符序列。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "10203004", queries = [[0,7],[1,3],[4,6]]

<strong>输出：</strong> [12340, 4, 9]

<strong>解释：</strong>

- `s[0..7] = "10203004"`

- `x = 1234`

- `sum = 1 + 2 + 3 + 4 = 10`

- 因此，答案是 `1234 * 10 = 12340`。

- `s[1..3] = "020"`

- `x = 2`

- `sum = 2`

- 因此，答案是 `2 * 2 = 4`。

- `s[4..6] = "300"`

- `x = 3`

- `sum = 3`

- 因此，答案是 `3 * 3 = 9`。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "1000", queries = [[0,3],[1,1]]

<strong>输出：</strong> [1, 0]

<strong>解释：</strong>

- `s[0..3] = "1000"`

- `x = 1`

- `sum = 1`

- 因此，答案是 `1 * 1 = 1`。

- `s[1..1] = "0"`

- `x = 0`

- `sum = 0`

- 因此，答案是 `0 * 0 = 0`。

<strong>示例 3：</strong>

<strong>输入：</strong> s = "9876543210", queries = [[0,9]]

<strong>输出：</strong> [444444137]

<strong>解释：</strong>

- `s[0..9] = "9876543210"`

- `x = 987654321`

- `sum = 9 + 8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = 45`

- 因此，答案是 `987654321 * 45 = 44444444445`。

- 返回结果为 `44444444445 mod (10⁹+ 7) = 444444137`。

<strong>提示：</strong>

- `1 <= m == s.length <= 10⁵`

- `s` 仅由数字组成。

- `1 <= queries.length <= 10⁵`

- `queries[i] = [l<sub>i</sub>, r<sub>i</sub>]`

- `0 <= l<sub>i</sub><= r<sub>i</sub>< m`

## 二、思考过程

先抓住题目的对象与目标：**连接非零数字并乘以其数字和 II**。它被标记为「数学、字符串、前缀和」，难度为「中等」。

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

MOD = 10**9 + 7

class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:
        m = len(s)
        pv = [0] * (m + 1)
        pc = [0] * (m + 1)
        ps = [0] * (m + 1)
        for i, ch in enumerate(s):
            d = int(ch)
            pv[i + 1] = pv[i] if d == 0 else (pv[i] * 10 + d) % MOD
            pc[i + 1] = pc[i] + (1 if d != 0 else 0)
            ps[i + 1] = ps[i] + d
        p10 = [1] * (m + 1)
        for i in range(1, m + 1):
            p10[i] = p10[i - 1] * 10 % MOD
        out = []
        for l, r in queries:
            c = pc[r + 1] - pc[l]
            x = (pv[r + 1] - pv[l] * p10[c]) % MOD
            out.append(x * (ps[r + 1] - ps[l]) % MOD)
        return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 11 行：`for i, ch in enumerate(s):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 24 行 `return out` |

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
    A["读题：连接非零数字并乘以其数字和 II"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

