---
title: "2250. 统计包含每个点的矩形数目"
problem_id: "2250"
slug: "count-number-of-rectangles-containing-each-point"
difficulty: "中等"
category: "二分查找"
tags: ["树状数组", "数组", "哈希表", "二分查找", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-number-of-rectangles-containing-each-point/"
generated: "2026-12-05"
---

# 2250. 统计包含每个点的矩形数目

> **难度**：中等　**主题**：树状数组 · 数组 · 哈希表 · 二分查找 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-number-of-rectangles-containing-each-point/)

## 一、题意与约束

给你一个二维整数数组 `rectangles` ，其中 `rectangles[i] = [l<sub>i</sub>, h<sub>i</sub>]` 表示第 `i` 个矩形长为 `l<sub>i</sub>` 高为 `h<sub>i</sub>` 。给你一个二维整数数组 `points` ，其中 `points[j] = [x<sub>j</sub>, y<sub>j</sub>]` 是坐标为 `(x<sub>j</sub>, y<sub>j</sub>)` 的一个点。

第 `i` 个矩形的 <strong>左下角</strong> 在 `(0, 0)` 处，<strong>右上角</strong> 在 `(l<sub>i</sub>, h<sub>i</sub>)` 。

请你返回一个整数数组<em></em>`count` ，长度为 `points.length`，其中<em></em>`count[j]`是 <strong>包含</strong> 第<em></em>`j` 个点的矩形数目。

如果 `0 <= x<sub>j</sub><= l<sub>i</sub>` 且 `0 <= y<sub>j</sub><= h<sub>i</sub>` ，那么我们说第 `i` 个矩形包含第 `j` 个点。如果一个点刚好在矩形的 <strong>边上</strong> ，这个点也被视为被矩形包含。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/03/02/example1.png)

```
输入：rectangles = [[1,2],[2,3],[2,5]], points = [[2,1],[1,4]]
输出：[2,1]
解释：
第一个矩形不包含任何点。
第二个矩形只包含一个点 (2, 1) 。
第三个矩形包含点 (2, 1) 和 (1, 4) 。
包含点 (2, 1) 的矩形数目为 2 。
包含点 (1, 4) 的矩形数目为 1 。
所以，我们返回 [2, 1] 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/03/02/example2.png)

```
输入：rectangles = [[1,1],[2,2],[3,3]], points = [[1,3],[1,1]]
输出：[1,3]
解释：
第一个矩形只包含点 (1, 1) 。
第二个矩形只包含点 (1, 1) 。
第三个矩形包含点 (1, 3) 和 (1, 1) 。
包含点 (1, 3) 的矩形数目为 1 。
包含点 (1, 1) 的矩形数目为 3 。
所以，我们返回 [1, 3] 。
```

<strong>提示：</strong>

- `1 <= rectangles.length, points.length <= 5 * 10⁴`

- `rectangles[i].length == points[j].length == 2`

- `1 <= l<sub>i</sub>, x<sub>j</sub><= 10⁹`

- `1 <= h<sub>i</sub>, y<sub>j</sub><= 100`

- 所有 `rectangles` <strong>互不相同</strong> 。

- 所有 `points` <strong>互不相同</strong> 。

## 二、思考过程

先抓住题目的对象与目标：**统计包含每个点的矩形数目**。它被标记为「树状数组、数组、哈希表、二分查找」，难度为「中等」。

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
from bisect import bisect_left

class Solution:
    def countRectangles(self, rectangles, points):
        by_h = [[] for _ in range(101)]
        for l, h in rectangles:
            by_h[h].append(l)
        for h in by_h:
            h.sort()
        res = []
        for x, y in points:
            c = 0
            for h in range(y, 101):
                arr = by_h[h]
                if arr:
                    c += len(arr) - bisect_left(arr, x)
            res.append(c)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`by_h = [[] for _ in range(101)]` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 18 行 `return res` |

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
    A["读题：统计包含每个点的矩形数目"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

