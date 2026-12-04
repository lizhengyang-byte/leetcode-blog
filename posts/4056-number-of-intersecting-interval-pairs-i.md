---
title: "4056. 统计相交区间对 I"
problem_id: "4056"
slug: "number-of-intersecting-interval-pairs-i"
difficulty: "简单"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-intersecting-interval-pairs-i/"
generated: "2026-12-04"
---

# 4056. 统计相交区间对 I

> **难度**：简单　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-intersecting-interval-pairs-i/)

## 一、题意与约束

给你一个包含 `n` 个元素的二维整数数组 `intervals`，其中 `intervals[i] = [start<sub>i</sub>, end<sub>i</sub>]` 表示从 `start<sub>i</sub>` 到 `end<sub>i</sub>` 的<strong>闭区间</strong> 。

返回满足 `0 <= i < j < n`，且 `intervals[i]` 与 `intervals[j]` <strong>相交</strong> 的下标对 `(i, j)` 的数量。

如果两个区间至少有一个公共点，则称它们 <strong>相交</strong>。仅共享一个端点的情况也视为相交。

<strong>示例 1：</strong>

<strong>输入：</strong> intervals = [[1,2],[2,3],[3,4]]

<strong>输出：</strong> 2

<strong>解释：</strong>

共有 2 对相交区间：

- 区间 `[1, 2]` 和 `[2, 3]` 在点 2 处相交。

- 区间 `[2, 3]` 和 `[3, 4]` 在点 3 处相交。

<strong>示例 2：</strong>

<strong>输入：</strong> intervals = [[1,5],[2,4],[3,6]]

<strong>输出：</strong> 3

<strong>解释：</strong>

共有 3 对相交区间：

- `[1, 5]` 和 `[2, 4]` 的交集为 `[2, 4]`。

- `[1, 5]` 和 `[3, 6]` 的交集为 `[3, 5]`。

- `[2, 4]` 和 `[3, 6]` 的交集为 `[3, 4]`。

<strong>示例 3：</strong>

<strong>输入：</strong> intervals = [[1,2],[3,4],[5,6]]

<strong>输出：</strong> 0

<strong>解释：</strong>

不存在相交的区间对。因此，答案为 0。

<strong>提示：</strong>

- `2 <= intervals.length <= 100`

- `intervals[i] == [start<sub>i</sub>, end<sub>i</sub>]`

- `0 <= start<sub>i</sub><= end<sub>i</sub><= 100`

## 二、思考过程

先抓住题目的对象与目标：**统计相交区间对 I**。它被标记为「基础算法」，难度为「简单」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3
class Solution:
    def countIntersectingIntervals(self, intervals: list[list[int]]) -> int:
        n = len(intervals); ans = 0
        for i in range(n):
            for j in range(i + 1, n):
                if intervals[i][0] <= intervals[j][1] and intervals[j][0] <= intervals[i][1]:
                    ans += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`for i in range(n):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return ans` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n²) 或更高（存在嵌套扫描）
- **空间**：O(n) 或 O(n²)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：统计相交区间对 I"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

