---
title: "3219. 切蛋糕的最小总开销 II"
problem_id: "3219"
slug: "minimum-cost-for-cutting-cake-ii"
difficulty: "困难"
category: "排序与选择"
tags: ["贪心", "数组", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-for-cutting-cake-ii/"
generated: "2026-12-05"
---

# 3219. 切蛋糕的最小总开销 II

> **难度**：困难　**主题**：贪心 · 数组 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-for-cutting-cake-ii/)

## 一、题意与约束

有一个 `m x n` 大小的矩形蛋糕，需要切成 `1 x 1` 的小块。

给你整数 `m` ，`n` 和两个数组：

- `horizontalCut` 的大小为 `m - 1` ，其中 `horizontalCut[i]` 表示沿着水平线 `i` 切蛋糕的开销。

- `verticalCut` 的大小为 `n - 1` ，其中 `verticalCut[j]` 表示沿着垂直线 `j` 切蛋糕的开销。

一次操作中，你可以选择任意不是 `1 x 1` 大小的矩形蛋糕并执行以下操作之一：

- 沿着水平线 `i` 切开蛋糕，开销为 `horizontalCut[i]` 。

- 沿着垂直线 `j` 切开蛋糕，开销为 `verticalCut[j]` 。

每次操作后，这块蛋糕都被切成两个独立的小蛋糕。

每次操作的开销都为最开始对应切割线的开销，并且不会改变。

请你返回将蛋糕全部切成 `1 x 1` 的蛋糕块的 <strong>最小</strong> 总开销。

<strong>示例 1：</strong>

<strong>输入：</strong>m = 3, n = 2, horizontalCut = [1,3], verticalCut = [5]

<strong>输出：</strong>13

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/04/ezgifcom-animated-gif-maker-1.gif)

- 沿着垂直线 0 切开蛋糕，开销为 5 。

- 沿着水平线 0 切开 `3 x 1` 的蛋糕块，开销为 1 。

- 沿着水平线 0 切开 `3 x 1` 的蛋糕块，开销为 1 。

- 沿着水平线 1 切开 `2 x 1` 的蛋糕块，开销为 3 。

- 沿着水平线 1 切开 `2 x 1` 的蛋糕块，开销为 3 。

总开销为 `5 + 1 + 1 + 3 + 3 = 13` 。

<strong>示例 2：</strong>

<strong>输入：</strong>m = 2, n = 2, horizontalCut = [7], verticalCut = [4]

<strong>输出：</strong>15

<strong>解释：</strong>

- 沿着水平线 0 切开蛋糕，开销为 7 。

- 沿着垂直线 0 切开 `1 x 2` 的蛋糕块，开销为 4 。

- 沿着垂直线 0 切开 `1 x 2` 的蛋糕块，开销为 4 。

总开销为 `7 + 4 + 4 = 15` 。

<strong>提示：</strong>

- `1 <= m, n <= 10⁵`

- `horizontalCut.length == m - 1`

- `verticalCut.length == n - 1`

- `1 <= horizontalCut[i], verticalCut[i] <= 10³`

## 二、思考过程

先抓住题目的对象与目标：**切蛋糕的最小总开销 II**。它被标记为「贪心、数组、排序」，难度为「困难」。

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

class Solution:
    def minimumCost(self, m: int, n: int, horizontalCut: List[int], verticalCut: List[int]) -> int:
        h = sorted(horizontalCut, reverse=True)
        v = sorted(verticalCut, reverse=True)
        i = j = 0
        hp = vp = 1
        total = 0
        while i < len(h) or j < len(v):
            if j >= len(v) or (i < len(h) and h[i] >= v[j]):
                total += h[i] * vp
                hp += 1
                i += 1
            else:
                total += v[j] * hp
                vp += 1
                j += 1
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 9 行：`while i < len(h) or j < len(v):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 18 行 `return total` |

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
    A["读题：切蛋糕的最小总开销 II"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

