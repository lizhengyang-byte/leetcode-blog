---
title: "3589. 计数质数间隔平衡子数组"
problem_id: "3589"
slug: "count-prime-gap-balanced-subarrays"
difficulty: "中等"
category: "滑动窗口"
tags: ["队列", "数组", "数学", "数论", "滑动窗口", "Monotonic Queue"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-prime-gap-balanced-subarrays/"
generated: "2026-12-04"
---

# 3589. 计数质数间隔平衡子数组

> **难度**：中等　**主题**：队列 · 数组 · 数学 · 数论 · 滑动窗口 · Monotonic Queue　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-prime-gap-balanced-subarrays/)

## 一、题意与约束

给定一个整数数组 `nums` 和一个整数 `k`。

<strong>子数组</strong> 被称为 <strong>质数间隔平衡</strong>，如果：

- 其包含 <strong>至少两个质数</strong>，并且

- 该 <strong>子数组</strong> 中 <strong>最大</strong> 和 <strong>最小</strong> 质数的差小于或等于 `k`。

返回 `nums` 中质数间隔平衡子数组的数量。

<strong>注意：</strong>

- <strong>子数组</strong> 是数组中连续的 <strong>非空</strong> 元素序列。

- 质数是大于 1 的自然数，它只有两个因数，即 1 和它本身。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,2,3], k = 1

<strong>输出：</strong>2

<strong>解释：</strong>

质数间隔平衡子数组有：

- `[2,3]`：包含 2 个质数（2 和 3），最大值 - 最小值 = `3 - 2 = 1 <= k`。

- `[1,2,3]`：包含 2 个质数（2 和 3）最大值 - 最小值 = `3 - 2 = 1 <= k`。

因此，答案为 2。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [2,3,5,7], k = 3

<strong>输出：</strong>4

<strong>解释：</strong>

质数间隔平衡子数组有：

- `[2,3]`：包含 2 个质数（2 和 3），最大值 - 最小值 = `3 - 2 = 1 <= k`.

- `[2,3,5]`：包含 3 个质数（2，3 和 5），最大值 - 最小值 = `5 - 2 = 3 <= k`.

- `[3,5]`：包含 2 个质数（3 和 5），最大值 - 最小值 = `5 - 3 = 2 <= k`.

- `[5,7]`：包含 2 个质数（5 和 7），最大值 - 最小值 = `7 - 5 = 2 <= k`.

因此，答案为 4。

<strong>提示：</strong>

- `1 <= nums.length <= 5 * 10⁴`

- `1 <= nums[i] <= 5 * 10⁴`

- `0 <= k <= 5 * 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**计数质数间隔平衡子数组**。它被标记为「队列、数组、数学、数论」，难度为「中等」。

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
    def primeSubarray(self, nums: List[int], k: int) -> int:
        mx = max(nums) if nums else 0
        isp = [True] * (mx + 1)
        if mx >= 0:
            isp[0] = False
        if mx >= 1:
            isp[1] = False
        for i in range(2, int(mx ** 0.5) + 1):
            if isp[i]:
                for j in range(i * i, mx + 1, i):
                    isp[j] = False
        P = [i for i, x in enumerate(nums) if isp[x]]
        V = [nums[i] for i in P]
        m = len(P)
        n = len(nums)
        if m < 2:
            return 0
        left = [P[a] - (P[a - 1] if a > 0 else -1) for a in range(m)]
        right = [(P[b + 1] if b + 1 < m else n) - P[b] for b in range(m)]
        maxd = deque()
        mind = deque()
        l = 0
        sumleft = 0
        ans = 0
        for b in range(m):
            while maxd and V[maxd[-1]] <= V[b]:
                maxd.pop()
            maxd.append(b)
            while mind and V[mind[-1]] >= V[b]:
                mind.pop()
            mind.append(b)
            while V[maxd[0]] - V[mind[0]] > k:
                if maxd[0] == l:
                    maxd.popleft()
                if mind[0] == l:
                    mind.popleft()
                if l <= b - 1:
                    sumleft -= left[l]
                l += 1
            if b >= 1:
                sumleft += left[b - 1]
                ans += right[b] * sumleft
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 12 行：`for i in range(2, int(mx ** 0.5) + 1):` |
| 分支 | 12 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 21 行 `return 0`；第 47 行 `return ans` |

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
    A["读题：计数质数间隔平衡子数组"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

