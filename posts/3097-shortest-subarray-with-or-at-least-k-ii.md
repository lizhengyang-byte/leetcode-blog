---
title: "3097. 或值至少为 K 的最短子数组 II"
problem_id: "3097"
slug: "shortest-subarray-with-or-at-least-k-ii"
difficulty: "中等"
category: "滑动窗口"
tags: ["位运算", "数组", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/shortest-subarray-with-or-at-least-k-ii/"
generated: "2026-12-05"
---

# 3097. 或值至少为 K 的最短子数组 II

> **难度**：中等　**主题**：位运算 · 数组 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/shortest-subarray-with-or-at-least-k-ii/)

## 一、题意与约束

给你一个 <strong>非负</strong> 整数数组 `nums` 和一个整数 `k` 。

如果一个数组中所有元素的按位或运算 `OR` 的值 <strong>至少</strong> 为 `k` ，那么我们称这个数组是 <strong>特别的</strong> 。

请你返回 `nums` 中 <strong>最短特别非空</strong> 子数组的长度，如果特别子数组不存在，那么返回 `-1` 。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,2,3], k = 2

<strong>输出：</strong>1

<strong>解释：</strong>

子数组 `[3]` 的按位 `OR` 值为 `3` ，所以我们返回 `1` 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [2,1,8], k = 10

<strong>输出：</strong>3

<strong>解释：</strong>

子数组 `[2,1,8]` 的按位 `OR` 值为 `11` ，所以我们返回 `3` 。

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [1,2], k = 0

<strong>输出：</strong>1

<strong>解释：</strong>

子数组 `[1]` 的按位 `OR` 值为 `1` ，所以我们返回 `1` 。

<strong>提示：</strong>

- `1 <= nums.length <= 2 * 10⁵`

- `0 <= nums[i] <= 10⁹`

- `0 <= k <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**或值至少为 K 的最短子数组 II**。它被标记为「位运算、数组、滑动窗口」，难度为「中等」。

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
    def minimumSubarrayLength(self, nums: List[int], k: int) -> int:
        if k == 0:
            return 1
        bits = [0] * 31
        ans = 10 ** 9
        l = 0

        def cur_or():
            v = 0
            for b in range(31):
                if bits[b]:
                    v |= 1 << b
            return v

        for r, x in enumerate(nums):
            for b in range(31):
                if x >> b & 1:
                    bits[b] += 1
            while cur_or() >= k:
                ans = min(ans, r - l + 1)
                for b in range(31):
                    if nums[l] >> b & 1:
                        bits[b] -= 1
                l += 1
        return ans if ans < 10 ** 9 else -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 14 行：`for b in range(31):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return 1`；第 17 行 `return v` |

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
    A["读题：或值至少为 K 的最短子数组 II"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

