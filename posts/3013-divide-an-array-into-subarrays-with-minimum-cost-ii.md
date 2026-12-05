---
title: "3013. 将数组分成最小总代价的子数组 II"
problem_id: "3013"
slug: "divide-an-array-into-subarrays-with-minimum-cost-ii"
difficulty: "困难"
category: "滑动窗口"
tags: ["数组", "哈希表", "滑动窗口", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/divide-an-array-into-subarrays-with-minimum-cost-ii/"
generated: "2026-12-05"
---

# 3013. 将数组分成最小总代价的子数组 II

> **难度**：困难　**主题**：数组 · 哈希表 · 滑动窗口 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/divide-an-array-into-subarrays-with-minimum-cost-ii/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始长度为 `n` 的整数数组 `nums` 和两个 <strong>正</strong> 整数 `k` 和 `dist` 。

一个数组的 <strong>代价</strong> 是数组中的 <strong>第一个</strong> 元素。比方说，`[1,2,3]` 的代价为 `1` ，`[3,4,1]` 的代价为 `3` 。

你需要将 `nums` 分割成 `k` 个 <strong>连续且互不相交</strong> 的子数组，满足 <strong>第二</strong> 个子数组与第 `k` 个子数组中第一个元素的下标距离 <strong>不超过</strong> `dist` 。换句话说，如果你将 `nums` 分割成子数组 `nums[0..(i<sub>1</sub>- 1)], nums[i<sub>1</sub>..(i<sub>2</sub>- 1)], ..., nums[i<sub>k-1</sub>..(n - 1)]` ，那么它需要满足 `i<sub>k-1</sub>- i<sub>1</sub><= dist` 。

请你返回这些子数组的 <strong>最小</strong> 总代价。

<strong>示例 1：</strong>

```
输入：nums = [1,3,2,6,4,2], k = 3, dist = 3
输出：5
解释：将数组分割成 3 个子数组的最优方案是：[1,3] ，[2,6,4] 和 [2] 。这是一个合法分割，因为 ik-1 - i1 等于 5 - 2 = 3 ，等于 dist 。总代价为 nums[0] + nums[2] + nums[5] ，也就是 1 + 2 + 2 = 5 。
5 是分割成 3 个子数组的最小总代价。
```

<strong>示例 2：</strong>

```
输入：nums = [10,1,2,2,2,1], k = 4, dist = 3
输出：15
解释：将数组分割成 4 个子数组的最优方案是：[10] ，[1] ，[2] 和 [2,2,1] 。这是一个合法分割，因为 ik-1 - i1 等于 3 - 1 = 2 ，小于 dist 。总代价为 nums[0] + nums[1] + nums[2] + nums[3] ，也就是 10 + 1 + 2 + 2 = 15 。
分割 [10] ，[1] ，[2,2,2] 和 [1] 不是一个合法分割，因为 ik-1 和 i1 的差为 5 - 1 = 4 ，大于 dist 。
15 是分割成 4 个子数组的最小总代价。
```

<strong>示例 3：</strong>

```
输入：nums = [10,8,18,9], k = 3, dist = 1
输出：36
解释：将数组分割成 3 个子数组的最优方案是：[10] ，[8] 和 [18,9] 。这是一个合法分割，因为 ik-1 - i1 等于 2 - 1 = 1 ，等于 dist 。总代价为 nums[0] + nums[1] + nums[2] ，也就是 10 + 8 + 18 = 36 。
分割 [10] ，[8,18] 和 [9] 不是一个合法分割，因为 ik-1 和 i1 的差为 3 - 1 = 2 ，大于 dist 。
36 是分割成 3 个子数组的最小总代价。
```

<strong>提示：</strong>

- `3 <= n <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `3 <= k <= n`

- `k - 2 <= dist <= n - 2`

## 二、思考过程

先抓住题目的对象与目标：**将数组分成最小总代价的子数组 II**。它被标记为「数组、哈希表、滑动窗口、堆」，难度为「困难」。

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
    def minimumCost(self, nums: List[int], k: int, dist: int) -> int:
        n = len(nums)
        c = k - 1
        vals = sorted(set(nums[1:]))
        comp = {v: i + 1 for i, v in enumerate(vals)}
        N = len(vals)
        bitc = [0] * (N + 1)
        bits = [0] * (N + 1)
        def add(i, dc, ds):
            while i <= N:
                bitc[i] += dc
                bits[i] += ds
                i += i & -i
        def total():
            return sum(bitc[i] for i in range(N, 0, -1)) if False else None
        LOG = N.bit_length()
        def kth_sum(cnt):
            # sum of the smallest cnt elements; requires enough count
            pos = 0; acc = 0; sm = 0
            for b in range(LOG, -1, -1):
                nxt = pos + (1 << b)
                if nxt <= N and acc + bitc[nxt] < cnt:
                    acc += bitc[nxt]
                    sm += bits[nxt]
                    pos = nxt
            if pos < N:
                sm += (cnt - acc) * vals[pos]
            return sm
        INF = 10**18
        ans = INF
        w = dist + 1
        # window over indices 1..n-1
        for i in range(1, n):
            v = nums[i]
            add(comp[v], 1, v)
            if i - w >= 1:
                u = nums[i - w]
                add(comp[u], -1, -u)
            size = min(w, i)
            if size >= c:
                s = kth_sum(c)
                if nums[0] + s < ans:
                    ans = nums[0] + s
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`comp = {v: i + 1 for i, v in enumerate(vals)}` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 16 行 `return sum(bitc[i] for i in range(N, 0, -1)) if False else None`；第 29 行 `return sm` |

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
    A["读题：将数组分成最小总代价的子数组 II"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

