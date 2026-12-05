---
title: "2234. 花园的最大总美丽值"
problem_id: "2234"
slug: "maximum-total-beauty-of-the-gardens"
difficulty: "困难"
category: "二分查找"
tags: ["贪心", "数组", "双指针", "二分查找", "枚举", "前缀和", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-total-beauty-of-the-gardens/"
generated: "2026-12-05"
---

# 2234. 花园的最大总美丽值

> **难度**：困难　**主题**：贪心 · 数组 · 双指针 · 二分查找 · 枚举 · 前缀和 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-total-beauty-of-the-gardens/)

## 一、题意与约束

Alice 是 `n` 个花园的园丁，她想通过种花，最大化她所有花园的总美丽值。

给你一个下标从 <strong>0</strong> 开始大小为 `n` 的整数数组 `flowers` ，其中 `flowers[i]` 是第 `i` 个花园里已经种的花的数目。已经种了的花 <strong>不能</strong> 移走。同时给你 `newFlowers` ，表示 Alice 额外可以种花的 <strong>最大数目</strong> 。同时给你的还有整数 `target` ，`full` 和 `partial` 。

如果一个花园有 <strong>至少</strong> `target` 朵花，那么这个花园称为 <strong>完善的</strong> ，花园的 <strong>总美丽值</strong> 为以下分数之 <strong>和</strong> ：

- <strong>完善</strong> 花园数目乘以 `full`.

- 剩余 <strong>不完善</strong> 花园里，花的 <strong>最少数目</strong> 乘以 `partial` 。如果没有不完善花园，那么这一部分的值为 `0` 。

请你返回 Alice 种最多 `newFlowers` 朵花以后，能得到的<strong>最大</strong> 总美丽值。

<strong>示例 1：</strong>

```
输入：flowers = [1,3,1,1], newFlowers = 7, target = 6, full = 12, partial = 1
输出：14
解释：Alice 可以按以下方案种花
- 在第 0 个花园种 2 朵花
- 在第 1 个花园种 3 朵花
- 在第 2 个花园种 1 朵花
- 在第 3 个花园种 1 朵花
花园里花的数目为 [3,6,2,2] 。总共种了 2 + 3 + 1 + 1 = 7 朵花。
只有 1 个花园是完善的。
不完善花园里花的最少数目是 2 。
所以总美丽值为 1 * 12 + 2 * 1 = 12 + 2 = 14 。
没有其他方案可以让花园总美丽值超过 14 。
```

<strong>示例 2：</strong>

```
输入：flowers = [2,4,5,3], newFlowers = 10, target = 5, full = 2, partial = 6
输出：30
解释：Alice 可以按以下方案种花
- 在第 0 个花园种 3 朵花
- 在第 1 个花园种 0 朵花
- 在第 2 个花园种 0 朵花
- 在第 3 个花园种 2 朵花
花园里花的数目为 [5,4,5,5] 。总共种了 3 + 0 + 0 + 2 = 5 朵花。
有 3 个花园是完善的。
不完善花园里花的最少数目为 4 。
所以总美丽值为 3 * 2 + 4 * 6 = 6 + 24 = 30 。
没有其他方案可以让花园总美丽值超过 30 。
注意，Alice可以让所有花园都变成完善的，但这样她的总美丽值反而更小。
```

<strong>提示：</strong>

- `1 <= flowers.length <= 10⁵`

- `1 <= flowers[i], target <= 10⁵`

- `1 <= newFlowers <= 10¹⁰`

- `1 <= full, partial <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**花园的最大总美丽值**。它被标记为「贪心、数组、双指针、二分查找」，难度为「困难」。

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
    def maximumBeauty(self, flowers: list[int], newFlowers: int, target: int, full: int, partial: int) -> int:
        a = sorted(flowers)
        n = len(a)
        pre = [0] * (n + 1)
        for i, v in enumerate(a):
            pre[i + 1] = pre[i] + v
        q = 0
        while q < n and a[q] < target:
            q += 1
        ans = 0
        cost = 0
        for m in range(q, -1, -1):
            if m < q:
                need = target - a[m]
                if need > 0:
                    cost += need
            if cost > newFlowers:
                break
            rem = newFlowers - cost
            if m == 0:
                b = n * full
                if b > ans:
                    ans = b
                continue
            lo, hi = 0, target - 1
            while lo < hi:
                mid = (lo + hi + 1) >> 1
                p = bisect_left(a, mid, 0, m)
                c = mid * p - pre[p]
                if c <= rem:
                    lo = mid
                else:
                    hi = mid - 1
            b = (n - m) * full + lo * partial
            if b > ans:
                ans = b
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 9 行：`for i, v in enumerate(a):` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 41 行 `return ans` |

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
    A["读题：花园的最大总美丽值"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

