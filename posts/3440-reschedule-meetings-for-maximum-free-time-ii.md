---
title: "3440. 重新安排会议得到最多空余时间 II"
problem_id: "3440"
slug: "reschedule-meetings-for-maximum-free-time-ii"
difficulty: "中等"
category: "回溯与搜索"
tags: ["贪心", "数组", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/reschedule-meetings-for-maximum-free-time-ii/"
generated: "2026-12-05"
---

# 3440. 重新安排会议得到最多空余时间 II

> **难度**：中等　**主题**：贪心 · 数组 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/reschedule-meetings-for-maximum-free-time-ii/)

## 一、题意与约束

给你一个整数 `eventTime` 表示一个活动的总时长，这个活动开始于 `t = 0` ，结束于 `t = eventTime` 。

同时给你两个长度为 `n` 的整数数组 `startTime` 和 `endTime` 。它们表示这次活动中 `n` 个时间 <strong>没有重叠</strong> 的会议，其中第 `i` 个会议的时间为 `[startTime[i], endTime[i]]` 。

你可以重新安排 <strong>至多</strong> 一个会议，安排的规则是将会议时间平移，且保持原来的 <strong>会议时长</strong> ，你的目的是移动会议后 <strong>最大化</strong> <strong>最长</strong> 连续空余时间。

请你返回重新安排会议以后，可以得到的 <strong>最大</strong> 空余时间。

<strong>注意</strong>，会议 <strong>不能</strong> 安排到整个活动的时间以外，且会议之间需要保持互不重叠。

<strong>注意：</strong>重新安排会议以后，会议之间的顺序可以发生改变。

<strong>示例 1：</strong>

<strong>输入：</strong>eventTime = 5, startTime = [1,3], endTime = [2,5]

<strong>输出：</strong>2

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/12/22/example0_rescheduled.png)

将 `[1, 2]` 的会议安排到 `[2, 3]` ，得到空余时间 `[0, 2]` 。

<strong>示例 2：</strong>

<strong>输入：</strong>eventTime = 10, startTime = [0,7,9], endTime = [1,8,10]

<strong>输出：</strong>7

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/12/22/rescheduled_example0.png)

将 `[0, 1]` 的会议安排到 `[8, 9]` ，得到空余时间 `[0, 7]` 。

<strong>示例 3：</strong>

<strong>输入：</strong>eventTime = 10, startTime = [0,3,7,9], endTime = [1,4,8,10]

<strong>输出：</strong>6

<strong>解释：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/01/28/image3.png)

</strong>

将 `[3, 4]` 的会议安排到 `[8, 9]` ，得到空余时间 `[1, 7]` 。

<strong>示例 4：</strong>

<strong>输入：</strong>eventTime = 5, startTime = [0,1,2,3,4], endTime = [1,2,3,4,5]

<strong>输出：</strong>0

<strong>解释：</strong>

活动中的所有时间都被会议安排满了。

<strong>提示：</strong>

- `1 <= eventTime <= 10⁹`

- `n == startTime.length == endTime.length`

- `2 <= n <= 10⁵`

- `0 <= startTime[i] < endTime[i] <= eventTime`

- `endTime[i] <= startTime[i + 1]` 其中 `i` 在范围 `[0, n - 2]` 之间。

## 二、思考过程

先抓住题目的对象与目标：**重新安排会议得到最多空余时间 II**。它被标记为「贪心、数组、枚举」，难度为「中等」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3
from typing import List

class Solution:
    def maxFreeTime(self, eventTime: int, startTime: List[int], endTime: List[int]) -> int:
        n = len(startTime)
        gaps = [startTime[0]]
        for i in range(n - 1):
            gaps.append(startTime[i + 1] - endTime[i])
        gaps.append(eventTime - endTime[-1])
        dur = [endTime[i] - startTime[i] for i in range(n)]
        top = sorted([(g, j) for j, g in enumerate(gaps)], reverse=True)[:3]
        ans = max(gaps)
        for i in range(n):
            excl = {i, i + 1}
            mx = 0
            for g, j in top:
                if j not in excl:
                    mx = g
                    break
            rel = mx >= dur[i]
            ans = max(ans, gaps[i] + gaps[i + 1] + (dur[i] if rel else 0))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 7 行：`for i in range(n - 1):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 22 行 `return ans` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：重新安排会议得到最多空余时间 II"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

