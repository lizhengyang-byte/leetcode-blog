---
title: "1744. 你能在你最喜欢的那天吃到你最喜欢的糖果吗？"
problem_id: "1744"
slug: "can-you-eat-your-favorite-candy-on-your-favorite-day"
difficulty: "中等"
category: "数组与序列"
tags: ["数组", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/can-you-eat-your-favorite-candy-on-your-favorite-day/"
generated: "2026-12-05"
---

# 1744. 你能在你最喜欢的那天吃到你最喜欢的糖果吗？

> **难度**：中等　**主题**：数组 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/can-you-eat-your-favorite-candy-on-your-favorite-day/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的正整数数组 `candiesCount` ，其中 `candiesCount[i]` 表示你拥有的第 `i` 类糖果的数目。同时给你一个二维数组 `queries` ，其中 `queries[i] = [favoriteType<sub>i</sub>, favoriteDay<sub>i</sub>, dailyCap<sub>i</sub>]` 。

你按照如下规则进行一场游戏：

- 你从第 `0`<strong></strong>天开始吃糖果。

- 你在吃完 <strong>所有</strong> 第 `i - 1` 类糖果之前，<strong>不能</strong> 吃任何一颗第 `i` 类糖果。

- 在吃完所有糖果之前，你必须每天 <strong>至少</strong> 吃 <strong>一颗</strong> 糖果。

请你构建一个布尔型数组 `answer` ，用以给出 `queries` 中每一项的对应答案。此数组满足：

- `answer.length == queries.length` 。`answer[i]` 是 `queries[i]` 的答案。

- `answer[i]` 为 `true` 的条件是：在每天吃 <strong>不超过</strong> `dailyCap<sub>i</sub>`<sub></sub>颗糖果的前提下，你可以在第 `favoriteDay<sub>i</sub>` 天吃到第 `favoriteType<sub>i</sub>` 类糖果；否则 `answer[i]` 为 `false` 。

注意，只要满足上面 3 条规则中的第二条规则，你就可以在同一天吃不同类型的糖果。

请你返回得到的数组<em></em>`answer` 。

<strong>示例 1：</strong>

```
输入：candiesCount = [7,4,5,3,8], queries = [[0,2,2],[4,2,4],[2,13,1000000000]]
输出：[true,false,true]
提示：
1- 在第 0 天吃 2 颗糖果(类型 0），第 1 天吃 2 颗糖果（类型 0），第 2 天你可以吃到类型 0 的糖果。
2- 每天你最多吃 4 颗糖果。即使第 0 天吃 4 颗糖果（类型 0），第 1 天吃 4 颗糖果（类型 0 和类型 1），你也没办法在第 2 天吃到类型 4 的糖果。换言之，你没法在每天吃 4 颗糖果的限制下在第 2 天吃到第 4 类糖果。
3- 如果你每天吃 1 颗糖果，你可以在第 13 天吃到类型 2 的糖果。
```

<strong>示例 2：</strong>

```
输入：candiesCount = [5,2,6,4,1], queries = [[3,1,2],[4,10,3],[3,10,100],[4,100,30],[1,3,1]]
输出：[false,true,true,false,false]
```

<strong>提示：</strong>

- `1 <= candiesCount.length <= 10⁵`

- `1 <= candiesCount[i] <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `queries[i].length == 3`

- `0 <= favoriteType<sub>i</sub>< candiesCount.length`

- `0 <= favoriteDay<sub>i</sub><= 10⁹`

- `1 <= dailyCap<sub>i</sub><= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**你能在你最喜欢的那天吃到你最喜欢的糖果吗？**。它被标记为「数组、前缀和」，难度为「中等」。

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
    def canEat(self, candiesCount, queries):
        n = len(candiesCount)
        pre = [0] * (n + 1)
        for i, v in enumerate(candiesCount):
            pre[i + 1] = pre[i] + v
        res = []
        for t, day, cap in queries:
            res.append(pre[t + 1] > day and pre[t] < (day + 1) * cap)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`for i, v in enumerate(candiesCount):` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 10 行 `return res` |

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
    A["读题：你能在你最喜欢的那天吃到你最喜欢的糖果吗？"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

