---
title: "3635. 最早完成陆地和水上游乐设施的时间 II"
problem_id: "3635"
slug: "earliest-finish-time-for-land-and-water-rides-ii"
difficulty: "中等"
category: "二分查找"
tags: ["贪心", "数组", "双指针", "二分查找", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/earliest-finish-time-for-land-and-water-rides-ii/"
generated: "2026-12-05"
---

# 3635. 最早完成陆地和水上游乐设施的时间 II

> **难度**：中等　**主题**：贪心 · 数组 · 双指针 · 二分查找 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/earliest-finish-time-for-land-and-water-rides-ii/)

## 一、题意与约束

给你两种类别的游乐园项目：<strong>陆地游乐设施</strong>和 <strong>水上游乐设施</strong>。

- <strong>陆地游乐设施</strong>

- `landStartTime[i]` – 第 `i` 个陆地游乐设施最早可以开始的时间。

- `landDuration[i]` – 第 `i` 个陆地游乐设施持续的时间。

- <strong>水上游乐设施</strong>

- `waterStartTime[j]` – 第 `j` 个水上游乐设施最早可以开始的时间。

- `waterDuration[j]` – 第 `j` 个水上游乐设施持续的时间。

一位游客必须从 <strong>每个</strong>类别中体验 <strong>恰好</strong><strong>一个</strong>游乐设施，顺序 <strong>不限</strong>。

- 游乐设施可以在其开放时间开始，或 <strong>之后任意时间</strong>开始。

- 如果一个游乐设施在时间 `t` 开始，它将在时间 `t + duration` 结束。

- 完成一个游乐设施后，游客可以立即乘坐另一个（如果它已经开放），或者等待它开放。

返回游客完成这两个游乐设施的 <strong>最早可能时间</strong>。

<strong>示例 1:</strong>

<strong>输入：</strong>landStartTime = [2,8], landDuration = [4,1], waterStartTime = [6], waterDuration = [3]

<strong>输出：</strong>9

<strong>解释：</strong>

- 方案 A（陆地游乐设施 0 → 水上游乐设施 0）：

- 在时间 `landStartTime[0] = 2` 开始陆地游乐设施 0。在 `2 + landDuration[0] = 6` 结束。

- 水上游乐设施 0 在时间 `waterStartTime[0] = 6` 开放。立即在时间 `6` 开始，在 `6 + waterDuration[0] = 9` 结束。

- 方案 B（水上游乐设施 0 → 陆地游乐设施 1）：

- 在时间 `waterStartTime[0] = 6` 开始水上游乐设施 0。在 `6 + waterDuration[0] = 9` 结束。

- 陆地游乐设施 1 在 `landStartTime[1] = 8` 开放。在时间 `9` 开始，在 `9 + landDuration[1] = 10` 结束。

- 方案 C（陆地游乐设施 1 → 水上游乐设施 0）：

- 在时间 `landStartTime[1] = 8` 开始陆地游乐设施 1。在 `8 + landDuration[1] = 9` 结束。

- 水上游乐设施 0 在 `waterStartTime[0] = 6` 开放。在时间 `9` 开始，在 `9 + waterDuration[0] = 12` 结束。

- 方案 D（水上游乐设施 0 → 陆地游乐设施 0）：

- 在时间 `waterStartTime[0] = 6` 开始水上游乐设施 0。在 `6 + waterDuration[0] = 9` 结束。

- 陆地游乐设施 0 在 `landStartTime[0] = 2` 开放。在时间 `9` 开始，在 `9 + landDuration[0] = 13` 结束。

方案 A 提供了最早的结束时间 9。

<strong>示例 2:</strong>

<strong>输入：</strong>landStartTime = [5], landDuration = [3], waterStartTime = [1], waterDuration = [10]

<strong>输出：</strong>14

<strong>解释：</strong>

- 方案 A（水上游乐设施 0 → 陆地游乐设施 0）：

- 在时间 `waterStartTime[0] = 1` 开始水上游乐设施 0。在 `1 + waterDuration[0] = 11` 结束。

- 陆地游乐设施 0 在 `landStartTime[0] = 5` 开放。立即在时间 `11` 开始，在 `11 + landDuration[0] = 14` 结束。

- 方案 B（陆地游乐设施 0 → 水上游乐设施 0）：

- 在时间 `landStartTime[0] = 5` 开始陆地游乐设施 0。在 `5 + landDuration[0] = 8` 结束。

- 水上游乐设施 0 在 `waterStartTime[0] = 1` 开放。立即在时间 `8` 开始，在 `8 + waterDuration[0] = 18` 结束。

方案 A 提供了最早的结束时间 14。

<strong>提示:</strong>

- `1 <= n, m <= 5 * 10⁴`

- `landStartTime.length == landDuration.length == n`

- `waterStartTime.length == waterDuration.length == m`

- `1 <= landStartTime[i], landDuration[i], waterStartTime[j], waterDuration[j] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**最早完成陆地和水上游乐设施的时间 II**。它被标记为「贪心、数组、双指针、二分查找」，难度为「中等」。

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
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        INF = 10 ** 18
        land = sorted(zip(landStartTime, landDuration))
        water = sorted(zip(waterStartTime, waterDuration))
        lstarts = [s for s, d in land]
        wstarts = [s for s, d in water]
        lm = [INF] * (len(land) + 1)
        for i in range(len(land) - 1, -1, -1):
            lm[i] = min(lm[i + 1], land[i][0] + land[i][1])
        lp = [INF] * (len(land) + 1)
        for i in range(len(land)):
            lp[i + 1] = min(lp[i], land[i][1])
        wm = [INF] * (len(water) + 1)
        for i in range(len(water) - 1, -1, -1):
            wm[i] = min(wm[i + 1], water[i][0] + water[i][1])
        wp = [INF] * (len(water) + 1)
        for i in range(len(water)):
            wp[i + 1] = min(wp[i], water[i][1])
        best = INF
        for s, d in land:
            lf = s + d
            idx = bisect.bisect_left(wstarts, lf)
            if idx < len(water):
                best = min(best, wm[idx])
            if idx > 0:
                best = min(best, lf + wp[idx])
        for s, d in water:
            wf = s + d
            idx = bisect.bisect_left(lstarts, wf)
            if idx < len(land):
                best = min(best, lm[idx])
            if idx > 0:
                best = min(best, wf + lp[idx])
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 7 行：`lstarts = [s for s, d in land]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 36 行 `return best` |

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
    A["读题：最早完成陆地和水上游乐设施的时间 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

