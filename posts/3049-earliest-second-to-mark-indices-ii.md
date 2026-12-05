---
title: "3049. 标记所有下标的最早秒数 II"
problem_id: "3049"
slug: "earliest-second-to-mark-indices-ii"
difficulty: "困难"
category: "二分查找"
tags: ["贪心", "数组", "二分查找", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/earliest-second-to-mark-indices-ii/"
generated: "2026-12-05"
---

# 3049. 标记所有下标的最早秒数 II

> **难度**：困难　**主题**：贪心 · 数组 · 二分查找 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/earliest-second-to-mark-indices-ii/)

## 一、题意与约束

给你两个下标从 <strong>1</strong> 开始的整数数组 `nums` 和 `changeIndices` ，数组的长度分别为 `n` 和 `m` 。

一开始，`nums` 中所有下标都是未标记的，你的任务是标记 `nums` 中 <strong>所有</strong> 下标。

从第 `1` 秒到第 `m` 秒（<strong>包括</strong>第 `m` 秒），对于每一秒 `s` ，你可以执行以下操作 <strong>之一</strong> ：

- 选择范围 `[1, n]` 中的一个下标 `i` ，并且将 `nums[i]` <strong>减少</strong> `1` 。

- 将 `nums[changeIndices[s]]` 设置成任意的 <strong>非负</strong> 整数。

- 选择范围 `[1, n]` 中的一个下标 `i` ， 满足 `nums[i]` <strong>等于</strong> `0`, 并 <strong>标记</strong> 下标 `i` 。

- 什么也不做。

请你返回范围 `[1, m]` 中的一个整数，表示最优操作下，标记 `nums` 中 <strong>所有</strong> 下标的 <strong>最早秒数</strong> ，如果无法标记所有下标，返回 `-1` 。

<strong>示例 1：</strong>

```
输入：nums = [3,2,3], changeIndices = [1,3,2,2,2,2,3]
输出：6
解释：这个例子中，我们总共有 7 秒。按照以下操作标记所有下标：
第 1 秒：将 nums[changeIndices[1]] 变为 0 。nums 变为 [0,2,3] 。
第 2 秒：将 nums[changeIndices[2]] 变为 0 。nums 变为 [0,2,0] 。
第 3 秒：将 nums[changeIndices[3]] 变为 0 。nums 变为 [0,0,0] 。
第 4 秒：标记下标 1 ，因为 nums[1] 等于 0 。
第 5 秒：标记下标 2 ，因为 nums[2] 等于 0 。
第 6 秒：标记下标 3 ，因为 nums[3] 等于 0 。
现在所有下标已被标记。
最早可以在第 6 秒标记所有下标。
所以答案是 6 。
```

<strong>示例 2：</strong>

```
输入：nums = [0,0,1,2], changeIndices = [1,2,1,2,1,2,1,2]
输出：7
解释：这个例子中，我们总共有 8 秒。按照以下操作标记所有下标：
第 1 秒：标记下标 1 ，因为 nums[1] 等于 0 。
第 2 秒：标记下标 2 ，因为 nums[2] 等于 0 。
第 3 秒：将 nums[4] 减少 1 。nums 变为 [0,0,1,1] 。
第 4 秒：将 nums[4] 减少 1 。nums 变为 [0,0,1,0] 。
第 5 秒：将 nums[3] 减少 1 。nums 变为 [0,0,0,0] 。
第 6 秒：标记下标 3 ，因为 nums[3] 等于 0 。
第 7 秒：标记下标 4 ，因为 nums[4] 等于 0 。
现在所有下标已被标记。
最早可以在第 7 秒标记所有下标。
所以答案是 7 。
```

<strong>示例 3：</strong>

```
输入：nums = [1,2,3], changeIndices = [1,2,3]
输出：-1
解释：这个例子中，无法标记所有下标，因为我们没有足够的秒数。
所以答案是 -1 。
```

<strong>提示：</strong>

- `1 <= n == nums.length <= 5000`

- `0 <= nums[i] <= 10⁹`

- `1 <= m == changeIndices.length <= 5000`

- `1 <= changeIndices[i] <= n`

## 二、思考过程

先抓住题目的对象与目标：**标记所有下标的最早秒数 II**。它被标记为「贪心、数组、二分查找、堆」，难度为「困难」。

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
    def earliestSecondToMarkIndices(self, nums: list[int], changeIndices: list[int]) -> int:
        n, m = len(nums), len(changeIndices)
        first = {}
        for s, x in enumerate(changeIndices):
            i = x - 1
            if nums[i] > 0 and i not in first:
                first[i] = s
        second_to_index = {s: i for i, s in first.items()}
        total = sum(nums)
        def ok(limit):
            heap = []
            marks = 0
            sh = 0
            for s in range(limit - 1, -1, -1):
                if s in second_to_index:
                    v = nums[second_to_index[s]]
                    heapq.heappush(heap, v)
                    sh += v
                    if marks == 0:
                        sh -= heapq.heappop(heap)
                        marks += 1
                    else:
                        marks -= 1
                else:
                    marks += 1
            cost = (total - sh) + (n - len(heap)) + 2 * len(heap)
            return cost <= limit
        lo, hi = 0, m + 1
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid): hi = mid
            else: lo = mid + 1
        return lo if lo <= m else -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`for s, x in enumerate(changeIndices):` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 29 行 `return cost <= limit`；第 35 行 `return lo if lo <= m else -1` |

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
    A["读题：标记所有下标的最早秒数 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

