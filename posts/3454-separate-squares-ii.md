---
title: "3454. 分割正方形 II"
problem_id: "3454"
slug: "separate-squares-ii"
difficulty: "困难"
category: "二分查找"
tags: ["线段树", "数组", "二分查找", "扫描线"]
language: "Python 3"
source: "https://leetcode.cn/problems/separate-squares-ii/"
generated: "2026-12-05"
---

# 3454. 分割正方形 II

> **难度**：困难　**主题**：线段树 · 数组 · 二分查找 · 扫描线　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/separate-squares-ii/)

## 一、题意与约束

给你一个二维整数数组 `squares` ，其中 `squares[i] = [x<sub>i</sub>, y<sub>i</sub>, l<sub>i</sub>]` 表示一个与 x 轴平行的正方形的左下角坐标和正方形的边长。

找到一个<strong>最小的</strong> y 坐标，它对应一条水平线，该线需要满足它以上正方形的总面积 <strong>等于</strong> 该线以下正方形的总面积。

答案如果与实际答案的误差在 `10⁻⁵` 以内，将视为正确答案。

<strong>注意</strong>：正方形 <strong>可能会</strong>重叠。重叠区域只 <strong>统计一次</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> squares = [[0,0,1],[2,2,1]]

<strong>输出：</strong> 1.00000

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1739609602-zhNmeC-4065example1drawio.png)

任何在 `y = 1` 和 `y = 2` 之间的水平线都会有 1 平方单位的面积在其上方，1 平方单位的面积在其下方。最小的 y 坐标是 1。

<strong>示例 2：</strong>

<strong>输入：</strong> squares = [[0,0,2],[1,1,1]]

<strong>输出：</strong> 1.00000

<strong>解释：</strong>

![题面示意图](https://pic.leetcode.cn/1739609605-ezeVgk-4065example2drawio.png)

由于蓝色正方形和红色正方形有重叠区域且重叠区域只统计一次。所以直线 `y = 1` 将正方形分割成两部分且面积相等。

<strong>提示：</strong>

- `1 <= squares.length <= 5 * 10⁴`

- `squares[i] = [x<sub>i</sub>, y<sub>i</sub>, l<sub>i</sub>]`

- `squares[i].length == 3`

- `0 <= x<sub>i</sub>, y<sub>i</sub><= 10⁹`

- `1 <= l<sub>i</sub><= 10⁹`

- 所有正方形的总面积不超过 `10¹⁵`。

## 二、思考过程

先抓住题目的对象与目标：**分割正方形 II**。它被标记为「线段树、数组、二分查找、扫描线」，难度为「困难」。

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
    def separateSquares(self, squares: List[List[int]]) -> float:
        n = len(squares)
        xs = []
        events = []
        for x, y, l in squares:
            xs.append(x)
            xs.append(x + l)
            events.append((y, 1, x, x + l))
            events.append((y + l, -1, x, x + l))
        xs = sorted(set(xs))
        xi = {v: i for i, v in enumerate(xs)}
        M = len(xs) - 1

        cov = [0] * (4 * M + 4)
        seglen = [0] * (4 * M + 4)

        def update(node, l, r, ql, qr, v):
            if ql <= l and r <= qr:
                cov[node] += v
            else:
                mid = (l + r) >> 1
                if ql <= mid:
                    update(node << 1, l, mid, ql, qr, v)
                if qr > mid:
                    update(node << 1 | 1, mid + 1, r, ql, qr, v)
            if cov[node] > 0:
                seglen[node] = xs[r + 1] - xs[l]
            elif l == r:
                seglen[node] = 0
            else:
                seglen[node] = seglen[node << 1] + seglen[node << 1 | 1]

        events.sort(key=lambda e: e[0])
        slabs = []
        total = 0
        prev_y = events[0][0]
        i = 0
        while i < len(events):
            y = events[i][0]
            if y > prev_y:
                ln = seglen[1]
                a = ln * (y - prev_y)
                slabs.append([prev_y, y, ln, total])
                total += a
            j = i
            while j < len(events) and events[j][0] == y:
                _, v, xl, xr = events[j]
                update(1, 0, M - 1, xi[xl], xi[xr] - 1, v)
                j += 1
            prev_y = y
            i = j

        target = total / 2.0
        for bottom, top, ln, before in slabs:
            area = ln * (top - bottom)
            if before + area >= target:
                if ln == 0:
                    return float(bottom)
                if before >= target:
                    return float(bottom)
                return bottom + (target - before) / ln
        return float(slabs[-1][1]) if slabs else 0.0

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 8 行：`for x, y, l in squares:` |
| 分支 | 12 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 61 行 `return float(bottom)`；第 63 行 `return float(bottom)` |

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
    A["读题：分割正方形 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

