---
title: "3439. 重新安排会议得到最多空余时间 I"
problem_id: "3439"
slug: "reschedule-meetings-for-maximum-free-time-i"
difficulty: "中等"
category: "滑动窗口"
tags: ["贪心", "数组", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/reschedule-meetings-for-maximum-free-time-i/"
generated: "2026-12-04"
---

# 3439. 重新安排会议得到最多空余时间 I

> **难度**：中等　**主题**：贪心 · 数组 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/reschedule-meetings-for-maximum-free-time-i/)

## 一、题意与约束

给你一个整数 `eventTime` 表示一个活动的总时长，这个活动开始于 `t = 0` ，结束于 `t = eventTime` 。

同时给你两个长度为 `n` 的整数数组 `startTime` 和 `endTime` 。它们表示这次活动中 `n` 个时间 <strong>没有重叠</strong> 的会议，其中第 `i` 个会议的时间为 `[startTime[i], endTime[i]]` 。

你可以重新安排 <strong>至多</strong> `k` 个会议，安排的规则是将会议时间平移，且保持原来的 <strong>会议时长</strong> ，你的目的是移动会议后 <strong>最大化</strong> 相邻两个会议之间的 <strong>最长</strong> 连续空余时间。

移动前后所有会议之间的 <strong>相对</strong> 顺序需要保持不变，而且会议时间也需要保持互不重叠。

请你返回重新安排会议以后，可以得到的 <strong>最大</strong> 空余时间。

<strong>注意</strong>，会议 <strong>不能</strong> 安排到整个活动的时间以外。

<strong>示例 1：</strong>

<strong>输入：</strong>eventTime = 5, k = 1, startTime = [1,3], endTime = [2,5]

<strong>输出：</strong>2

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/12/21/example0_rescheduled.png)

将 `[1, 2]` 的会议安排到 `[2, 3]` ，得到空余时间 `[0, 2]` 。

<strong>示例 2：</strong>

<strong>输入：</strong>eventTime = 10, k = 1, startTime = [0,2,9], endTime = [1,4,10]

<strong>输出：</strong>6

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/12/21/example1_rescheduled.png)

将 `[2, 4]` 的会议安排到 `[1, 3]` ，得到空余时间 `[3, 9]` 。

<strong>示例 3：</strong>

<strong>输入：</strong>eventTime = 5, k = 2, startTime = [0,1,2,3,4], endTime = [1,2,3,4,5]

<strong>输出：</strong>0

<strong>解释：</strong>

活动中的所有时间都被会议安排满了。

<strong>提示：</strong>

- `1 <= eventTime <= 10⁹`

- `n == startTime.length == endTime.length`

- `2 <= n <= 10⁵`

- `1 <= k <= n`

- `0 <= startTime[i] < endTime[i] <= eventTime`

- `endTime[i] <= startTime[i + 1]` 其中 `i` 在范围 `[0, n - 2]` 之间。

## 二、思考过程

先抓住题目的对象与目标：**重新安排会议得到最多空余时间 I**。它被标记为「贪心、数组、滑动窗口」，难度为「中等」。

第一层思考：区间答案只依赖窗口内部状态。左右端点都单调向右，扩张时加入一个元素，收缩时移除一个元素，避免每次重算整个区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **滑动窗口**。形式化建模如下：

窗口记为半开区间 $[l,r)$，维护不变量 $I(l,r)$。扩张时 $r\leftarrow r+1$，收缩时 $l\leftarrow l+1$。由于两个指针单调不减，总移动次数满足
$$\sum \Delta l+\sum \Delta r\le 2n,$$
因此整体是线性的。

![滑动窗口结构示意图](../assets/diagrams/window.svg)

*图：双指针窗口：左右端点单调右移。*

## 四、算法设计

1. 初始化左右指针与窗口状态
2. 右端扩张
3. 不合法时左端收缩
4. 每个合法窗口更新答案

## 五、代码实现

```python3

from typing import List

class Solution:
    def maxFreeTime(self, eventTime: int, k: int, startTime: List[int], endTime: List[int]) -> int:
        n = len(startTime)
        gaps = [startTime[0]]
        for i in range(1, n):
            gaps.append(startTime[i] - endTime[i - 1])
        gaps.append(eventTime - endTime[-1])
        w = min(k + 1, len(gaps))
        cur = sum(gaps[:w])
        best = cur
        for i in range(w, len(gaps)):
            cur += gaps[i] - gaps[i - w]
            best = max(best, cur)
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 8 行：`for i in range(1, n):` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return best` |

代码的骨架是“维护 滑动窗口 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

扩张保持“候选窗口”性质，收缩移除不再可行的左端；两指针单调，故不遗漏任何合法区间。

## 八、复杂度分析

- **时间**：O(n)（左右指针各单调移动一次）
- **空间**：O(1) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 窗口收缩的停止条件
- 空窗口是否合法
- 重复元素对窗口状态的影响

## 十、算法地图

```mermaid
flowchart LR
    A["读题：重新安排会议得到最多空余时间 I"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

