---
title: "3975. 筛选忙碌区间"
problem_id: "3975"
slug: "filter-occupied-intervals"
difficulty: "中等"
category: "排序与选择"
tags: ["数组", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/filter-occupied-intervals/"
generated: "2026-12-04"
---

# 3975. 筛选忙碌区间

> **难度**：中等　**主题**：数组 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/filter-occupied-intervals/)

## 一、题意与约束

给你一个二维整数数组 `occupiedIntervals`，其中 `occupiedIntervals[i] = [start<sub>i</sub>, end<sub>i</sub>]` 表示你处于忙碌状态的一个时间区间。每个区间从 `start<sub>i</sub>` <strong>开始</strong>，到 `end<sub>i</sub>` <strong>结束</strong>，并且 <strong>包含</strong>两个端点。这些区间可能会 <strong>重叠</strong>。

此外，另给你两个整数 `freeStart` 和 `freeEnd`，它们定义了一个你空闲的时间区间。该空闲区间从 `freeStart` 开始，到 `freeEnd` 结束，并且 <strong>包含</strong>两个端点。

你的任务是先将所有重叠或相接的忙碌区间 <strong>合并</strong> ，然后从合并后的忙碌区间中<strong>移除</strong> 空闲区间内的 <strong>所有</strong>整数点。

如果第二个区间正好从第一个区间结束后的下一个位置开始，则称这两个区间相接。例如，`[1, 1]` 和 `[2, 2]` 相接，应合并为 `[1, 2]`。

返回按 <strong>升序</strong>排列的<strong>剩余</strong> 忙碌区间。返回的区间必须<strong>互不重叠</strong> ，并且区间数量应尽可能 <strong>最少</strong>。如果没有剩余的忙碌整数点，则返回<strong>空列表</strong> 。

<strong>示例 1：</strong>

<strong>输入：</strong> occupiedIntervals = [[2,6],[4,8],[10,10],[10,12],[14,16]], freeStart = 7, freeEnd = 11

<strong>输出：</strong> [[2,6],[12,12],[14,16]]

<strong>解释：</strong>

- 合并后，忙碌区间为 `[2, 8]`、`[10, 12]` 和 `[14, 16]`。

- 排除空闲区间 `[7, 11]` 后，得到 `[2, 6]`、`[12, 12]` 和 `[14, 16]`。

<strong>示例 2：</strong>

<strong>输入：</strong> occupiedIntervals = [[1,5],[2,3]], freeStart = 3, freeEnd = 8

<strong>输出：</strong> [[1,2]]

<strong>解释：</strong>

- 合并后，忙碌区间为 `[1, 5]`。

- 排除空闲区间 `[3, 8]` 后，得到 `[1, 2]`。

<strong>提示：</strong>

- `1 <= occupiedIntervals.length <= 5 * 10⁴`

- `occupiedIntervals[i].length == 2`

- `1 <= start<sub>i</sub><= end<sub>i</sub><= 10⁹`

- `1 <= freeStart <= freeEnd <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**筛选忙碌区间**。它被标记为「数组、排序」，难度为「中等」。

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
    def filterOccupiedIntervals(self, occupiedIntervals: List[List[int]], freeStart: int, freeEnd: int) -> List[List[int]]:
        occupiedIntervals.sort()
        merged = []
        for l, r in occupiedIntervals:
            if merged and l <= merged[-1][1] + 1:
                merged[-1][1] = max(merged[-1][1], r)
            else:
                merged.append([l, r])
        res = []
        for l, r in merged:
            if r < freeStart or l > freeEnd:
                res.append([l, r]); continue
            if l < freeStart: res.append([l, freeStart - 1])
            if r > freeEnd: res.append([freeEnd + 1, r])
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 7 行：`for l, r in occupiedIntervals:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 18 行 `return res` |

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
    A["读题：筛选忙碌区间"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

