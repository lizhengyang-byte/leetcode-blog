---
title: "3143. 正方形中的最多点数"
problem_id: "3143"
slug: "maximum-points-inside-the-square"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "哈希表", "字符串", "二分查找", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-points-inside-the-square/"
generated: "2026-12-05"
---

# 3143. 正方形中的最多点数

> **难度**：中等　**主题**：数组 · 哈希表 · 字符串 · 二分查找 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-points-inside-the-square/)

## 一、题意与约束

给你一个二维数组 `points` 和一个字符串 `s` ，其中 `points[i]` 表示第 `i` 个点的坐标，`s[i]` 表示第 `i` 个点的 <strong>标签</strong> 。

如果一个正方形的中心在 `(0, 0)` ，所有边都平行于坐标轴，且正方形内 <strong>不</strong> 存在标签相同的两个点，那么我们称这个正方形是 <strong>合法</strong> 的。

请你返回 <strong>合法</strong> 正方形中可以包含的 <strong>最多</strong> 点数。

<strong>注意：</strong>

- 如果一个点位于正方形的边上或者在边以内，则认为该点位于正方形内。

- 正方形的边长可以为零。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/03/29/3708-tc1.png)

<strong>输入：</strong>points = [[2,2],[-1,-2],[-4,4],[-3,1],[3,-3]], s = "abdca"

<strong>输出：</strong>2

<strong>解释：</strong>

边长为 4 的正方形包含两个点 `points[0]` 和 `points[1]` 。

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/03/29/3708-tc2.png)

<strong>输入：</strong>points = [[1,1],[-2,-2],[-2,2]], s = "abb"

<strong>输出：</strong>1

<strong>解释：</strong>

边长为 2 的正方形包含 1 个点 `points[0]` 。

<strong>示例 3：</strong>

<strong>输入：</strong>points = [[1,1],[-1,-1],[2,-2]], s = "ccd"

<strong>输出：</strong>0

<strong>解释：</strong>

任何正方形都无法只包含 `points[0]` 和 `points[1]` 中的一个点，所以合法正方形中都不包含任何点。

<strong>提示：</strong>

- `1 <= s.length, points.length <= 10⁵`

- `points[i].length == 2`

- `-10⁹<= points[i][0], points[i][1] <= 10⁹`

- `s.length == points.length`

- `points` 中的点坐标互不相同。

- `s` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**正方形中的最多点数**。它被标记为「数组、哈希表、字符串、二分查找」，难度为「中等」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
from collections import defaultdict
from typing import List


class Solution:
    def maxPointsInsideSquare(self, points: List[List[int]], s: str) -> int:
        by = defaultdict(list)
        for (x, y), lab in zip(points, s):
            by[lab].append(max(abs(x), abs(y)))
        limit = 10 ** 30
        for rs in by.values():
            rs.sort()
            if len(rs) >= 2:
                limit = min(limit, rs[1])
        ans = 0
        for x, y in points:
            if max(abs(x), abs(y)) < limit:
                ans += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`for (x, y), lab in zip(points, s):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 19 行 `return ans` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：正方形中的最多点数"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

