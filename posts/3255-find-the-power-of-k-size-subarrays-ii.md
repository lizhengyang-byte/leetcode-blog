---
title: "3255. 长度为 K 的子数组的能量值 II"
problem_id: "3255"
slug: "find-the-power-of-k-size-subarrays-ii"
difficulty: "中等"
category: "滑动窗口"
tags: ["数组", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-power-of-k-size-subarrays-ii/"
generated: "2026-12-04"
---

# 3255. 长度为 K 的子数组的能量值 II

> **难度**：中等　**主题**：数组 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-power-of-k-size-subarrays-ii/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个正整数 `k` 。

一个数组的 <strong>能量值</strong> 定义为：

- 如果 <strong>所有</strong> 元素都是依次 <strong>连续</strong>（即 `nums[i] + 1 = nums[i + 1]`，`i < n`）且 <strong>上升</strong> 的，那么能量值为 <strong>最大</strong> 的元素。

- 否则为 -1 。

你需要求出 `nums` 中所有长度为 `k` 的 子数组 的能量值。

请你返回一个长度为 `n - k + 1` 的整数数组 `results` ，其中 `results[i]` 是子数组 `nums[i..(i + k - 1)]` 的能量值。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,2,3,4,3,2,5], k = 3

<strong>输出：</strong>[3,4,-1,-1,-1]

<strong>解释：</strong>

`nums` 中总共有 5 个长度为 3 的子数组：

- `[1, 2, 3]` 中最大元素为 3 。

- `[2, 3, 4]` 中最大元素为 4 。

- `[3, 4, 3]` 中元素 <strong>不是</strong> 连续的。

- `[4, 3, 2]` 中元素 <strong>不是</strong> 上升的。

- `[3, 2, 5]` 中元素 <strong>不是</strong> 连续的。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [2,2,2,2,2], k = 4

<strong>输出：</strong>[-1,-1]

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [3,2,3,2,3,2], k = 2

<strong>输出：</strong>[-1,3,-1,3,-1]

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁶`

- `1 <= k <= n`

## 二、思考过程

先抓住题目的对象与目标：**长度为 K 的子数组的能量值 II**。它被标记为「数组、滑动窗口」，难度为「中等」。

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
    def resultsArray(self, nums: List[int], k: int) -> List[int]:
        res = []
        streak = 0
        for i, x in enumerate(nums):
            if i == 0 or x == nums[i - 1] + 1:
                streak += 1
            else:
                streak = 1
            if i >= k - 1:
                res.append(x if streak >= k else -1)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`for i, x in enumerate(nums):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 14 行 `return res` |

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
    A["读题：长度为 K 的子数组的能量值 II"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

