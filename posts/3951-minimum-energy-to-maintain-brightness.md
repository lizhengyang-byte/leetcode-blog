---
title: "3951. 维持亮度的最小总能量"
problem_id: "3951"
slug: "minimum-energy-to-maintain-brightness"
difficulty: "中等"
category: "排序与选择"
tags: ["数组", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-energy-to-maintain-brightness/"
generated: "2026-12-04"
---

# 3951. 维持亮度的最小总能量

> **难度**：中等　**主题**：数组 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-energy-to-maintain-brightness/)

## 一、题意与约束

给你一个整数 `n`，表示有 `n` 个灯泡排成一排，下标从 0 到 `n - 1`。

同时给你一个整数 `brightness` 和一个二维整数数组 `intervals`，其中 `intervals[i] = [start<sub>i</sub>, end<sub>i</sub>]` 表示一个 <strong>闭</strong> 时间区间，在该时间区间内 <strong>必须</strong> 满足照明要求。

在每个时间单位，每个灯泡都可以独立地开启或关闭。开启的灯泡会 <strong>照亮</strong> 其自身的位置及其 <strong>相邻</strong> 的位置（如果存在）。

某个单位时间的 <strong>总照明度</strong> 是被 <strong>照亮</strong> 的位置数量。每个位置 <strong>至多</strong> 只计算 <strong>一次</strong>。

对于一个单位时间，如果它被 `intervals` 中 <strong>至少</strong> 一个时间区间覆盖，那么这个单位时间内 <strong>总照明度</strong> 必须 <strong>至少</strong> 为 `brightness`。如果一个单位时间没有被任何时间区间覆盖，那么所有灯泡可以保持关闭。一个单位时间内开启的一个灯泡消耗 1 单位的能量。

返回一个整数，表示所需的 <strong>最小</strong> 总能量。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 5, brightness = 5, intervals = [[6,12]]

<strong>输出：</strong> 14

<strong>解释：</strong>

- 开启位于位置 1 和 4 的灯泡。

- 当前序列状态：`0 1 0 0 1.`

- 全部 5 个位置都被照亮，因此达到了要求的亮度。

- 有效区间长度为 `12 - 6 + 1 = 7`，因此总能量为 `2 * 7 = 14`。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 2, brightness = 1, intervals = [[0,0],[2,2]]

<strong>输出：</strong> 2

<strong>解释：</strong>

- 在每个有效区间开启一个灯泡。

- 每个区间长度为 1，因此总有效时间为 `1 + 1 = 2`。

- 总能量为 `1 * 2 = 2`。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 4, brightness = 2, intervals = [[1,3],[2,4]]

<strong>输出：</strong> 4

<strong>解释：</strong>

- 开启一个灯泡。它可以照亮至少 2 个位置。

- 有效区间有重叠，因此总有效时间是 `[1,4]` 的长度，即 4。

- 总能量为 `1 * 4 = 4`。

<strong>提示：</strong>

- `1 <= n <= 10⁶`

- `1 <= brightness <= n`

- `1 <= intervals.length <= 10⁵`

- `intervals[i] == [start<sub>i</sub>, end<sub>i</sub>]`

- `0 <= start<sub>i</sub><= end<sub>i</sub><= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**维持亮度的最小总能量**。它被标记为「数组、排序」，难度为「中等」。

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
    def minEnergy(self, n: int, brightness: int, intervals: list[list[int]]) -> int:
        intervals.sort()
        total = 0; cs = ce = None
        for a, b in intervals:
            if cs is None:
                cs, ce = a, b
            elif a <= ce + 1:
                ce = max(ce, b)
            else:
                total += ce - cs + 1; cs, ce = a, b
        if cs is not None:
            total += ce - cs + 1
        bulbs = (brightness + 2) // 3
        return total * bulbs

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`for a, b in intervals:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return total * bulbs` |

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
    A["读题：维持亮度的最小总能量"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

