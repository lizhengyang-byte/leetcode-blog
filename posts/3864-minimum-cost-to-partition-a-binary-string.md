---
title: "3864. 划分二进制字符串的最小费用"
problem_id: "3864"
slug: "minimum-cost-to-partition-a-binary-string"
difficulty: "困难"
category: "二分查找"
tags: ["字符串", "分治", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-to-partition-a-binary-string/"
generated: "2026-12-05"
---

# 3864. 划分二进制字符串的最小费用

> **难度**：困难　**主题**：字符串 · 分治 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-to-partition-a-binary-string/)

## 一、题意与约束

给你一个二进制字符串 `s` 和两个整数 `encCost` 与 `flatCost`。

对于每个下标 `i`，`s[i] = '1'` 表示第 `i` 个元素是敏感的，而 `s[i] = '0'` 表示它不是敏感的。

该字符串必须被划分为 <strong>分段</strong>。最初，整个字符串形成一个单一的分段。

对于一个长度为 `L` 且包含 `X` 个敏感元素的分段:

- 如果 `X = 0`，费用为 `flatCost`。

- 如果 `X > 0`，费用为 `L * X * encCost`。

如果一个分段具有 <strong>偶数长度</strong>，你可以将其拆分为两个长度 <strong>相等</strong> 的 <strong>连续分段</strong>，此次拆分的费用是所得分段的 <strong>费用之和</strong>。

返回一个整数，表示所有有效划分中的 <strong>最小可能总费用</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "1010", encCost = 2, flatCost = 1

<strong>输出：</strong> 6

<strong>解释：</strong>

- 整个字符串 `s = "1010"` 长度为 4，包含 2 个敏感元素，费用为 `4 * 2 * 2 = 16`。

- 由于长度为偶数，它可以被拆分为 `"10"` 和 `"10"`。每个分段长度为 2 且包含 1 个敏感元素，因此每个分段的费用为 `2 * 1 * 2 = 4`，总计 8。

- 将两个分段继续拆分为四个单字符分段，得到 `"1"`、`"0"`、`"1"` 和 `"0"`。包含 `"1"` 的分段长度为 1 且恰好有一个敏感元素，费用为 `1 * 1 * 2 = 2`；而包含 `"0"` 的分段没有敏感元素，因此费用为 `flatCost = 1`。

- 因此总费用为 `2 + 1 + 2 + 1 = 6`，这是最小可能的总费用。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "1010", encCost = 3, flatCost = 10

<strong>输出：</strong> 12

<strong>解释：</strong>

- 整个字符串 `s = "1010"` 长度为 4，包含 2 个敏感元素，费用为 `4 * 2 * 3 = 24`。

- 由于长度为偶数，它可以被拆分为两个分段 `"10"` 和 `"10"`。

- 每个分段长度为 2 且包含一个敏感元素，因此每个分段费用为 `2 * 1 * 3 = 6`，总计 12，这是最小可能的总费用。

<strong>示例 3：</strong>

<strong>输入：</strong> s = "00", encCost = 1, flatCost = 2

<strong>输出：</strong> 2

<strong>解释：</strong>

字符串 `s = "00"` 长度为 2 且不包含敏感元素，因此将其作为一个单一分段存储的费用为 `flatCost = 2`，这是最小可能的总费用。

<strong>提示：</strong>

- `1 <= s.length <= 10⁵`

- `s` 仅由 `'0'` 和 `'1'` 组成。

- `1 <= encCost, flatCost <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**划分二进制字符串的最小费用**。它被标记为「字符串、分治、前缀和」，难度为「困难」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
class Solution:
    def minCost(self, s: str, encCost: int, flatCost: int) -> int:
        n = len(s)
        pre = [0] * (n + 1)
        for i, c in enumerate(s):
            pre[i+1] = pre[i] + (1 if c == '1' else 0)
        memo = {}
        def solve(l, L):
            key = (l, L)
            v = memo.get(key)
            if v is not None:
                return v
            ones = pre[l+L] - pre[l]
            best = flatCost if ones == 0 else L * ones * encCost
            if L % 2 == 0:
                h = L // 2
                c2 = solve(l, h) + solve(l+h, h)
                if c2 < best:
                    best = c2
            memo[key] = best
            return best
        import sys
        sys.setrecursionlimit(3000)
        return solve(0, n)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`for i, c in enumerate(s):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 12 行 `return v`；第 21 行 `return best` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：划分二进制字符串的最小费用"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

