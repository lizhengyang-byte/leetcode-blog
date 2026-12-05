---
title: "3629. 通过质数传送到达终点的最少跳跃次数"
problem_id: "3629"
slug: "minimum-jumps-to-reach-end-via-prime-teleportation"
difficulty: "中等"
category: "哈希表"
tags: ["广度优先搜索", "数组", "哈希表", "数学", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-jumps-to-reach-end-via-prime-teleportation/"
generated: "2026-12-05"
---

# 3629. 通过质数传送到达终点的最少跳跃次数

> **难度**：中等　**主题**：广度优先搜索 · 数组 · 哈希表 · 数学 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-jumps-to-reach-end-via-prime-teleportation/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`。

你从下标 0 开始，目标是到达下标 `n - 1`。

在任何下标 `i` 处，你可以执行以下操作之一：

- <strong>移动到相邻格子</strong>：跳到下标 `i + 1` 或 `i - 1`，如果该下标在边界内。

- <strong>质数传送</strong>：如果 `nums[i]` 是一个<strong>质数</strong> `p`，你可以立即跳到任何满足 `nums[j] % p == 0` 的下标 `j` 处，且下标 `j != i` 。

返回到达下标 `n - 1` 所需的 <strong>最少</strong>跳跃次数。

<strong>质数</strong>是一个大于 1 的自然数，只有两个因子，1 和它本身。

<strong>示例 1:</strong>

<strong>输入:</strong> nums = [1,2,4,6]

<strong>输出:</strong> 2

<strong>解释:</strong>

一个最优的跳跃序列是：

- 从下标 `i = 0` 开始。向相邻下标 1 跳一步。

- 在下标 `i = 1`，`nums[1] = 2` 是一个质数。因此，我们传送到索引 `i = 3`，因为 `nums[3] = 6` 可以被 2 整除。

因此，答案是 2。

<strong>示例 2:</strong>

<strong>输入:</strong> nums = [2,3,4,7,9]

<strong>输出:</strong> 2

<strong>解释:</strong>

一个最优的跳跃序列是：

- 从下标 `i = 0` 开始。向相邻下标 `i = 1` 跳一步。

- 在下标 `i = 1`，`nums[1] = 3` 是一个质数。因此，我们传送到下标 `i = 4`，因为 `nums[4] = 9` 可以被 3 整除。

因此，答案是 2。

<strong>示例 3:</strong>

<strong>输入:</strong> nums = [4,6,5,8]

<strong>输出:</strong> 3

<strong>解释:</strong>

- 由于无法进行传送，我们通过 `0 → 1 → 2 → 3` 移动。因此，答案是 3。

<strong>提示:</strong>

- `1 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**通过质数传送到达终点的最少跳跃次数**。它被标记为「广度优先搜索、数组、哈希表、数学」，难度为「中等」。

第一层思考：需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **哈希表**。形式化建模如下：

把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。

![哈希表结构示意图](../assets/diagrams/hash.svg)

*图：桶与链地址法：键经哈希进入桶，冲突串成链。*

## 四、算法设计

1. 选择键与值
2. 边扫描边插入/查询
3. 命中时更新答案
4. 处理重复键

## 五、代码实现

```python3
class Solution:
    def minJumps(self, nums: List[int]) -> int:
        from collections import deque
        n = len(nums)
        mx = max(nums)
        sieve = [True] * (mx + 1)
        if mx >= 0:
            sieve[0:2] = [False] * min(2, mx + 1)
        d = 2
        while d * d <= mx:
            if sieve[d]:
                for m in range(d * d, mx + 1, d):
                    sieve[m] = False
            d += 1
        byval = {}
        for i, v in enumerate(nums):
            byval.setdefault(v, []).append(i)
        dist = [-1] * n
        dist[0] = 0
        q = deque([0])
        used = set()
        while q:
            i = q.popleft()
            if i == n - 1:
                return dist[i]
            cand = []
            if i > 0:
                cand.append(i - 1)
            if i + 1 < n:
                cand.append(i + 1)
            p = nums[i]
            if p >= 2 and sieve[p] and p not in used:
                used.add(p)
                for m in range(p, mx + 1, p):
                    for j in byval.get(m, ()):
                        cand.append(j)
            for j in cand:
                if dist[j] == -1:
                    dist[j] = dist[i] + 1
                    q.append(j)
        return dist[n - 1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 10 行：`while d * d <= mx:` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 25 行 `return dist[i]`；第 41 行 `return dist[n - 1]` |

代码的骨架是“维护 哈希表 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。

## 八、复杂度分析

- **时间**：期望 O(n)，最坏 O(n²)（哈希退化时）
- **空间**：O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 键是否存在与键值为 0 的区分
- 重复元素计数
- 哈希冲突与最坏复杂度

## 十、算法地图

```mermaid
flowchart LR
    A["读题：通过质数传送到达终点的最少跳跃次数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

