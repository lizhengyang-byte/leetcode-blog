---
title: "3733. 完成所有送货任务的最少时间"
problem_id: "3733"
slug: "minimum-time-to-complete-all-deliveries"
difficulty: "中等"
category: "二分查找"
tags: ["数学", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-time-to-complete-all-deliveries/"
generated: "2026-12-05"
---

# 3733. 完成所有送货任务的最少时间

> **难度**：中等　**主题**：数学 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-time-to-complete-all-deliveries/)

## 一、题意与约束

给你两个大小为 2 的整数数组：`d = [d<sub>1</sub>, d<sub>2</sub>]` 和 `r = [r<sub>1</sub>, r<sub>2</sub>]`。

两架送货无人机负责完成特定数量的送货任务。无人机 `i` 必须完成 `d<sub>i</sub>` 次送货。

每次送货花费 <strong>正好</strong>一小时，并且在任何给定小时内 <strong>只有一架</strong>无人机可以送货。

此外，两架无人机都需要在特定时间间隔进行充电，在此期间它们不能送货。无人机 `i` 必须每 `r<sub>i</sub>` 小时充电一次（即在 `r<sub>i</sub>` 的倍数小时进行充电）。

返回完成所有送货所需的 <strong>最小</strong>总时间（以小时为单位）的整数。

<strong>示例 1:</strong>

<strong>输入:</strong> d = [3,1], r = [2,3]

<strong>输出:</strong> 5

<strong>解释:</strong>

- 第一架无人机在第 1、3、5 小时送货（在第 2、4 小时充电）。

- 第二架无人机在第 2 小时送货（在第 3 小时充电）。

<strong>示例 2:</strong>

<strong>输入:</strong> d = [1,3], r = [2,2]

<strong>输出:</strong> 7

<strong>解释:</strong>

- 第一架无人机在第 3 小时送货（在第 2、4、6 小时充电）。

- 第二架无人机在第 1、5、7 小时送货（在第 2、4、6 小时充电）。

<strong>示例 3:</strong>

<strong>输入:</strong> d = [2,1], r = [3,4]

<strong>输出:</strong> 3

<strong>解释:</strong>

- 第一架无人机在第 1、2 小时送货（在第 3 小时充电）。

- 第二架无人机在第 3 小时送货。

<strong>提示:</strong>

- `d = [d<sub>1</sub>, d<sub>2</sub>]`

- `1 <= d<sub>i</sub><= 10⁹`

- `r = [r<sub>1</sub>, r<sub>2</sub>]`

- `2 <= r<sub>i</sub><= 3 * 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**完成所有送货任务的最少时间**。它被标记为「数学、二分查找」，难度为「中等」。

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
import math

class Solution:
    def minimumTime(self, d: List[int], r: List[int]) -> int:
        lcm = r[0] * r[1] // math.gcd(r[0], r[1])

        def ok(T: int) -> bool:
            return (T - T // r[0] >= d[0] and T - T // r[1] >= d[1]
                    and T - T // lcm >= d[0] + d[1])

        lo, hi = 0, 10**18
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 13 行：`while lo < hi:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `return (T - T // r[0] >= d[0] and T - T // r[1] >= d[1]`；第 19 行 `return lo` |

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
    A["读题：完成所有送货任务的最少时间"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

