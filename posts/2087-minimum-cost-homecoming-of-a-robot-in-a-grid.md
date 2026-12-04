---
title: "2087. 网格图中机器人回家的最小代价"
problem_id: "2087"
slug: "minimum-cost-homecoming-of-a-robot-in-a-grid"
difficulty: "中等"
category: "数组与序列"
tags: ["贪心", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-homecoming-of-a-robot-in-a-grid/"
generated: "2026-12-04"
---

# 2087. 网格图中机器人回家的最小代价

> **难度**：中等　**主题**：贪心 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-homecoming-of-a-robot-in-a-grid/)

## 一、题意与约束

给你一个 `m x n` 的网格图，其中 `(0, 0)` 是最左上角的格子，`(m - 1, n - 1)` 是最右下角的格子。给你一个整数数组 `startPos` ，`startPos = [start<sub>row</sub>, start<sub>col</sub>]` 表示 <strong>初始</strong> 有一个 <strong>机器人</strong> 在格子 `(start<sub>row</sub>, start<sub>col</sub>)` 处。同时给你一个整数数组 `homePos` ，`homePos = [home<sub>row</sub>, home<sub>col</sub>]` 表示机器人的 <strong>家</strong> 在格子 `(home<sub>row</sub>, home<sub>col</sub>)` 处。

机器人需要回家。每一步它可以往四个方向移动：<strong>上</strong>，<strong>下</strong>，<strong>左</strong>，<strong>右</strong>，同时机器人不能移出边界。每一步移动都有一定代价。再给你两个下标从 <strong>0</strong> 开始的整数数组：长度为 `m` 的数组 `rowCosts` 和长度为 `n` 的数组 `colCosts` 。

- 如果机器人往 <strong>上</strong> 或者往 <strong>下</strong> 移动到第 `r` <strong>行</strong> 的格子，那么代价为 `rowCosts[r]` 。

- 如果机器人往 <strong>左</strong> 或者往 <strong>右</strong> 移动到第 `c` <strong>列</strong> 的格子，那么代价为 `colCosts[c]` 。

请你返回机器人回家需要的 <strong>最小总代价</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/10/11/eg-1.png)

```
输入：startPos = [1, 0], homePos = [2, 3], rowCosts = [5, 4, 3], colCosts = [8, 2, 6, 7]
输出：18
解释：一个最优路径为：
从 (1, 0) 开始
-> 往下走到 (2, 0) 。代价为 rowCosts[2] = 3 。
-> 往右走到 (2, 1) 。代价为 colCosts[1] = 2 。
-> 往右走到 (2, 2) 。代价为 colCosts[2] = 6 。
-> 往右走到 (2, 3) 。代价为 colCosts[3] = 7 。
总代价为 3 + 2 + 6 + 7 = 18
```

<strong>示例 2：</strong>

```
输入：startPos = [0, 0], homePos = [0, 0], rowCosts = [5], colCosts = [26]
输出：0
解释：机器人已经在家了，所以不需要移动。总代价为 0 。
```

<strong>提示：</strong>

- `m == rowCosts.length`

- `n == colCosts.length`

- `1 <= m, n <= 10⁵`

- `0 <= rowCosts[r], colCosts[c] <= 10⁴`

- `startPos.length == 2`

- `homePos.length == 2`

- `0 <= start<sub>row</sub>, home<sub>row</sub>< m`

- `0 <= start<sub>col</sub>, home<sub>col</sub>< n`

## 二、思考过程

先抓住题目的对象与目标：**网格图中机器人回家的最小代价**。它被标记为「贪心、数组」，难度为「中等」。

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
class Solution:
    def minCost(self, startPos, homePos, rowCosts, colCosts):
        r1, c1 = startPos
        r2, c2 = homePos
        res = 0
        if r1 < r2: res += sum(rowCosts[r1 + 1:r2 + 1])
        elif r1 > r2: res += sum(rowCosts[r2:r1])
        if c1 < c2: res += sum(colCosts[c1 + 1:c2 + 1])
        elif c1 > c2: res += sum(colCosts[c2:c1])
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return res` |

代码的骨架是“维护 数组与序列 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀和归纳：$S_{i+1}=S_i+a_i$，故任意区间和可由两个前缀相减得到；差分与前缀互为逆运算。

## 八、复杂度分析

- **时间**：O(1) / O(n)，依输入规模而定
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空数组
- 单元素
- 下标越界与负数下标

## 十、算法地图

```mermaid
flowchart LR
    A["读题：网格图中机器人回家的最小代价"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

