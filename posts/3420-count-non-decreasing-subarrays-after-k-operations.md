---
title: "3420. 统计 K 次操作以内得到非递减子数组的数目"
problem_id: "3420"
slug: "count-non-decreasing-subarrays-after-k-operations"
difficulty: "困难"
category: "滑动窗口"
tags: ["栈", "线段树", "队列", "数组", "滑动窗口", "Monotonic Queue", "单调栈"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-non-decreasing-subarrays-after-k-operations/"
generated: "2026-12-05"
---

# 3420. 统计 K 次操作以内得到非递减子数组的数目

> **难度**：困难　**主题**：栈 · 线段树 · 队列 · 数组 · 滑动窗口 · Monotonic Queue · 单调栈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-non-decreasing-subarrays-after-k-operations/)

## 一、题意与约束

给你一个长度为 `n` 的数组 `nums` 和一个整数 `k` 。

对于 `nums` 中的每一个子数组，你可以对它进行 <strong>至多</strong> `k` 次操作。每次操作中，你可以将子数组中的任意一个元素增加 1 。

<strong>注意</strong> ，每个子数组都是独立的，也就是说你对一个子数组的修改不会保留到另一个子数组中。

请你返回最多 `k` 次操作以内，有多少个子数组可以变成 <strong>非递减</strong> 的。

如果一个数组中的每一个元素都大于等于前一个元素（如果前一个元素存在），那么我们称这个数组是 <strong>非递减</strong> 的。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [6,3,1,2,4,4], k = 7

<strong>输出：</strong>17

<strong>解释：</strong>

`nums` 的所有 21 个子数组中，只有子数组 `[6, 3, 1]` ，`[6, 3, 1, 2]` ，`[6, 3, 1, 2, 4]` 和 `[6, 3, 1, 2, 4, 4]` 无法在 k = 7 次操作以内变为非递减的。所以非递减子数组的数目为 `21 - 4 = 17` 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [6,3,1,3,6], k = 4

<strong>输出：</strong>12

<strong>解释：</strong>

子数组 `[3, 1, 3, 6]` 和 `nums` 中所有小于等于三个元素的子数组中，除了 `[6, 3, 1]` 以外，都可以在 `k` 次操作以内变为非递减子数组。总共有 5 个包含单个元素的子数组，4 个包含两个元素的子数组，除 `[6, 3, 1]` 以外有 2 个包含三个元素的子数组，所以总共有 `1 + 5 + 4 + 2 = 12` 个子数组可以变为非递减的。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `1 <= k <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**统计 K 次操作以内得到非递减子数组的数目**。它被标记为「栈、线段树、队列、数组」，难度为「困难」。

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
from collections import deque

class Solution:
    def countNonDecreasingSubarrays(self, nums: List[int], k: int) -> int:
        dq = deque()
        cost = 0
        ans = 0
        j = len(nums) - 1
        for i in range(len(nums) - 1, -1, -1):
            num = nums[i]
            cnt = 1
            while dq and dq[-1][0] < num:
                v, c = dq.pop()
                cnt += c
                cost += (num - v) * c
            dq.append((num, cnt))
            while cost > k:
                v, c = dq.popleft()
                cost -= v - nums[j]
                j -= 1
                if c > 1:
                    dq.appendleft((v, c - 1))
            ans += j - i + 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 10 行：`for i in range(len(nums) - 1, -1, -1):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 25 行 `return ans` |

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
    A["读题：统计 K 次操作以内得到非递减子数组的数目"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

