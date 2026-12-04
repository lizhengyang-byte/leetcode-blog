---
title: "4001. 聚合两个时间序列"
problem_id: "4001"
slug: "aggregate-two-time-series"
difficulty: "中等"
category: "数组与序列"
tags: ["数组", "双指针"]
language: "Python 3"
source: "https://leetcode.cn/problems/aggregate-two-time-series/"
generated: "2026-12-04"
---

# 4001. 聚合两个时间序列

> **难度**：中等　**主题**：数组 · 双指针　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/aggregate-two-time-series/)

## 一、题意与约束

给你两个二维整数数组 `series1` 和 `series2`。

两个序列中的每个元素都表示为 `[timestamp, value]`，其中：

- `timestamp` 是表示时间的整数。

- `value` 是表示该时间点对应值的整数。

每个数组都按照 `timestamp` 的<strong>严格递增</strong>顺序排列。

若某个序列中某个时间戳 <strong>缺失</strong> ，且该序列中存在更晚的时间戳，则将该缺失时间戳的值设为下一个更晚时间戳对应的值。否则，该时间点的值视为 0。

<strong>聚合序列</strong>通过以下方式构造：对于两个序列中出现过的每个时间戳，将两个序列在该时间戳对应的值相加。

返回聚合后的序列，格式为二维整数数组 `[timestamp, summedValue]`，并按照 `timestamp` <strong>严格递增</strong>排序。

如果一个数组中的每个元素都严格大于前一个元素，则称该数组为 <strong>严格递增</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> series1 = [[1,3],[4,1]], series2 = [[2,2],[5,2]]

<strong>输出：</strong> [[1,5],[2,3],[4,3],[5,2]]

<strong>解释：</strong>

| 时间戳 | series1 | series2 | summedValue |
| --- | --- | --- | --- |
| 1 | 3 | 2 | 5 |
| 2 | 1 | 2 | 3 |
| 4 | 1 | 2 | 3 |
| 5 | 0 | 2 | 2 |

因此，聚合后的序列为 `[[1, 5], [2, 3], [4, 3], [5, 2]]`。

<strong>示例 2：</strong>

<strong>输入：</strong> series1 = [[1,5],[3,1]], series2 = [[2,2]]

<strong>输出：</strong> [[1,7],[2,3],[3,1]]

<strong>解释：</strong>

| 时间戳 | series1 | series2 | summedValue |
| --- | --- | --- | --- |
| 1 | 5 | 2 | 7 |
| 2 | 1 | 2 | 3 |
| 3 | 1 | 0 | 1 |

因此，聚合后的序列为 `[[1, 7], [2, 3], [3, 1]]`。

<strong>示例 3：</strong>

<strong>输入：</strong> series1 = [[1,5]], series2 = [[1000000000,2]]

<strong>输出：</strong> [[1,7],[1000000000,2]]

<strong>解释：</strong>

在时间戳 1 处，`series2` 中下一个可用时间戳是 1000000000，其值为 2。在时间戳 1000000000 处，`series1` 中不存在更晚的时间戳，因此其值为 0。最终结果只包含至少出现在两个序列之一中的时间戳。

<strong>提示：</strong>

- `1 <= series1.length, series2.length <= 10⁵`

- `series1[i].length == series2[i].length == 2`

- `1 <= series1[i][0], series2[i][0] <= 10⁹`

- `1 <= series1[i][1], series2[i][1] <= 10⁹`

- 每个序列都按照 `timestamp` 严格递增排序。

## 二、思考过程

先抓住题目的对象与目标：**聚合两个时间序列**。它被标记为「数组、双指针」，难度为「中等」。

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
import bisect

class Solution:
    def aggregateTimeSeries(self, series1: list[list[int]], series2: list[list[int]]) -> list[list[int]]:
        ts = sorted({t for a in (series1, series2) for t, _ in a})
        def val(series, t):
            i = bisect.bisect_left(series, [t, -1])
            return series[i][1] if i < len(series) else 0
        return [[t, val(series1, t) + val(series2, t)] for t in ts]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`ts = sorted({t for a in (series1, series2) for t, _ in a})` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return series[i][1] if i < len(series) else 0`；第 9 行 `return [[t, val(series1, t) + val(series2, t)] for t in ts]` |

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
    A["读题：聚合两个时间序列"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

