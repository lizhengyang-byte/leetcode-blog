---
title: "3700. 锯齿形数组的总数 II"
problem_id: "3700"
slug: "number-of-zigzag-arrays-ii"
difficulty: "困难"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-zigzag-arrays-ii/"
generated: "2026-12-05"
---

# 3700. 锯齿形数组的总数 II

> **难度**：困难　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-zigzag-arrays-ii/)

## 一、题意与约束

给你三个整数 `n`、`l` 和 `r`。

长度为 `n` 的锯齿形数组定义如下：

- 每个元素的取值范围为 `[l, r]`。

- 任意 <strong>两个</strong>相邻的元素都不相等。

- 任意 <strong>三个</strong>连续的元素不能构成一个 <strong>严格递增</strong>或 <strong>严格递减</strong>的序列。

返回满足条件的锯齿形数组的总数。

由于答案可能很大，请将结果对 `10⁹+ 7` 取余数。

<strong>序列</strong>被称为 <strong>严格递增</strong> 需要满足：当且仅当每个元素都严格大于它的前一个元素（如果存在）。

<strong>序列</strong>被称为 <strong>严格递减</strong> 需要满足，当且仅当每个元素都严格小于它的前一个元素（如果存在）。

<strong>示例 1：</strong>

<strong>输入：</strong>n = 3, l = 4, r = 5

<strong>输出：</strong>2

<strong>解释：</strong>

在取值范围 `[4, 5]` 内，长度为 `n = 3` 的锯齿形数组只有 2 种：

- `[4, 5, 4]`

- `[5, 4, 5]`

<strong>示例 2：</strong>

<strong>输入：</strong>n = 3, l = 1, r = 3

<strong>输出：</strong>10

<strong>解释：</strong>

在取值范围 `[1, 3]` 内，长度为 `n = 3` 的锯齿形数组共有 10 种：

- `[1, 2, 1]`, `[1, 3, 1]`, `[1, 3, 2]`

- `[2, 1, 2]`, `[2, 1, 3]`, `[2, 3, 1]`, `[2, 3, 2]`

- `[3, 1, 2]`, `[3, 1, 3]`, `[3, 2, 3]`

所有数组均符合锯齿形条件。

<strong>提示：</strong>

- `3 <= n <= 10⁹`

- `1 <= l < r <= 75`

## 二、思考过程

先抓住题目的对象与目标：**锯齿形数组的总数 II**。它被标记为「基础算法」，难度为「困难」。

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
MOD = 10**9 + 7

def _matmul(X, Y):
    k = len(X)
    Z = [[0] * k for _ in range(k)]
    for i in range(k):
        Xi = X[i]
        Zi = Z[i]
        for t in range(k):
            x = Xi[t]
            if x:
                Yt = Y[t]
                for j in range(k):
                    Zi[j] = (Zi[j] + x * Yt[j]) % MOD
    return Z

def _matpow(M, e):
    k = len(M)
    R = [[1 if i == j else 0 for j in range(k)] for i in range(k)]
    while e:
        if e & 1:
            R = _matmul(R, M)
        M = _matmul(M, M)
        e >>= 1
    return R

def _mv(M, v):
    k = len(M)
    return [sum(M[i][j] * v[j] for j in range(k)) % MOD for i in range(k)]

class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        k = r - l + 1
        P = [[1 if j < i else 0 for j in range(k)] for i in range(k)]
        S = [[1 if j > i else 0 for j in range(k)] for i in range(k)]
        A = _matmul(P, S)
        B = _matmul(S, P)
        ones = [1] * k
        if n % 2 == 1:
            m = (n - 1) // 2
            f = _mv(_matpow(A, m), ones)
            g = _mv(_matpow(B, m), ones)
        else:
            m = n // 2 - 1
            gp = _mv(_matpow(B, m), ones)
            fp = _mv(_matpow(A, m), ones)
            f = [sum(gp[:v]) % MOD for v in range(k)]
            g = [sum(fp[v + 1:]) % MOD for v in range(k)]
        return (sum(f) + sum(g)) % MOD

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 5 行：`Z = [[0] * k for _ in range(k)]` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 15 行 `return Z`；第 25 行 `return R` |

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
    A["读题：锯齿形数组的总数 II"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

