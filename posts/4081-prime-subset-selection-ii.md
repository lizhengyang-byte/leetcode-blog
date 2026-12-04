---
title: "4081. 选择质数子集 II"
problem_id: "4081"
slug: "prime-subset-selection-ii"
difficulty: "困难"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/prime-subset-selection-ii/"
generated: "2026-12-04"
---

# 4081. 选择质数子集 II

> **难度**：困难　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/prime-subset-selection-ii/)

## 一、题意与约束

给你两个整数 `n` 和 `s`。

考虑所有小于等于 `n` 的<strong>质数</strong>。从这些质数中选择一个 <strong>子集</strong>，并满足以下条件：

- 每个质数 <strong>最多只能选择一次</strong>。

- 在所选质数的<strong>总和</strong> 不超过 `s` 的前提下，使总和 <strong>尽可能大</strong>。

- 在总和达到<strong>最大值</strong> 的所有子集中，选择包含质数数量 <strong>最少</strong>的子集。

- 如果仍有多个子集满足条件，则将各子集中的元素按递增顺序排列，并选择 <strong>字典序最小</strong>的数组。

返回一个包含所选质数的整数数组，并按<strong>递增</strong>顺序排列。如果不存在合法的 <strong>非空</strong> 子集，则返回空数组。

<strong>质数</strong>是大于 1 且只有 1 和它本身两个因数的自然数。

<strong>子集</strong>是从一个集合中选择零个或多个不同元素得到的集合。

如果数组 `a` 和数组 `b` 在第一个不同的位置上，`a` 中的元素更小，则称 `a` 的 <strong>字典序更小</strong>。如果在较短数组的长度范围内所有元素都相同，则较短的数组字典序更小。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 7, s = 20

<strong>输出：</strong> [2, 3, 5, 7]

<strong>解释：</strong>

- 小于等于 `n = 7` 的质数为 2、3、5 和 7。

- 这些质数的总和为 `2 + 3 + 5 + 7 = 17`，小于等于 `s = 20`。

- 因此，答案为 `[2, 3, 5, 7]`。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 15, s = 18

<strong>输出：</strong> [5,13]

<strong>解释：</strong>

- 小于等于 15 的质数为 2、3、5、7、11 和 13。

- 总和为 18 的子集包括 `[5, 13]`、`[7, 11]`、`[2, 3, 13]` 和 `[2, 5, 11]`。由于该总和恰好等于 `s`，因此 18 是可能达到的最大总和。

- 在这些子集中，`[5, 13]` 和 `[7, 11]` 包含的质数最少，均为两个。

- 在这两个子集中，`[5, 13]` 的字典序更小，因为它的第一个元素 5 小于 7。因此，答案为 `[5, 13]`。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 5, s = 1

<strong>输出：</strong> []

<strong>解释：</strong>

- 最小的质数是 2，大于 `s = 1`。

- 因此，无法选择任何质数，答案为空数组。

<strong>提示：</strong>

- `1 <= n <= 1000`

- `1 <= s <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**选择质数子集 II**。它被标记为「基础算法」，难度为「困难」。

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
    def maxPrimeSubset(self, n: int, s: int) -> list[int]:
        if s < 2 or n < 2:
            return []
        isp = [True] * (n + 1)
        isp[0] = isp[1] = False
        for i in range(2, int(n ** 0.5) + 1):
            if isp[i]:
                for j in range(i * i, n + 1, i):
                    isp[j] = False
        ps = [p for p in range(2, n + 1) if isp[p] and p <= s]
        if not ps:
            return []
        m = len(ps)
        cmax = 0
        tot = 0
        for p in ps:
            if tot + p <= s:
                tot += p
                cmax += 1
            else:
                break
        mask = (1 << (s + 1)) - 1
        dp = [None] * (m + 1)
        dp[m] = [0] * (cmax + 1)
        dp[m][0] = 1
        for i in range(m - 1, -1, -1):
            nxt = dp[i + 1]
            row = [0] * (cmax + 1)
            row[0] = 1
            p = ps[i]
            for c in range(1, cmax + 1):
                v = nxt[c]
                if nxt[c - 1]:
                    v |= (nxt[c - 1] << p) & mask
                row[c] = v
            dp[i] = row
        S = -1
        C = 0
        for c in range(1, cmax + 1):
            bits = dp[0][c]
            if bits:
                hi = bits.bit_length() - 1
                if hi > S:
                    S = hi
                    C = c
        if S < 0:
            return []
        for c in range(1, cmax + 1):
            if (dp[0][c] >> S) & 1:
                C = c
                break
        T = S
        c = C
        out = []
        for i in range(m):
            if c == 0:
                break
            p = ps[i]
            if p <= T and ((dp[i + 1][c - 1] >> (T - p)) & 1):
                out.append(p)
                T -= p
                c -= 1
        return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 8 行：`for i in range(2, int(n ** 0.5) + 1):` |
| 分支 | 13 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 5 行 `return []`；第 14 行 `return []` |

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
    A["读题：选择质数子集 II"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

