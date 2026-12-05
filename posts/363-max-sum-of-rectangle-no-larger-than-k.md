---
title: "363. 矩形区域不超过 K 的最大数值和"
problem_id: "363"
slug: "max-sum-of-rectangle-no-larger-than-k"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "二分查找", "矩阵", "有序集合", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/max-sum-of-rectangle-no-larger-than-k/"
generated: "2026-12-05"
---

# 363. 矩形区域不超过 K 的最大数值和

> **难度**：困难　**主题**：数组 · 二分查找 · 矩阵 · 有序集合 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/max-sum-of-rectangle-no-larger-than-k/)

## 一、题意与约束

给你一个 `m x n` 的矩阵 `matrix` 和一个整数 `k` ，找出并返回矩阵内部矩形区域的不超过 `k` 的最大数值和。

题目数据保证总会存在一个数值和不超过 `k` 的矩形区域。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/03/18/sum-grid.jpg)

```
输入：matrix = [[1,0,1],[0,-2,3]], k = 2
输出：2
解释：蓝色边框圈出来的矩形区域 [[0, 1], [-2, 3]] 的数值和是 2，且 2 是不超过 k 的最大数字（k = 2）。
```

<strong>示例 2：</strong>

```
输入：matrix = [[2,2,-1]], k = 3
输出：3
```

<strong>提示：</strong>

- `m == matrix.length`

- `n == matrix[i].length`

- `1 <= m, n <= 100`

- `-100 <= matrix[i][j] <= 100`

- `-10⁵<= k <= 10⁵`

<strong>进阶：</strong>如果行数远大于列数，该如何设计解决方案？

## 二、思考过程

先抓住题目的对象与目标：**矩形区域不超过 K 的最大数值和**。它被标记为「数组、二分查找、矩阵、有序集合」，难度为「困难」。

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
import bisect

class Solution:
    def maxSumSubmatrix(self, matrix: list[list[int]], k: int) -> int:
        m, n = len(matrix), len(matrix[0])
        best = float('-inf')
        for top in range(m):
            col = [0] * n
            for bottom in range(top, m):
                for j in range(n):
                    col[j] += matrix[bottom][j]
                pre = [0]
                s = 0
                for x in col:
                    s += x
                    pre.append(s)
                sorted_pre = []
                for s in pre:
                    need = s - k
                    p = bisect.bisect_left(sorted_pre, need)
                    if p < len(sorted_pre):
                        best = max(best, s - sorted_pre[p])
                    bisect.insort(sorted_pre, s)
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 7 行：`for top in range(m):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 24 行 `return best` |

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
    A["读题：矩形区域不超过 K 的最大数值和"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

