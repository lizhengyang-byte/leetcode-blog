---
title: "3800. 使二进制字符串相等的最小成本"
problem_id: "3800"
slug: "minimum-cost-to-make-two-binary-strings-equal"
difficulty: "中等"
category: "字符串"
tags: ["贪心", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-to-make-two-binary-strings-equal/"
generated: "2026-12-05"
---

# 3800. 使二进制字符串相等的最小成本

> **难度**：中等　**主题**：贪心 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-to-make-two-binary-strings-equal/)

## 一、题意与约束

给你两个长度为 `n` 的二进制字符串 `s` 和 `t`，以及三个 <strong>正整数</strong> `flipCost`、`swapCost` 和 `crossCost`。

你可以对字符串 `s` 和 `t` 应用以下操作任意次（顺序不限）：

- 选择任意下标 `i`，翻转 `s[i]` 或 `t[i]`（将 `'0'` 变为 `'1'` 或将 `'1'` 变为 `'0'`）。此操作的成本为 `flipCost`。

- 选择两个 <strong>不同</strong> 下标 `i` 和 `j`，交换 `s[i]` 和 `s[j]` 或 `t[i]` 和 `t[j]`。此操作的成本为 `swapCost`。

- 选择一个下标 `i`，交换 `s[i]` 和 `t[i]`。此操作的成本为 `crossCost`。

返回使字符串 `s` 和 `t` 相等所需的 <strong>最小总成本</strong>。

<strong>示例 1：</strong>

<strong>输入:</strong> s = "01000", t = "10111", flipCost = 10, swapCost = 2, crossCost = 2

<strong>输出:</strong> 16

<strong>解释:</strong>

我们可以执行以下操作：

- 交换 `s[0]` 和 `s[1]`（`swapCost = 2`）。操作后，`s = "10000"`，`t = "10111"`。

- 交换 `s[2]` 和 `t[2]`（`crossCost = 2`）。操作后，`s = "10100"`，`t = "10011"`。

- 交换 `s[2]` 和 `s[3]`（`swapCost = 2`）。操作后，`s = "10010"`，`t = "10011"`。

- 翻转 `s[4]`（`flipCost = 10`）。操作后，`s = t = "10011"`。

总成本为 `2 + 2 + 2 + 10 = 16`。

<strong>示例 2：</strong>

<strong>输入:</strong> s = "001", t = "110", flipCost = 2, swapCost = 100, crossCost = 100

<strong>输出:</strong> 6

<strong>解释:</strong>

翻转 `s` 的所有位即可使两个字符串相等，总成本为 `3 * flipCost = 3 * 2 = 6`。

<strong>示例 3：</strong>

<strong>输入:</strong> s = "1010", t = "1010", flipCost = 5, swapCost = 5, crossCost = 5

<strong>输出:</strong> 0

<strong>解释:</strong>

字符串已经相等，因此不需要任何操作。

<strong>提示：</strong>

- `n == s.length == t.length`

- `1 <= n <= 10⁵`​​​​​​​

- `1 <= flipCost, swapCost, crossCost <= 10⁹`

- `s` 和 `t` 仅由字符 `'0'` 和 `'1'` 组成。

## 二、思考过程

先抓住题目的对象与目标：**使二进制字符串相等的最小成本**。它被标记为「贪心、字符串」，难度为「中等」。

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
    def minimumCost(self, s: str, t: str, flipCost: int, swapCost: int, crossCost: int) -> int:
        d = [0, 0]
        for a, b in zip(s, t):
            if a != b:
                d[int(a)] += 1
        mx = max(d)
        mn = min(d)
        ans = (d[0] + d[1]) * flipCost
        ans = min(ans, mn * swapCost + (mx - mn) * flipCost)
        avg = (mx + mn) // 2
        ans = min(ans, (avg - mn) * crossCost + avg * swapCost + (mx + mn - avg * 2) * flipCost)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 4 行：`for a, b in zip(s, t):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `return ans` |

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
    A["读题：使二进制字符串相等的最小成本"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

