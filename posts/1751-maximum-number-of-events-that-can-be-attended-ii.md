---
title: "1751. 最多可以参加的会议数目 II"
problem_id: "1751"
slug: "maximum-number-of-events-that-can-be-attended-ii"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "二分查找", "动态规划", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-number-of-events-that-can-be-attended-ii/"
generated: "2026-12-05"
---

# 1751. 最多可以参加的会议数目 II

> **难度**：困难　**主题**：数组 · 二分查找 · 动态规划 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-number-of-events-that-can-be-attended-ii/)

## 一、题意与约束

给你一个 `events` 数组，其中 `events[i] = [startDay<sub>i</sub>, endDay<sub>i</sub>, value<sub>i</sub>]` ，表示第 `i` 个会议在 `startDay<sub>i</sub>`<sub></sub>天开始，第 `endDay<sub>i</sub>` 天结束，如果你参加这个会议，你能得到价值 `value<sub>i</sub>` 。同时给你一个整数 `k` 表示你能参加的最多会议数目。

你同一时间只能参加一个会议。如果你选择参加某个会议，那么你必须 <strong>完整</strong> 地参加完这个会议。会议结束日期是包含在会议内的，也就是说你不能同时参加一个开始日期与另一个结束日期相同的两个会议。

请你返回能得到的会议价值 <strong>最大和</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/02/06/screenshot-2021-01-11-at-60048-pm.png)

```
输入：events = [[1,2,4],[3,4,3],[2,3,1]], k = 2
输出：7
解释：选择绿色的活动会议 0 和 1，得到总价值和为 4 + 3 = 7 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/02/06/screenshot-2021-01-11-at-60150-pm.png)

```
输入：events = [[1,2,4],[3,4,3],[2,3,10]], k = 2
输出：10
解释：参加会议 2 ，得到价值和为 10 。
你没法再参加别的会议了，因为跟会议 2 有重叠。你 不 需要参加满 k 个会议。
```

<strong>示例 3：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/02/06/screenshot-2021-01-11-at-60703-pm.png)

</strong>

```
输入：events = [[1,1,1],[2,2,2],[3,3,3],[4,4,4]], k = 3
输出：9
解释：尽管会议互不重叠，你只能参加 3 个会议，所以选择价值最大的 3 个会议。
```

<strong>提示：</strong>

- `1 <= k <= events.length`

- `1 <= k * events.length <= 10⁶`

- `1 <= startDay<sub>i</sub><= endDay<sub>i</sub><= 10⁹`

- `1 <= value<sub>i</sub><= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**最多可以参加的会议数目 II**。它被标记为「数组、二分查找、动态规划、排序」，难度为「困难」。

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
    def maxValue(self, events, k):
        import bisect
        events.sort(key=lambda e: e[1])
        ends = [e[1] for e in events]
        n = len(events)
        # dp[i][j]: best using first i events, at most j
        prev = [0] * (n + 1)
        for j in range(1, k + 1):
            cur = [0] * (n + 1)
            for i in range(1, n + 1):
                start, end, val = events[i - 1]
                p = bisect.bisect_right(ends, start - 1, 0, i - 1)
                cur[i] = max(cur[i - 1], prev[p] + val)
            prev = cur
        return prev[n]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`ends = [e[1] for e in events]` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 16 行 `return prev[n]` |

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
    A["读题：最多可以参加的会议数目 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

