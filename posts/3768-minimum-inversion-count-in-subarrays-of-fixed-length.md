---
title: "3768. 固定长度子数组中的最小逆序对数目"
problem_id: "3768"
slug: "minimum-inversion-count-in-subarrays-of-fixed-length"
difficulty: "困难"
category: "滑动窗口"
tags: ["线段树", "数组", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-inversion-count-in-subarrays-of-fixed-length/"
generated: "2026-12-05"
---

# 3768. 固定长度子数组中的最小逆序对数目

> **难度**：困难　**主题**：线段树 · 数组 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-inversion-count-in-subarrays-of-fixed-length/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `k`。

<strong>逆序对</strong> 是指 `nums` 中满足 `i < j` 且 `nums[i] > nums[j]` 的一对下标 `(i, j)`。

<strong>子数组</strong> 的 <strong>逆序对数量</strong> 是指该子数组内逆序对的个数。

返回 `nums` 中所有长度为 `k` 的 <strong>子数组</strong> 中的 <strong>最小</strong> 逆序对数量。

<strong>子数组</strong> 是数组中一个连续的非空元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [3,1,2,5,4], k = 3

<strong>输出：</strong>0

<strong>解释：</strong>

我们考虑所有长度为 `k = 3` 的子数组（下面的下标是相对于每个子数组而言的）：

- `[3, 1, 2]` 有 2 个逆序对：`(0, 1)` 和 `(0, 2)`。

- `[1, 2, 5]` 有 0 个逆序对。

- `[2, 5, 4]` 有 1 个逆序对：`(1, 2)`。

所有长度为 `3` 的子数组中，最小的逆序对数量是 0，由子数组 `[1, 2, 5]` 获得。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [5,3,2,1], k = 4

<strong>输出：</strong>6

<strong>解释：</strong>

只有一个长度为 `k = 4` 的子数组：`[5, 3, 2, 1]`。

在该子数组中，逆序对为：`(0, 1)`, `(0, 2)`, `(0, 3)`, `(1, 2)`, `(1, 3)`, 和 `(2, 3)`。

逆序对总数为 6，因此最小逆序对数量是 6。

<strong>示例 3：</strong>

<strong>输入：</strong>nums = [2,1], k = 1

<strong>输出：</strong>0

<strong>解释：</strong>

所有长度为 `k = 1` 的子数组只包含一个元素，因此不可能存在逆序对。

因此最小逆序对数量为 0。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `1 <= k <= n`

## 二、思考过程

先抓住题目的对象与目标：**固定长度子数组中的最小逆序对数目**。它被标记为「线段树、数组、滑动窗口」，难度为「困难」。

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
    def minInversionCount(self, nums: List[int], k: int) -> int:
        n = len(nums)
        vals = sorted(set(nums))
        m = len(vals)
        pos = {v: i + 1 for i, v in enumerate(vals)}
        cnt = [0] * (m + 1)
        def add(i, v):
            while i <= m:
                cnt[i] += v
                i += i & (-i)
        def qry(i):
            s = 0
            while i > 0:
                s += cnt[i]
                i -= i & (-i)
            return s
        cur = 0
        for i in range(k):
            v = pos[nums[i]]
            cur += (i - qry(v))
            add(v, 1)
        best = cur
        for i in range(k, n):
            out = pos[nums[i - k]]
            add(out, -1)
            cur -= qry(out - 1)
            v = pos[nums[i]]
            cur += (k - 1 - qry(v))
            add(v, 1)
            if cur < best:
                best = cur
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 7 行：`pos = {v: i + 1 for i, v in enumerate(vals)}` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 18 行 `return s`；第 34 行 `return best` |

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
    A["读题：固定长度子数组中的最小逆序对数目"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

