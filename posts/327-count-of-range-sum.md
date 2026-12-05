---
title: "327. 区间和的个数"
problem_id: "327"
slug: "count-of-range-sum"
difficulty: "困难"
category: "二分查找"
tags: ["树状数组", "线段树", "数组", "二分查找", "分治", "有序集合", "树堆", "归并排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-of-range-sum/"
generated: "2026-12-05"
---

# 327. 区间和的个数

> **难度**：困难　**主题**：树状数组 · 线段树 · 数组 · 二分查找 · 分治 · 有序集合 · 树堆 · 归并排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-of-range-sum/)

## 一、题意与约束

给你一个整数数组 `nums` 以及两个整数 `lower` 和 `upper` 。求数组中，值位于范围 `[lower, upper]` （包含 `lower` 和 `upper`）之内的 <strong>区间和的个数</strong> 。

<strong>区间和</strong> `S(i, j)` 表示在 `nums` 中，位置从 `i` 到 `j` 的元素之和，包含 `i` 和 `j` (`i` ≤ `j`)。

<strong>示例 1：</strong>

```
输入：nums = [-2,5,-1], lower = -2, upper = 2
输出：3
解释：存在三个区间：[0,0]、[2,2] 和 [0,2] ，对应的区间和分别是：-2 、-1 、2 。
```

<strong>示例 2：</strong>

```
输入：nums = [0], lower = 0, upper = 0
输出：1
```

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `-2³¹<= nums[i] <= 2³¹- 1`

- `-10⁵<= lower <= upper <= 10⁵`

- 题目数据保证答案是一个 <strong>32 位</strong> 的整数

## 二、思考过程

先抓住题目的对象与目标：**区间和的个数**。它被标记为「树状数组、线段树、数组、二分查找」，难度为「困难」。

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
    def countRangeSum(self, nums: list[int], lower: int, upper: int) -> int:
        pre = [0]
        for x in nums:
            pre.append(pre[-1] + x)
        vals = sorted(pre)
        n = len(vals)
        tree = [0] * (n + 1)
        def add(i):
            while i <= n:
                tree[i] += 1
                i += i & -i
        def query(i):
            s = 0
            while i > 0:
                s += tree[i]
                i -= i & -i
            return s
        res = 0
        for s in pre:
            lo = bisect.bisect_left(vals, s - upper) + 1
            hi = bisect.bisect_right(vals, s - lower)
            res += query(hi) - query(lo - 1)
            add(bisect.bisect_left(vals, s) + 1)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for x in nums:` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 20 行 `return s`；第 27 行 `return res` |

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
    A["读题：区间和的个数"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

