---
title: "3382. 用点构造面积最大的矩形 II"
problem_id: "3382"
slug: "maximum-area-rectangle-with-point-constraints-ii"
difficulty: "困难"
category: "树与递归"
tags: ["树状数组", "线段树", "几何", "数组", "数学", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-area-rectangle-with-point-constraints-ii/"
generated: "2026-12-05"
---

# 3382. 用点构造面积最大的矩形 II

> **难度**：困难　**主题**：树状数组 · 线段树 · 几何 · 数组 · 数学 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-area-rectangle-with-point-constraints-ii/)

## 一、题意与约束

在无限平面上有 n 个点。给定两个整数数组 `xCoord` 和 `yCoord`，其中 `(xCoord[i], yCoord[i])` 表示第 `i` 个点的坐标。

你的任务是找出满足以下条件的矩形可能的 <strong>最大</strong>面积：

- 矩形的四个顶点必须是数组中的 <strong>四个</strong>点。

- 矩形的内部或边界上 <strong>不能</strong>包含任何其他点。

- 矩形的边与坐标轴 <strong>平行</strong>。

返回可以获得的 <strong>最大面积</strong>，如果无法形成这样的矩形，则返回 -1。

<strong>示例 1：</strong>

<strong>输入：</strong> xCoord = [1,1,3,3], yCoord = [1,3,1,3]

<strong>输出：</strong> 4

<strong>解释：</strong>

<strong>

![示例 1 图示](https://assets.leetcode.com/uploads/2024/11/02/example1.png)

</strong>

我们可以用这 4 个点作为顶点构成一个矩形，并且矩形内部或边界上没有其他点。因此，最大面积为 4 。

<strong>示例 2：</strong>

<strong>输入：</strong> xCoord = [1,1,3,3,2], yCoord = [1,3,1,3,2]

<strong>输出：</strong> -1

<strong>解释：</strong>

<strong>

![示例 2 图示](https://assets.leetcode.com/uploads/2024/11/02/example2.png)

</strong>

唯一一组可能构成矩形的点为 `[1,1], [1,3], [3,1]` 和 `[3,3]`，但点 `[2,2]` 总是位于矩形内部。因此，返回 -1 。

<strong>示例 3：</strong>

<strong>输入：</strong> xCoord = [1,1,3,3,1,3], yCoord = [1,3,1,3,2,2]

<strong>输出：</strong> 2

<strong>解释：</strong>

<strong>

![示例 3 图示](https://assets.leetcode.com/uploads/2024/11/02/example3.png)

</strong>

点 `[1,3], [1,2], [3,2], [3,3]` 可以构成面积最大的矩形，面积为 2。此外，点 `[1,1], [1,2], [3,1], [3,2]` 也可以构成一个符合题目要求的矩形，面积相同。

<strong>提示：</strong>

- `1 <= xCoord.length == yCoord.length <= 2 * 10⁵`

- `0 <= xCoord[i], yCoord[i] <= 8 * 10⁷`

- 给定的所有点都是 <strong>唯一</strong> 的。

## 二、思考过程

先抓住题目的对象与目标：**用点构造面积最大的矩形 II**。它被标记为「树状数组、线段树、几何、数组」，难度为「困难」。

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
from typing import List
from collections import defaultdict
from itertools import pairwise
from bisect import bisect_left

class Fenwick:
    def __init__(self, n):
        self.tree = [0] * (n + 1)
    def add(self, i):
        t = self.tree
        while i < len(t):
            t[i] += 1
            i += i & -i
    def pre(self, i):
        t = self.tree
        s = 0
        while i > 0:
            s += t[i]
            i &= i - 1
        return s
    def query(self, l, r):
        return self.pre(r) - self.pre(l - 1)

class Solution:
    def maxRectangleArea(self, xCoord: List[int], yCoord: List[int]) -> int:
        x_map = defaultdict(list)
        y_map = defaultdict(list)
        for x, y in zip(xCoord, yCoord):
            x_map[x].append(y)
            y_map[y].append(x)
        below = {}
        for x, ys in x_map.items():
            ys.sort()
            for y1, y2 in pairwise(ys):
                below[(x, y2)] = y1
        left = {}
        for y, xs in y_map.items():
            xs.sort()
            for x1, x2 in pairwise(xs):
                left[(x2, y)] = x1
        xs = sorted(x_map)
        ys = sorted(y_map)
        queries = []
        for x2, list_y in x_map.items():
            for y1, y2 in pairwise(list_y):
                x1 = left.get((x2, y2), None)
                if x1 is not None and left.get((x2, y1), None) == x1 and below.get((x1, y2), None) == y1:
                    queries.append((bisect_left(xs, x1), bisect_left(xs, x2), bisect_left(ys, y1), bisect_left(ys, y2), (x2 - x1) * (y2 - y1)))
        qs = [[] for _ in range(len(xs))]
        for i, (x1, x2, y1, y2, _) in enumerate(queries):
            if x1 > 0:
                qs[x1 - 1].append((i, -1, y1, y2))
            qs[x2].append((i, 1, y1, y2))
        res = [0] * len(queries)
        tree = Fenwick(len(ys))
        for i, x in enumerate(xs):
            for y in x_map[x]:
                tree.add(bisect_left(ys, y) + 1)
            for qid, sign, y1, y2 in qs[i]:
                res[qid] += sign * tree.query(y1 + 1, y2 + 1)
        ans = -1
        for cnt, q in zip(res, queries):
            if cnt == 4:
                ans = max(ans, q[4])
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 6 行定义主入口/主体结构 |
| 迭代 | 15 处循环；首个循环在第 11 行：`while i < len(t):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 20 行 `return s`；第 22 行 `return self.pre(r) - self.pre(l - 1)` |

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
    A["读题：用点构造面积最大的矩形 II"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **树与递归** 的迁移训练。深读要区分“返回值”与“全局答案”。返回值用于向父节点汇报子问题的结果，全局答案用于跨子树组合。很多树题写错，不是递归不会，而是把两者混在一个变量里；先定义返回类型，再决定在哪里更新答案。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
