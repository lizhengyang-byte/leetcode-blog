---
title: "378. 有序矩阵中第 K 小的元素"
problem_id: "378"
slug: "kth-smallest-element-in-a-sorted-matrix"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "二分查找", "矩阵", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/kth-smallest-element-in-a-sorted-matrix/"
generated: "2026-12-05"
---

# 378. 有序矩阵中第 K 小的元素

> **难度**：中等　**主题**：数组 · 二分查找 · 矩阵 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/kth-smallest-element-in-a-sorted-matrix/)

## 一、题意与约束

给你一个 `n x n`<em></em>矩阵 `matrix` ，其中每行和每列元素均按升序排序，找到矩阵中第 `k` 小的元素。

请注意，它是 <strong>排序后</strong> 的第 `k` 小元素，而不是第 `k` 个 <strong>不同</strong> 的元素。

你必须找到一个内存复杂度优于 `O(n²)` 的解决方案。

<strong>示例 1：</strong>

```
输入：matrix = [[1,5,9],[10,11,13],[12,13,15]], k = 8
输出：13
解释：矩阵中的元素为 [1,5,9,10,11,12,13,13,15]，第 8 小元素是 13
```

<strong>示例 2：</strong>

```
输入：matrix = [[-5]], k = 1
输出：-5
```

<strong>提示：</strong>

- `n == matrix.length`

- `n == matrix[i].length`

- `1 <= n <= 300`

- `-10⁹<= matrix[i][j] <= 10⁹`

- 题目数据 <strong>保证</strong> `matrix` 中的所有行和列都按 <strong>非递减顺序</strong> 排列

- `1 <= k <= n²`

<strong>进阶：</strong>

- 你能否用一个恒定的内存(即 `O(1)` 内存复杂度)来解决这个问题?

- 你能在 `O(n)` 的时间复杂度下解决这个问题吗?这个方法对于面试来说可能太超前了，但是你会发现阅读这篇文章（ [this paper](http://www.cse.yorku.ca/~andy/pubs/X+Y.pdf) ）很有趣。

## 二、思考过程

先抓住题目的对象与目标：**有序矩阵中第 K 小的元素**。它被标记为「数组、二分查找、矩阵、排序」，难度为「中等」。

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
import heapq

class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        m, n = len(matrix), len(matrix[0])
        heap = [(matrix[i][0], i, 0) for i in range(m)]
        heapq.heapify(heap)
        val = None
        for _ in range(k):
            val, i, j = heapq.heappop(heap)
            if j + 1 < n:
                heapq.heappush(heap, (matrix[i][j + 1], i, j + 1))
        return val

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`heap = [(matrix[i][0], i, 0) for i in range(m)]` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 13 行 `return val` |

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
    A["读题：有序矩阵中第 K 小的元素"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

