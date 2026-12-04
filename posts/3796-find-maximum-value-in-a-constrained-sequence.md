---
title: "3796. 找到带限制序列的最大值"
problem_id: "3796"
slug: "find-maximum-value-in-a-constrained-sequence"
difficulty: "中等"
category: "数组与序列"
tags: ["贪心", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-maximum-value-in-a-constrained-sequence/"
generated: "2026-12-04"
---

# 3796. 找到带限制序列的最大值

> **难度**：中等　**主题**：贪心 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-maximum-value-in-a-constrained-sequence/)

## 一、题意与约束

给你一个整数 `n`，一个二维整数数组 `restrictions`，以及一个长度为 `n - 1` 的整数数组 `diff`。你的任务是构造一个长度为 `n` 的序列，记为 `a[0], a[1], ..., a[n - 1]`，使其满足以下条件：

- `a[0]` 为 0。

- 序列中的所有元素都是 <strong>非负整数</strong>。

- 对于每个下标 `i` (`0 <= i <= n - 2`)，满足 `abs(a[i] - a[i + 1]) <= diff[i]`。

- 对于每个 `restrictions[i] = [idx, maxVal]`，序列中位置 `idx` 的值不得超过 `maxVal`（即 `a[idx] <= maxVal`）。

你的目标是在满足上述所有条件的情况下，构造一个合法的序列并 <strong>最大化</strong> 该序列中的 <strong>最大</strong> 值。

返回一个整数，表示最优序列中出现的 <strong>最大</strong> 值。

<strong>示例 1:</strong>

<strong>输入:</strong> n = 10, restrictions = [[3,1],[8,1]], diff = [2,2,3,1,4,5,1,1,2]

<strong>输出:</strong> 6

<strong>解释:</strong>

- 序列 `a = [0, 2, 4, 1, 2, 6, 2, 1, 1, 3]` 满足给定的限制条件（`a[3] <= 1` 且 `a[8] <= 1`）。

- 序列中的最大值为 6。

<strong>示例 2:</strong>

<strong>输入:</strong> n = 8, restrictions = [[3,2]], diff = [3,5,2,4,2,3,1]

<strong>输出:</strong> 12

<strong>解释:</strong>

- 序列 `a = [0, 3, 3, 2, 6, 8, 11, 12]` 满足给定的限制条件（`a[3] <= 2`）。

- 序列中的最大值为 12。

<strong>提示:</strong>

- `2 <= n <= 10⁵`

- `1 <= restrictions.length <= n - 1`

- `restrictions[i].length == 2`

- `restrictions[i] = [idx, maxVal]`

- `1 <= idx < n`

- `1 <= maxVal <= 10⁶`

- `diff.length == n - 1`

- `1 <= diff[i] <= 10`

- `restrictions[i][0]` 的值是唯一的。

## 二、思考过程

先抓住题目的对象与目标：**找到带限制序列的最大值**。它被标记为「贪心、数组」，难度为「中等」。

第一层思考：数组问题的第一抓手是下标与区间。先明确要维护的是前缀、后缀、窗口还是差分，再决定扫描方向。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数组与序列**。形式化建模如下：

数组 $a_0,\ldots,a_{n-1}$ 的前缀和定义为
$$S_i=\sum_{j<i}a_j,\qquad \sum_{j=l}^{r-1}a_j=S_r-S_l.$$
差分是其逆运算：区间加 $x$ 只需修改 $d_l+=x,\ d_r-=x$，最后前缀还原。

![数组与序列结构示意图](../assets/diagrams/array.svg)

*图：前缀和：区间和化为两个前缀之差。*

## 四、算法设计

1. 确定扫描方向
2. 维护前缀/差分/窗口
3. 逐元素更新
4. 输出区间结果

## 五、代码实现

```python3
from typing import List

class Solution:
    def findMaxVal(self, n: int, restrictions: List[List[int]], diff: List[int]) -> int:
        INF = 10**18
        b = [INF] * n
        b[0] = 0
        for idx, mv in restrictions:
            if mv < b[idx]:
                b[idx] = mv
        for i in range(1, n):
            if b[i - 1] + diff[i - 1] < b[i]:
                b[i] = b[i - 1] + diff[i - 1]
        for i in range(n - 2, -1, -1):
            if b[i + 1] + diff[i] < b[i]:
                b[i] = b[i + 1] + diff[i]
        return max(b)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`for idx, mv in restrictions:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return max(b)` |

代码的骨架是“维护 数组与序列 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀和归纳：$S_{i+1}=S_i+a_i$，故任意区间和可由两个前缀相减得到；差分与前缀互为逆运算。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空数组
- 单元素
- 下标越界与负数下标

## 十、算法地图

```mermaid
flowchart LR
    A["读题：找到带限制序列的最大值"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

