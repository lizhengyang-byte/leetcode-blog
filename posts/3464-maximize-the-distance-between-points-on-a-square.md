---
title: "3464. 正方形上的点之间的最大距离"
problem_id: "3464"
slug: "maximize-the-distance-between-points-on-a-square"
difficulty: "困难"
category: "二分查找"
tags: ["几何", "数组", "数学", "二分查找", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-the-distance-between-points-on-a-square/"
generated: "2026-12-05"
---

# 3464. 正方形上的点之间的最大距离

> **难度**：困难　**主题**：几何 · 数组 · 数学 · 二分查找 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-the-distance-between-points-on-a-square/)

## 一、题意与约束

给你一个整数 `side`，表示一个正方形的边长，正方形的四个角分别位于笛卡尔平面的 `(0, 0)` ，`(0, side)` ，`(side, 0)` 和 `(side, side)` 处。

同时给你一个 <strong>正整数</strong> `k` 和一个二维整数数组 `points`，其中 `points[i] = [x<sub>i</sub>, y<sub>i</sub>]` 表示一个点在正方形<strong>边界</strong>上的坐标。

你需要从 `points` 中选择 `k` 个元素，使得任意两个点之间的 <strong>最小</strong>曼哈顿距离 <strong>最大化</strong>。

返回选定的 `k` 个点之间的 <strong>最小</strong>曼哈顿距离的 <strong>最大</strong> 可能值。

两个点 `(x<sub>i</sub>, y<sub>i</sub>)` 和 `(x<sub>j</sub>, y<sub>j</sub>)` 之间的曼哈顿距离为 `|x<sub>i</sub>- x<sub>j</sub>| + |y<sub>i</sub>- y<sub>j</sub>|`。

<strong>示例 1：</strong>

<strong>输入：</strong> side = 2, points = [[0,2],[2,0],[2,2],[0,0]], k = 4

<strong>输出：</strong> 2

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1740269079-gtqSpE-4080_example0_revised.png)

选择所有四个点。

<strong>示例 2：</strong>

<strong>输入：</strong> side = 2, points = [[0,0],[1,2],[2,0],[2,2],[2,1]], k = 4

<strong>输出：</strong> 1

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1740269089-KXdOVN-4080_example1_revised.png)

选择点 `(0, 0)` ，`(2, 0)` ，`(2, 2)` 和 `(2, 1)`。

<strong>示例 3：</strong>

<strong>输入：</strong> side = 2, points = [[0,0],[0,1],[0,2],[1,2],[2,0],[2,2],[2,1]], k = 5

<strong>输出：</strong> 1

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1740269096-PNkeev-4080_example2_revised.png)

选择点 `(0, 0)` ，`(0, 1)` ，`(0, 2)` ，`(1, 2)` 和 `(2, 2)`。

<strong>提示：</strong>

- `1 <= side <= 10⁹`

- `4 <= points.length <= min(4 * side, 15 * 10³)`

- `points[i] == [x<sub>i</sub>, y<sub>i</sub>]`

- 输入产生方式如下：

- `points[i]` 位于正方形的边界上。

- 所有 `points[i]` 都 <strong>互不相同</strong> 。

- `4 <= k <= min(25, points.length)`

## 二、思考过程

先抓住题目的对象与目标：**正方形上的点之间的最大距离**。它被标记为「几何、数组、数学、二分查找」，难度为「困难」。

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
from typing import List

class Solution:
    def maxDistance(self, side: int, points: List[List[int]], k: int) -> int:
        P = 4 * side
        xs = []
        for x, y in points:
            if y == 0:
                c = x
            elif x == side:
                c = side + y
            elif y == side:
                c = 2 * side + (side - x)
            else:
                c = 3 * side + (side - y)
            xs.append(c)
        xs.sort()
        n = len(xs)
        X = xs + [v + P for v in xs]

        def feasible(D):
            nxt = [0] * (2 * n)
            j = 1
            for i in range(2 * n):
                if j <= i:
                    j = i + 1
                while j < 2 * n and X[j] < X[i] + D:
                    j += 1
                nxt[i] = j
            for i in range(n):
                p = i
                ok = True
                for _ in range(k - 1):
                    p = nxt[p]
                    if p >= i + n:
                        ok = False
                        break
                if ok and X[p] - X[i] <= P - D:
                    return True
            return False

        lo, hi = 0, side
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if feasible(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 7 行：`for x, y in points:` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 39 行 `return True`；第 40 行 `return False` |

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
    A["读题：正方形上的点之间的最大距离"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

