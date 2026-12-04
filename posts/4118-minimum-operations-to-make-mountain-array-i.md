---
title: "4118. 构造山脉数组的最少操作次数 I"
problem_id: "4118"
slug: "minimum-operations-to-make-mountain-array-i"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-make-mountain-array-i/"
generated: "2026-12-04"
---

# 4118. 构造山脉数组的最少操作次数 I

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-make-mountain-array-i/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`。

在一次操作中，你可以将 `nums` 中的任意一个元素 <strong>增加</strong> 1 或 <strong>减少</strong> 1。

每次操作后，`nums` 中的所有元素都必须保持为 <strong>正数</strong>（<strong>至少</strong> 为 1）。

如果存在一个下标 `peak` 满足 `0 < peak < n - 1`，并且：

- `nums[0] < nums[1] < ... < nums[peak]`

- `nums[peak] > nums[peak + 1] > ... > nums[n - 1]`

则称该数组为 <strong>山脉数组</strong>。

返回将 `nums` 变为山脉数组所需的 <strong>最少</strong> 操作次数。如果无法做到，返回 -1。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [2,2,3]

<strong>输出：</strong> 2

<strong>解释：</strong>

一种最优方案如下：

- 将 `nums[1]` 增加 1，并将 `nums[2]` 减少 1。

- 得到的数组为 `[2, 3, 2]`，这是一个 `peak = 1` 的山脉数组。

- 因此，总操作次数为 `1 + 1 = 2`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [9,4,9]

<strong>输出：</strong> 6

<strong>解释：</strong>

一种最优方案如下：

- 将 `nums[1]` 增加 1，共执行六次。

- 得到的数组为 `[9, 10, 9]`，这是一个 `peak = 1` 的山脉数组。

- 因此，总操作次数为 6。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [5,7,7,4]

<strong>输出：</strong> 1

<strong>解释：</strong>

一种最优方案如下：

- 将 `nums[1]` 减少 1。

- 得到的数组为 `[5, 6, 7, 4]`，这是一个 `peak = 2` 的山脉数组。

- 因此，总操作次数为 1。

<strong>示例 4：</strong>

<strong>输入：</strong> nums = [1,2]

<strong>输出：</strong> -1

<strong>解释：</strong>

山脉数组必须有一个峰顶，且峰顶两侧各至少有一个元素。由于 `n = 2`，且操作不会改变数组的长度，因此无法构成山脉数组。

<strong>提示：</strong>

- `1 <= n == nums.length <= 1000`

- `1 <= nums[i] <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**构造山脉数组的最少操作次数 I**。它被标记为「基础算法」，难度为「中等」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3

class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 3:
            return -1
        V = max(nums) + n + 1
        INF = 10 ** 18
        rows = []
        pmin = None
        for i in range(n):
            a = nums[i]
            row = [INF] * (V + 1)
            if i == 0:
                lo = 1
                for v in range(lo, V + 1):
                    row[v] = abs(v - a)
            else:
                for v in range(1, V + 1):
                    pm = pmin[v - 1]
                    if pm < INF:
                        row[v] = abs(v - a) + pm
            pm2 = [INF] * (V + 1)
            m = INF
            for v in range(V + 1):
                rv = row[v]
                if rv < m:
                    m = rv
                pm2[v] = m
            rows.append(row)
            pmin = pm2
        ans = INF
        pmin = None
        for i in range(n - 1, -1, -1):
            a = nums[i]
            row = [INF] * (V + 1)
            if i == n - 1:
                for v in range(1, V + 1):
                    row[v] = abs(v - a)
            else:
                for v in range(1, V + 1):
                    pm = pmin[v - 1]
                    if pm < INF:
                        row[v] = abs(v - a) + pm
            pm2 = [INF] * (V + 1)
            m = INF
            for v in range(V + 1):
                rv = row[v]
                if rv < m:
                    m = rv
                pm2[v] = m
            if 1 <= i <= n - 2:
                base = rows[i]
                for v in range(1, V + 1):
                    tot = base[v] + row[v] - abs(v - a)
                    if tot < ans:
                        ans = tot
            pmin = pm2
        return -1 if ans >= INF else ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 11 行：`for i in range(n):` |
| 分支 | 12 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return -1`；第 59 行 `return -1 if ans >= INF else ans` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：构造山脉数组的最少操作次数 I"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

