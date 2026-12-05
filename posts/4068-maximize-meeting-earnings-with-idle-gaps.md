---
title: "4068. 考虑空闲时间的会议最大收益"
problem_id: "4068"
slug: "maximize-meeting-earnings-with-idle-gaps"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "二分查找", "动态规划", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-meeting-earnings-with-idle-gaps/"
generated: "2026-12-05"
---

# 4068. 考虑空闲时间的会议最大收益

> **难度**：困难　**主题**：数组 · 二分查找 · 动态规划 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-meeting-earnings-with-idle-gaps/)

## 一、题意与约束

给你一个二维整数数组 `meetings`，其中 `meetings[i] = [start<sub>i</sub>, end<sub>i</sub>, revenue<sub>i</sub>]` 表示一场会议从时间 `start<sub>i</sub>` 开始，在时间 `end<sub>i</sub>` 结束，并可获得 `revenue<sub>i</sub>` 的收益。

所有会议均采用 <strong>左闭右开区间</strong> `[start, end)` 表示，因此仅在端点处相接的会议<strong>不视为</strong>重叠。

你可以选择任意一个会议 <strong>非空子集</strong> ，所选会议两两不重叠。每选择一场会议，你都可以获得该会议对应的收益。

将所选会议按照 <strong>开始时间递增</strong>的顺序排列。对于该顺序中每一对相邻会议，你还可以根据它们之间的空闲时间获得额外收益，每单位空闲时间获得 1 单位收益。空闲时间等于后一场会议的开始时间减去前一场会议的结束时间。

最早一场所选会议开始之前，以及最晚一场所选会议结束之后的空闲时间不会产生收益。如果只选择一场会议，则不会获得任何空闲时间收益。

返回可以获得的 <strong>最大总收益</strong>。

数组的<strong>子集</strong>是从数组中选择若干元素得到的集合。

<strong>示例 1：</strong>

<strong>输入：</strong> meetings = [[2,5,4],[6,8,3]]

<strong>输出：</strong> 8

<strong>解释：</strong>

- 选择两场会议。它们互不重叠，会议收益为 `4 + 3 = 7`。

- 第一场会议在时间 5 结束，第二场会议在时间 6 开始，因此中间的空闲时间可额外获得 `6 - 5 = 1` 单位收益。

- 最大总收益为 `7 + 1 = 8`。

<strong>示例 2：</strong>

<strong>输入：</strong> meetings = [[3,5,4],[4,7,8],[8,10,3]]

<strong>输出：</strong> 12

<strong>解释：</strong>

- 选择下标为 1 和 2 的会议。它们互不重叠，会议收益为 `8 + 3 = 11`。

- 按时间顺序，这两场会议分别从时间 4 到 7、从时间 8 到 10。中间的空闲时间可额外获得 `8 - 7 = 1` 单位收益。

- 最大总收益为 `11 + 1 = 12`。

<strong>示例 3：</strong>

<strong>输入：</strong> meetings = [[1,2,2],[4,5,2],[7,9,3]]

<strong>输出：</strong> 11

<strong>解释：</strong>

- 选择全部三场会议。它们互不重叠，会议收益为 `2 + 2 + 3 = 7`。

- 从时间 2 到 4 的空闲时间可额外获得 `4 - 2 = 2` 单位收益。

- 从时间 5 到 7 的空闲时间可额外获得 `7 - 5 = 2` 单位收益。

- 最大总收益为 `7 + 2 + 2 = 11`。

### <strong>提示</strong>

- `1 <= meetings.length <= 10⁵`

- `meetings[i] = [start<sub>i</sub>, end<sub>i</sub>, revenue<sub>i</sub>]`

- `0 <= start<sub>i</sub>< end<sub>i</sub><= 10⁹`

- `1 <= revenue<sub>i</sub><= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**考虑空闲时间的会议最大收益**。它被标记为「数组、二分查找、动态规划、排序」，难度为「困难」。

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

import heapq
class Solution:
    def maxEarnings(self, meetings: List[List[int]]) -> int:
        ms = sorted(meetings)
        heap = []
        best = None
        ans = 0
        for s, e, r in ms:
            while heap and heap[0][0] <= s:
                end, val = heapq.heappop(heap)
                if best is None or val > best:
                    best = val
            cur = r if best is None else r + s + best
            heapq.heappush(heap, (e, cur - e))
            if cur > ans:
                ans = cur
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 9 行：`for s, e, r in ms:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 18 行 `return ans` |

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
    A["读题：考虑空闲时间的会议最大收益"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

