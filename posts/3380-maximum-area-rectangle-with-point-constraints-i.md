---
title: "3380. 用点构造面积最大的矩形 I"
problem_id: "3380"
slug: "maximum-area-rectangle-with-point-constraints-i"
difficulty: "中等"
category: "树与递归"
tags: ["树状数组", "线段树", "几何", "数组", "数学", "枚举", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-area-rectangle-with-point-constraints-i/"
generated: "2026-12-04"
---

# 3380. 用点构造面积最大的矩形 I

> **难度**：中等　**主题**：树状数组 · 线段树 · 几何 · 数组 · 数学 · 枚举 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-area-rectangle-with-point-constraints-i/)

## 一、题意与约束

给你一个数组 `points`，其中 `points[i] = [x<sub>i</sub>, y<sub>i</sub>]` 表示无限平面上一点的坐标。

你的任务是找出满足以下条件的矩形可能的 <strong>最大</strong>面积：

- 矩形的四个顶点必须是数组中的 <strong>四个</strong>点。

- 矩形的内部或边界上 <strong>不能</strong>包含任何其他点。

- 矩形的边与坐标轴 <strong>平行</strong>。

返回可以获得的 <strong>最大面积</strong>，如果无法形成这样的矩形，则返回 -1。

<strong>示例 1：</strong>

<strong>输入：</strong> points = [[1,1],[1,3],[3,1],[3,3]]

<strong>输出：</strong>4

<strong>解释：</strong>

<strong>

![Example 1 diagram](https://assets.leetcode.com/uploads/2026/02/23/3380_ex0.png)

</strong>

我们可以用这 4 个点作为顶点构成一个矩形，并且矩形内部或边界上没有其他点。因此，最大面积为 4 。

<strong>示例 2：</strong>

<strong>输入：</strong> points = [[1,1],[1,3],[3,1],[3,3],[2,2]]

<strong>输出：</strong>-1

<strong>解释：</strong>

<strong>

![Example 2 diagram](https://assets.leetcode.com/uploads/2026/02/23/3380_ex1.png)

</strong>

唯一一组可能构成矩形的点为 `[1,1], [1,3], [3,1]` 和 `[3,3]`，但点 `[2,2]` 总是位于矩形内部。因此，返回 -1 。

<strong>示例 3：</strong>

<strong>输入：</strong> points = [[1,1],[1,3],[3,1],[3,3],[1,2],[3,2]]

<strong>输出：</strong>2

<strong>解释：</strong>

<strong>

![Example 3 diagram](https://assets.leetcode.com/uploads/2026/02/23/3380_ex2.png)

</strong>

点 `[1,3], [1,2], [3,2], [3,3]` 可以构成面积最大的矩形，面积为 2。此外，点 `[1,1], [1,2], [3,1], [3,2]` 也可以构成一个符合题目要求的矩形，面积相同。

<strong>提示：</strong>

- `1 <= points.length <= 10`

- `points[i].length == 2`

- `0 <= x<sub>i</sub>, y<sub>i</sub><= 100`

- 给定的所有点都是 <strong>唯一</strong> 的。

## 二、思考过程

先抓住题目的对象与目标：**用点构造面积最大的矩形 I**。它被标记为「树状数组、线段树、几何、数组」，难度为「中等」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3
from itertools import combinations
class Solution:
    def maxRectangleArea(self, points: List[List[int]]) -> int:
        pts = [tuple(p) for p in points]
        ps = set(pts)
        best = -1
        for a, b, c, d in combinations(pts, 4):
            xs = sorted({a[0], b[0], c[0], d[0]})
            ys = sorted({a[1], b[1], c[1], d[1]})
            if len(xs) != 2 or len(ys) != 2:
                continue
            corners = {(xs[0], ys[0]), (xs[0], ys[1]), (xs[1], ys[0]), (xs[1], ys[1])}
            if corners != set([a, b, c, d]):
                continue
            inside = False
            for p in pts:
                if p in corners:
                    continue
                if xs[0] <= p[0] <= xs[1] and ys[0] <= p[1] <= ys[1]:
                    inside = True
                    break
            if not inside:
                area = (xs[1] - xs[0]) * (ys[1] - ys[0])
                if area > best:
                    best = area
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 4 行：`pts = [tuple(p) for p in points]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 26 行 `return best` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：用点构造面积最大的矩形 I"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

