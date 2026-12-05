---
title: "3111. 覆盖所有点的最少矩形数目"
problem_id: "3111"
slug: "minimum-rectangles-to-cover-points"
difficulty: "中等"
category: "排序与选择"
tags: ["贪心", "数组", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-rectangles-to-cover-points/"
generated: "2026-12-05"
---

# 3111. 覆盖所有点的最少矩形数目

> **难度**：中等　**主题**：贪心 · 数组 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-rectangles-to-cover-points/)

## 一、题意与约束

给你一个二维整数数组 `point` ，其中 `points[i] = [x<sub>i</sub>, y<sub>i</sub>]` 表示二维平面内的一个点。同时给你一个整数 `w` 。你需要用矩形 <strong>覆盖所有</strong> 点。

每个矩形的左下角在某个点 `(x<sub>1</sub>, 0)` 处，且右上角在某个点 `(x<sub>2</sub>, y<sub>2</sub>)` 处，其中 `x<sub>1</sub><= x<sub>2</sub>` 且 `y<sub>2</sub>>= 0` ，同时对于每个矩形都 <strong>必须</strong> 满足 `x<sub>2</sub>- x<sub>1</sub><= w` 。

如果一个点在矩形内或者在边上，我们说这个点被矩形覆盖了。

请你在确保每个点都 <strong>至少</strong> 被一个矩形覆盖的前提下，<strong>最少</strong> 需要多少个矩形。

<strong>注意：</strong>一个点可以被多个矩形覆盖。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/03/04/screenshot-from-2024-03-04-20-33-05.png)

<strong>输入：</strong>points = [[2,1],[1,0],[1,4],[1,8],[3,5],[4,6]], w = 1

<strong>输出：</strong>2

<strong>解释：</strong>

上图展示了一种可行的矩形放置方案：

- 一个矩形的左下角在 `(1, 0)` ，右上角在 `(2, 8)` 。

- 一个矩形的左下角在 `(3, 0)` ，右上角在 `(4, 8)` 。

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/03/04/screenshot-from-2024-03-04-18-59-12.png)

<strong>输入：</strong>points = [[0,0],[1,1],[2,2],[3,3],[4,4],[5,5],[6,6]], w = 2

<strong>输出：</strong>3

<strong>解释：</strong>

上图展示了一种可行的矩形放置方案：

- 一个矩形的左下角在 `(0, 0)` ，右上角在 `(2, 2)` 。

- 一个矩形的左下角在 `(3, 0)` ，右上角在 `(5, 5)` 。

- 一个矩形的左下角在 `(6, 0)` ，右上角在 `(6, 6)` 。

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/03/04/screenshot-from-2024-03-04-20-24-03.png)

<strong>输入：</strong>points = [[2,3],[1,2]], w = 0

<strong>输出：</strong>2

<strong>解释：</strong>

上图展示了一种可行的矩形放置方案：

- 一个矩形的左下角在 `(1, 0)` ，右上角在 `(1, 2)` 。

- 一个矩形的左下角在 `(2, 0)` ，右上角在 `(2, 3)` 。

<strong>提示：</strong>

- `1 <= points.length <= 10⁵`

- `points[i].length == 2`

- `0 <= x<sub>i</sub>== points[i][0] <= 10⁹`

- `0 <= y<sub>i</sub>== points[i][1] <= 10⁹`

- `0 <= w <= 10⁹`

- 所有点坐标 `(x<sub>i</sub>, y<sub>i</sub>)` 互不相同。

## 二、思考过程

先抓住题目的对象与目标：**覆盖所有点的最少矩形数目**。它被标记为「贪心、数组、排序」，难度为「中等」。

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
    def minRectanglesToCoverPoints(self, points: List[List[int]], w: int) -> int:
        xs = sorted({p[0] for p in points})
        ans = 0
        cur = -10 ** 30
        for x in xs:
            if x > cur:
                ans += 1
                cur = x + w
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`xs = sorted({p[0] for p in points})` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `return ans` |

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
    A["读题：覆盖所有点的最少矩形数目"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

