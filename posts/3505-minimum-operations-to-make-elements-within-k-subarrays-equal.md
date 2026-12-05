---
title: "3505. 使 K 个子数组内元素相等的最少操作数"
problem_id: "3505"
slug: "minimum-operations-to-make-elements-within-k-subarrays-equal"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "哈希表", "数学", "动态规划", "滑动窗口", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-make-elements-within-k-subarrays-equal/"
generated: "2026-12-05"
---

# 3505. 使 K 个子数组内元素相等的最少操作数

> **难度**：困难　**主题**：数组 · 哈希表 · 数学 · 动态规划 · 滑动窗口 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-make-elements-within-k-subarrays-equal/)

## 一、题意与约束

给你一个整数数组 `nums` 和两个整数 `x` 和 `k`。你可以执行以下操作任意次（<strong>包括零次</strong>）：

- 将 `nums` 中的任意一个元素加 1 或减 1。

返回为了使 `nums` 中<strong>至少</strong>包含 `k` 个长度 <strong>恰好</strong>为 `x` 的<strong>不重叠子数组</strong>（每个子数组中的所有元素都相等）所需要的 <strong>最少</strong> 操作数。

<strong>子数组</strong> 是数组中连续、非空的一段元素。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [5,-2,1,3,7,3,6,4,-1], x = 3, k = 2

<strong>输出：</strong> 8

<strong>解释：</strong>

- 进行 3 次操作，将 `nums[1]` 加 3；进行 2 次操作，将 `nums[3]` 减 2。得到的数组为 `[5, 1, 1, 1, 7, 3, 6, 4, -1]`。

- 进行 1 次操作，将 `nums[5]` 加 1；进行 2 次操作，将 `nums[6]` 减 2。得到的数组为 `[5, 1, 1, 1, 7, 4, 4, 4, -1]`。

- 现在，子数组 `[1, 1, 1]`（下标 1 到 3）和 `[4, 4, 4]`（下标 5 到 7）中的所有元素都相等。总共进行了 8 次操作，因此输出为 8。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [9,-2,-2,-2,1,5], x = 2, k = 2

<strong>输出：</strong> 3

<strong>解释：</strong>

- 进行 3 次操作，将 `nums[4]` 减 3。得到的数组为 `[9, -2, -2, -2, -2, 5]`。

- 现在，子数组 `[-2, -2]`（下标 1 到 2）和 `[-2, -2]`（下标 3 到 4）中的所有元素都相等。总共进行了 3 次操作，因此输出为 3。

<strong>提示：</strong>

- `2 <= nums.length <= 10⁵`

- `-10⁶<= nums[i] <= 10⁶`

- `2 <= x <= nums.length`

- `1 <= k <= 15`

- `2 <= k * x <= nums.length`

## 二、思考过程

先抓住题目的对象与目标：**使 K 个子数组内元素相等的最少操作数**。它被标记为「数组、哈希表、数学、动态规划」，难度为「困难」。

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
from typing import List

class Solution:
    def minOperations(self, nums: List[int], x: int, k: int) -> int:
        vals = sorted(set(nums))
        m = len(vals)
        pos = {v: i + 1 for i, v in enumerate(vals)}
        bitc = [0] * (m + 1)
        bits = [0] * (m + 1)
        topbit = 1 << (m.bit_length() - 1)

        def add(idx, dc, ds):
            while idx <= m:
                bitc[idx] += dc
                bits[idx] += ds
                idx += idx & -idx

        def kth(k):
            idx = 0
            step = topbit
            while step:
                nxt = idx + step
                if nxt <= m and bitc[nxt] < k:
                    idx = nxt
                    k -= bitc[nxt]
                step >>= 1
            return idx + 1

        def presum(idx):
            s = 0
            while idx > 0:
                s += bits[idx]
                idx -= idx & -idx
            return s

        n = len(nums)
        cost = [0] * (n - x + 1)
        total_sum = 0
        for i in range(x):
            v = nums[i]
            p = pos[v]
            add(p, 1, v)
            total_sum += v
        for s in range(n - x + 1):
            if s:
                out = nums[s - 1]
                inn = nums[s + x - 1]
                p = pos[out]
                add(p, -1, -out)
                total_sum -= out
                p = pos[inn]
                add(p, 1, inn)
                total_sum += inn
            idx = kth((x + 1) // 2)
            med = vals[idx - 1]
            cnt_left = 0
            t = idx
            while t > 0:
                cnt_left += bitc[t]
                t -= t & -t
            sum_left = presum(idx)
            cost[s] = med * cnt_left - sum_left + (total_sum - sum_left) - med * (x - cnt_left)

        INF = 10**30
        prev = [0] * (n + 1)
        for _ in range(k):
            cur = [INF] * (n + 1)
            cur[0] = INF
            for i in range(1, n + 1):
                best = cur[i - 1]
                if i >= x:
                    v = prev[i - x] + cost[i - x]
                    if v < best:
                        best = v
                cur[i] = best
            prev = cur
        return prev[n]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 7 行：`pos = {v: i + 1 for i, v in enumerate(vals)}` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 27 行 `return idx + 1`；第 34 行 `return s` |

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
    A["读题：使 K 个子数组内元素相等的最少操作数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

