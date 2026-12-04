---
title: "3845. 最大子数组异或值"
problem_id: "3845"
slug: "maximum-subarray-xor-with-bounded-range"
difficulty: "困难"
category: "滑动窗口"
tags: ["位运算", "字典树", "队列", "数组", "前缀和", "滑动窗口", "Monotonic Queue"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-subarray-xor-with-bounded-range/"
generated: "2026-12-04"
---

# 3845. 最大子数组异或值

> **难度**：困难　**主题**：位运算 · 字典树 · 队列 · 数组 · 前缀和 · 滑动窗口 · Monotonic Queue　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-subarray-xor-with-bounded-range/)

## 一、题意与约束

给你一个非负整数数组 `nums` 和一个整数 `k`。

你需要选择 `nums` 的一个 <strong>子数组</strong>，使得该子数组中元素的 <strong>最大值</strong>与 <strong>最小值</strong>之间的差值不超过 `k`。这个子数组的 <strong>值</strong>定义为子数组中所有元素按位异或（XOR）的结果。

返回一个整数，表示所选子数组可能获得的<strong>最大值</strong>。

<strong>子数组</strong>是数组中任意连续、<strong>非空</strong> 的元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [5,4,5,6], k = 2

<strong>输出：</strong> 7

<strong>解释：</strong>

- 选择子数组 `[5,4, 5, 6]`。

- 该子数组中最大值与最小值的差为 `6 - 4 = 2 <= k`。

- 该子数组的值为 `4 XOR 5 XOR 6 = 7`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [5,4,5,6], k = 1

<strong>输出：</strong> 6

<strong>解释：</strong>

- 选择子数组 `[5, 4, 5,6]`。

- 该子数组中最大值与最小值的差为 `6 - 6 = 0 <= k`。

- 该子数组的值为 6。

<strong>提示：</strong>

- `1 <= nums.length <= 4 * 10⁴`

- `0 <= nums[i] < 2¹⁵`

- `0 <= k < 2¹⁵`

## 二、思考过程

先抓住题目的对象与目标：**最大子数组异或值**。它被标记为「位运算、字典树、队列、数组」，难度为「困难」。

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
    def maxXor(self, nums: List[int], k: int) -> int:
        n = len(nums)
        maxnodes = n * 16 + 5
        c0 = [-1] * maxnodes
        c1 = [-1] * maxnodes
        cnt = [0] * maxnodes
        sz = 1
        def insert(x):
            nonlocal sz
            o = 0
            cnt[o] += 1
            for b in range(14, -1, -1):
                bit = (x >> b) & 1
                if bit == 0:
                    if c0[o] == -1:
                        c0[o] = sz; sz += 1
                    o = c0[o]
                else:
                    if c1[o] == -1:
                        c1[o] = sz; sz += 1
                    o = c1[o]
                cnt[o] += 1
        def erase(x):
            o = 0
            cnt[o] -= 1
            for b in range(14, -1, -1):
                bit = (x >> b) & 1
                o = c0[o] if bit == 0 else c1[o]
                cnt[o] -= 1
        def best(x):
            o = 0; v = 0
            for b in range(14, -1, -1):
                bit = (x >> b) & 1
                if bit == 0:
                    t = c1[o]
                    if t != -1 and cnt[t] > 0:
                        v |= 1 << b; o = t
                    else:
                        o = c0[o]
                else:
                    t = c0[o]
                    if t != -1 and cnt[t] > 0:
                        v |= 1 << b; o = t
                    else:
                        o = c1[o]
            return v
        prefs = [0] * (n + 1)
        for i, x in enumerate(nums):
            prefs[i + 1] = prefs[i] ^ x
        dqmax = deque(); dqmin = deque()
        l = 0
        ans = 0
        for r, x in enumerate(nums):
            insert(prefs[r])
            while dqmax and nums[dqmax[-1]] <= x:
                dqmax.pop()
            dqmax.append(r)
            while dqmin and nums[dqmin[-1]] >= x:
                dqmin.pop()
            dqmin.append(r)
            while nums[dqmax[0]] - nums[dqmin[0]] > k:
                erase(prefs[l])
                l += 1
                if dqmax[0] < l: dqmax.popleft()
                if dqmin[0] < l: dqmin.popleft()
            v = best(prefs[r + 1])
            if v > ans: ans = v
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 16 行：`for b in range(14, -1, -1):` |
| 分支 | 14 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 50 行 `return v`；第 72 行 `return ans` |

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
    A["读题：最大子数组异或值"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

