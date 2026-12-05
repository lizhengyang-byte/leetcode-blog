---
title: "3296. 移山所需的最少秒数"
problem_id: "3296"
slug: "minimum-number-of-seconds-to-make-mountain-height-zero"
difficulty: "中等"
category: "二分查找"
tags: ["贪心", "数组", "数学", "二分查找", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-number-of-seconds-to-make-mountain-height-zero/"
generated: "2026-12-05"
---

# 3296. 移山所需的最少秒数

> **难度**：中等　**主题**：贪心 · 数组 · 数学 · 二分查找 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-number-of-seconds-to-make-mountain-height-zero/)

## 一、题意与约束

给你一个整数 `mountainHeight` 表示山的高度。

同时给你一个整数数组 `workerTimes`，表示工人们的工作时间（单位：<strong>秒</strong>）。

工人们需要 <strong>同时</strong>进行工作以 <strong>降低</strong>山的高度。对于工人 `i` :

- 山的高度降低 1，需要 `workerTimes[i]` 秒。

- 山的高度降低 2，需要 `workerTimes[i] * 2` 秒。

- ...

- 山的高度降低 `x`，需要 `workerTimes[i] * x` 秒。

工人 `i` 所花费的总时间是所有 `x` 单位所需时间的总和。由于所有工人同时操作，所需的总时间是任何工人花费的 <strong>最大</strong> 时间。

返回一个整数，表示工人们使山的高度降低到 0 所需的 <strong>最少</strong> 秒数。

<strong>示例 1：</strong>

<strong>输入：</strong> mountainHeight = 4, workerTimes = [2,1,1]

<strong>输出：</strong> 3

<strong>解释：</strong>

将山的高度降低到 0 的一种方式是：

- 工人 0 将高度降低 1，花费 `workerTimes[0] = 2` 秒。

- 工人 1 将高度降低 2，花费 `workerTimes[1] + workerTimes[1] * 2 = 3` 秒。

- 工人 2 将高度降低 1，花费 `workerTimes[2] = 1` 秒。

因为工人同时工作，所需的最少时间为 `max(2, 3, 1) = 3` 秒。

<strong>示例 2：</strong>

<strong>输入：</strong> mountainHeight = 10, workerTimes = [3,2,2,4]

<strong>输出：</strong> 12

<strong>解释：</strong>

- 工人 0 将高度降低 2，花费 `workerTimes[0] + workerTimes[0] * 2 = 9` 秒。

- 工人 1 将高度降低 3，花费 `workerTimes[1] + workerTimes[1] * 2 + workerTimes[1] * 3 = 12` 秒。

- 工人 2 将高度降低 3，花费 `workerTimes[2] + workerTimes[2] * 2 + workerTimes[2] * 3 = 12` 秒。

- 工人 3 将高度降低 2，花费 `workerTimes[3] + workerTimes[3] * 2 = 12` 秒。

所需的最少时间为 `max(9, 12, 12, 12) = 12` 秒。

<strong>示例 3：</strong>

<strong>输入：</strong> mountainHeight = 5, workerTimes = [1]

<strong>输出：</strong> 15

<strong>解释：</strong>

这个示例中只有一个工人，所以答案是 `workerTimes[0] + workerTimes[0] * 2 + workerTimes[0] * 3 + workerTimes[0] * 4 + workerTimes[0] * 5 = 15` 秒。

<strong>提示：</strong>

- `1 <= mountainHeight <= 10⁵`

- `1 <= workerTimes.length <= 10⁴`

- `1 <= workerTimes[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**移山所需的最少秒数**。它被标记为「贪心、数组、数学、二分查找」，难度为「中等」。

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
import math
from typing import List

class Solution:
    def minNumberOfSeconds(self, mountainHeight: int, workerTimes: List[int]) -> int:
        def cap(w, T):
            if T < w:
                return 0
            x = int((math.isqrt(1 + 8 * T // w) - 1) // 2)
            while w * x * (x + 1) // 2 > T:
                x -= 1
            while w * (x + 1) * (x + 2) // 2 <= T:
                x += 1
            return x

        lo, hi = 0, max(workerTimes) * mountainHeight * (mountainHeight + 1) // 2
        while lo < hi:
            mid = (lo + hi) // 2
            if sum(cap(w, mid) for w in workerTimes) >= mountainHeight:
                hi = mid
            else:
                lo = mid + 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 10 行：`while w * x * (x + 1) // 2 > T:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return 0`；第 14 行 `return x` |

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
    A["读题：移山所需的最少秒数"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

