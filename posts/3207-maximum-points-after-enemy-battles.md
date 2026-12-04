---
title: "3207. 与敌人战斗后的最大分数"
problem_id: "3207"
slug: "maximum-points-after-enemy-battles"
difficulty: "中等"
category: "数组与序列"
tags: ["贪心", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-points-after-enemy-battles/"
generated: "2026-12-04"
---

# 3207. 与敌人战斗后的最大分数

> **难度**：中等　**主题**：贪心 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-points-after-enemy-battles/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的整数数组 `enemyEnergies` ，它表示一个下标从 <strong>0</strong> 开始的敌人能量数组。

同时给你一个整数 `currentEnergy` ，它表示你一开始拥有的能量值总量。

你一开始的分数为 `0` ，且一开始所有的敌人都未标记。

你可以通过以下操作 <strong>之一</strong> <strong>任意次</strong>（也可以 <strong>0</strong> 次）来得分：

- 选择一个 <strong>未标记</strong> 且满足 `currentEnergy >= enemyEnergies[i]` 的敌人 `i` 。在这个操作中：

- 你会获得 `1` 分。

- 你的能量值减少 `enemyEnergies[i]` ，也就是说 `currentEnergy = currentEnergy - enemyEnergies[i]` 。

- 如果你目前 <strong>至少</strong> 有 `1` 分，你可以选择一个 <strong>未标记</strong> 的敌人 `i` 。在这个操作中：

- 你的能量值增加 `enemyEnergies[i]` ，也就是说 `currentEnergy = currentEnergy + enemyEnergies[i]` 。

- 敌人 `i` <strong>被标记</strong> 。

请你返回通过以上操作，<strong>最多</strong> 可以获得多少分。

<strong>示例 1：</strong>

<strong>输入：</strong>enemyEnergies = [3,2,2], currentEnergy = 2

<strong>输出：</strong>3

<strong>解释：</strong>

通过以下操作可以得到最大得分 3 分：

- 对敌人 1 使用第一种操作：`points` 增加 1 ，`currentEnergy` 减少 2 。所以 `points = 1` 且 `currentEnergy = 0` 。

- 对敌人 0 使用第二种操作：`currentEnergy` 增加 3 ，敌人 0 被标记。所以 `points = 1` ，`currentEnergy = 3` ，被标记的敌人包括 `[0]` 。

- 对敌人 2 使用第一种操作：`points` 增加 1 ，`currentEnergy` 减少 2 。所以 `points = 2` 且 `currentEnergy = 1` ，被标记的敌人包括`[0]` 。

- 对敌人 2 使用第二种操作：`currentEnergy` 增加 2 ，敌人 2 被标记。所以 `points = 2` ，`currentEnergy = 3` 且被标记的敌人包括 `[0, 2]` 。

- 对敌人 1 使用第一种操作：`points` 增加 1 ，`currentEnergy` 减少 2 。所以 `points = 3` ，`currentEnergy = 1` ，被标记的敌人包括 `[0, 2]` 。

<strong>示例 2：</strong>

<strong>输入：</strong>enemyEnergies = [2], currentEnergy = 10

<strong>输出：</strong>5

<strong>解释：</strong>

通过对敌人 0 进行第一种操作 5 次，得到最大得分。

<strong>提示：</strong>

- `1 <= enemyEnergies.length <= 10⁵`

- `1 <= enemyEnergies[i] <= 10⁹`

- `0 <= currentEnergy <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**与敌人战斗后的最大分数**。它被标记为「贪心、数组」，难度为「中等」。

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
    def maximumPoints(self, enemyEnergies: List[int], currentEnergy: int) -> int:
        mn = min(enemyEnergies)
        if currentEnergy < mn:
            return 0
        return (currentEnergy + sum(enemyEnergies) - mn) // mn

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return 0`；第 9 行 `return (currentEnergy + sum(enemyEnergies) - mn) // mn` |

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
    A["读题：与敌人战斗后的最大分数"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

