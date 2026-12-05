---
title: "2054. 两个最好的不重叠活动"
problem_id: "2054"
slug: "two-best-non-overlapping-events"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "二分查找", "动态规划", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/two-best-non-overlapping-events/"
generated: "2026-12-05"
---

# 2054. 两个最好的不重叠活动

> **难度**：中等　**主题**：数组 · 二分查找 · 动态规划 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/two-best-non-overlapping-events/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的二维整数数组 `events` ，其中 `events[i] = [startTime<sub>i</sub>, endTime<sub>i</sub>, value<sub>i</sub>]` 。第 `i` 个活动开始于 `startTime<sub>i</sub>` ，结束于 `endTime<sub>i</sub>` ，如果你参加这个活动，那么你可以得到价值 `value<sub>i</sub>` 。你 <strong>最多</strong> 可以参加 <strong>两个时间不重叠</strong> 活动，使得它们的价值之和 <strong>最大</strong> 。

请你返回价值之和的 <strong>最大值</strong> 。

注意，活动的开始时间和结束时间是 <strong>包括</strong> 在活动时间内的，也就是说，你不能参加两个活动且它们之一的开始时间等于另一个活动的结束时间。更具体的，如果你参加一个活动，且结束时间为 `t` ，那么下一个活动必须在 `t + 1` 或之后的时间开始。

<strong>示例 1:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/01/03/untitled-diagramdrawio.png)

```
输入：events = [[1,3,2],[4,5,2],[2,4,3]]
输出：4
解释：选择绿色的活动 0 和 1 ，价值之和为 2 + 2 = 4 。
```

<strong>示例 2：</strong>

![Example 1 Diagram](https://assets.leetcode.com/uploads/2026/01/03/2054b.png)

```
输入：events = [[1,3,2],[4,5,2],[1,5,5]]
输出：5
解释：选择活动 2 ，价值和为 5 。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/01/03/2054c.png)

```
输入：events = [[1,5,3],[1,5,1],[6,6,5]]
输出：8
解释：选择活动 0 和 2 ，价值之和为 3 + 5 = 8 。
```

<strong>提示：</strong>

- `2 <= events.length <= 10⁵`

- `events[i].length == 3`

- `1 <= startTime<sub>i</sub><= endTime<sub>i</sub><= 10⁹`

- `1 <= value<sub>i</sub><= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**两个最好的不重叠活动**。它被标记为「数组、二分查找、动态规划、排序」，难度为「中等」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
class Solution:
    def maxTwoEvents(self, events):
        events.sort(key=lambda e:e[1])
        import bisect
        ends=[e[1] for e in events]
        best=0; ans=0; pre=[0]*len(events)
        for i,(s,e,v) in enumerate(events):
            best=max(best,v); pre[i]=best
        for i,(s,e,v) in enumerate(events):
            j=bisect.bisect_left(ends, s)-1
            opt=pre[j] if j>=0 else 0
            ans=max(ans, v+opt)
        return ans
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`ends=[e[1] for e in events]` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 13 行 `return ans` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：两个最好的不重叠活动"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

