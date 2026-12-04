---
title: "3301. 高度互不相同的最大塔高和"
problem_id: "3301"
slug: "maximize-the-total-height-of-unique-towers"
difficulty: "中等"
category: "排序与选择"
tags: ["贪心", "数组", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-the-total-height-of-unique-towers/"
generated: "2026-12-04"
---

# 3301. 高度互不相同的最大塔高和

> **难度**：中等　**主题**：贪心 · 数组 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-the-total-height-of-unique-towers/)

## 一、题意与约束

给你一个数组 `maximumHeight` ，其中 `maximumHeight[i]` 表示第 `i` 座塔可以达到的 <strong>最大</strong> 高度。

你的任务是给每一座塔分别设置一个高度，使得：

- 第 `i` 座塔的高度是一个正整数，且不超过 `maximumHeight[i]` 。

- 所有塔的高度互不相同。

请你返回设置完所有塔的高度后，可以达到的 <strong>最大</strong> 总高度。如果没有合法的设置，返回 `-1` 。

<strong>示例 1：</strong>

<strong>输入：</strong>maximumHeight = [2,3,4,3]

<strong>输出：</strong>10

<strong>解释：</strong>

我们可以将塔的高度设置为：`[1, 2, 4, 3]` 。

<strong>示例 2：</strong>

<strong>输入：</strong>maximumHeight = [15,10]

<strong>输出：</strong>25

<strong>解释：</strong>

我们可以将塔的高度设置为：`[15, 10]` 。

<strong>示例 3：</strong>

<strong>输入：</strong>maximumHeight = [2,2,1]

<strong>输出：</strong>-1

<strong>解释：</strong>

无法设置塔的高度为正整数且高度互不相同。

<strong>提示：</strong>

- `1 <= maximumHeight.length <= 10⁵`

- `1 <= maximumHeight[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**高度互不相同的最大塔高和**。它被标记为「贪心、数组、排序」，难度为「中等」。

第一层思考：排序把无序集合变成可利用的单调结构；很多“第 k 小/相邻差/区间合并”问题在排序后只需一次线性扫描。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **排序与选择**。形式化建模如下：

排序建立全序关系 $\preceq$，使任意相邻元素满足 $a_i\preceq a_{i+1}$。比较排序的决策树下界为
$$T(n)\ge \log_2(n!)=\Theta(n\log n).$$
排序后，第 $k$ 小、相邻差与区间合并都可在线性扫描中解决。

![排序与选择结构示意图](../assets/diagrams/sort.svg)

*图：排序把无序集合变成单调序列。*

## 四、算法设计

1. 确定排序键
2. 排序或维护前 k
3. 线性扫描统计
4. 输出结果

## 五、代码实现

```python3
from typing import List

class Solution:
    def maximumTotalSum(self, maximumHeight: List[int]) -> int:
        h = sorted(maximumHeight, reverse=True)
        cur = 10 ** 18
        s = 0
        for x in h:
            a = min(x, cur - 1)
            if a < 1:
                return -1
            s += a
            cur = a
        return s

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 8 行：`for x in h:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return -1`；第 14 行 `return s` |

代码的骨架是“维护 排序与选择 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

比较排序的每次交换消除一个逆序；排序后全序成立。基于比较的决策树下界由 $n!$ 种可能排列推出。

## 八、复杂度分析

- **时间**：O(n log n)（比较排序）或 O(n + k)（计数排序）
- **空间**：O(n) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 比较器是否满足全序
- 相同键的稳定性
- 第 k 小从 0 还是 1 开始

## 十、算法地图

```mermaid
flowchart LR
    A["读题：高度互不相同的最大塔高和"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

