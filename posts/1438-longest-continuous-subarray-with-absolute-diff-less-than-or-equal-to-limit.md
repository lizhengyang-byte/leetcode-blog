---
title: "1438. 绝对差不超过限制的最长连续子数组"
problem_id: "1438"
slug: "longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit"
difficulty: "中等"
category: "滑动窗口"
tags: ["队列", "数组", "有序集合", "滑动窗口", "Monotonic Queue", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/"
generated: "2026-12-05"
---

# 1438. 绝对差不超过限制的最长连续子数组

> **难度**：中等　**主题**：队列 · 数组 · 有序集合 · 滑动窗口 · Monotonic Queue · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `limit`。

请你返回 <strong>最长非空子数组</strong>的长度，要求该 <strong>子数组</strong>中 <strong>任意两个元素</strong>之间的差的 <strong>绝对值</strong>都 <strong>小于或等于</strong> `limit`。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [8,2,4,7], limit = 4

<strong>输出：</strong> 2

<strong>解释：</strong>

检查所有子数组，计算每个子数组中任意两个元素之间的最大绝对差：

`[8]` 的最大绝对差为 `|8-8| = 0 <= 4`。

`[8,2]` 的最大绝对差为 `|8-2| = 6 > 4`。

`[8,2,4]` 的最大绝对差为 `|8-2| = 6 > 4`。

`[8,2,4,7]` 的最大绝对差为 `|8-2| = 6 > 4`。

`[2]` 的最大绝对差为 `|2-2| = 0 <= 4`。

`[2,4]` 的最大绝对差为 `|4-2| = 2 <= 4`。

`[2,4,7]` 的最大绝对差为 `|7-2| = 5 > 4`。注意，元素对 `(2, 7)` 并不相邻，但仍然需要进行比较。

`[4]` 的最大绝对差为 `|4-4| = 0 <= 4`。

`[4,7]` 的最大绝对差为 `|7-4| = 3 <= 4`。

`[7]` 的最大绝对差为 `|7-7| = 0 <= 4`。

因此，最长子数组的长度为 2。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [10,1,2,4,7,2], limit = 5

<strong>输出：</strong> 4

<strong>解释：</strong>

子数组 `[2,4,7,2]` 满足条件，因为其中任意两个元素之间的绝对差都不超过 `5`，最大绝对差为 `|7-2| = 5`。

该子数组无法向左扩展，因为 `[1,2,4,7,2]` 包含元素对 `(1, 7)`，其绝对差为 `|7-1| = 6 > 5`。因此，最长子数组的长度为 4。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [4,2,2,2,4,4,2,2], limit = 0

<strong>输出：</strong> 3

<strong>解释：</strong>

由于 `limit = 0`，子数组中任意两个元素都必须相等，因此只有由相同元素连续组成的子数组才满足条件。

满足条件的最长子数组为 `[2,2,2]`，长度为 3。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `0 <= limit <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**绝对差不超过限制的最长连续子数组**。它被标记为「队列、数组、有序集合、滑动窗口」，难度为「中等」。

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
class Solution:
    def longestSubarray(self, nums, limit):
        from collections import deque
        n = len(nums)
        maxd = deque()
        mind = deque()
        left = 0
        best = 0
        for right in range(n):
            while maxd and nums[maxd[-1]] <= nums[right]:
                maxd.pop()
            maxd.append(right)
            while mind and nums[mind[-1]] >= nums[right]:
                mind.pop()
            mind.append(right)
            while nums[maxd[0]] - nums[mind[0]] > limit:
                if maxd[0] == left:
                    maxd.popleft()
                if mind[0] == left:
                    mind.popleft()
                left += 1
            best = max(best, right - left + 1)
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 9 行：`for right in range(n):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 23 行 `return best` |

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
    A["读题：绝对差不超过限制的最长连续子数组"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

