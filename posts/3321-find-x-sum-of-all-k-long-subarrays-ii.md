---
title: "3321. 计算子数组的 x-sum II"
problem_id: "3321"
slug: "find-x-sum-of-all-k-long-subarrays-ii"
difficulty: "困难"
category: "滑动窗口"
tags: ["数组", "哈希表", "滑动窗口", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-x-sum-of-all-k-long-subarrays-ii/"
generated: "2026-12-04"
---

# 3321. 计算子数组的 x-sum II

> **难度**：困难　**主题**：数组 · 哈希表 · 滑动窗口 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-x-sum-of-all-k-long-subarrays-ii/)

## 一、题意与约束

给你一个由 `n` 个整数组成的数组 `nums`，以及两个整数 `k` 和 `x`。

数组的 <strong>x-sum</strong> 计算按照以下步骤进行：

- 统计数组中所有元素的出现次数。

- 仅保留出现频率最高的前 `x` 种元素。如果两种元素的出现次数相同，则数值<strong>较大</strong>的元素被认为出现次数更多。

- 计算结果数组的和。

<strong>注意</strong>，如果数组中的不同元素少于 `x` 个，则其 <strong>x-sum</strong> 是数组的元素总和。

返回一个长度为 `n - k + 1` 的整数数组 `answer`，其中 `answer[i]` 是 子数组 `nums[i..i + k - 1]` 的 <strong>x-sum</strong>。

<strong>子数组</strong> 是数组内的一个连续<strong>非空</strong> 的元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,1,2,2,3,4,2,3], k = 6, x = 2

<strong>输出：</strong>[6,10,12]

<strong>解释：</strong>

- 对于子数组 `[1, 1, 2, 2, 3, 4]`，只保留元素 1 和 2。因此，`answer[0] = 1 + 1 + 2 + 2`。

- 对于子数组 `[1, 2, 2, 3, 4, 2]`，只保留元素 2 和 4。因此，`answer[1] = 2 + 2 + 2 + 4`。注意 4 被保留是因为其数值大于出现其他出现次数相同的元素（3 和 1）。

- 对于子数组 `[2, 2, 3, 4, 2, 3]`，只保留元素 2 和 3。因此，`answer[2] = 2 + 2 + 2 + 3 + 3`。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [3,8,7,8,7,5], k = 2, x = 2

<strong>输出：</strong>[11,15,15,15,12]

<strong>解释：</strong>

由于 `k == x`，`answer[i]` 等于子数组 `nums[i..i + k - 1]` 的总和。

<strong>提示：</strong>

- `nums.length == n`

- `1 <= n <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `1 <= x <= k <= nums.length`

## 二、思考过程

先抓住题目的对象与目标：**计算子数组的 x-sum II**。它被标记为「数组、哈希表、滑动窗口、堆」，难度为「困难」。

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
import heapq
from collections import defaultdict

class Solution:
    def findXSum(self, nums, k, x):
        cnt = defaultdict(int)
        inTop = {}
        top = []
        bot = []
        tot = [0]
        ntop = [0]

        def clean_top():
            while top:
                c, v = top[0]
                if c > 0 and cnt.get(v, 0) == c and inTop.get(v, False):
                    return
                heapq.heappop(top)

        def clean_bot():
            while bot:
                c = -bot[0][0]
                v = -bot[0][1]
                if c > 0 and cnt.get(v, 0) == c and not inTop.get(v, False):
                    return
                heapq.heappop(bot)

        def rebalance():
            while True:
                clean_top()
                clean_bot()
                if ntop[0] < x and bot:
                    bc = -bot[0][0]
                    bv = -bot[0][1]
                    heapq.heappop(bot)
                    inTop[bv] = True
                    tot[0] += bc * bv
                    ntop[0] += 1
                    heapq.heappush(top, (bc, bv))
                    continue
                if top and bot:
                    tc, tv = top[0]
                    bc = -bot[0][0]
                    bv = -bot[0][1]
                    if (bc, bv) > (tc, tv):
                        heapq.heappop(top)
                        heapq.heappop(bot)
                        inTop[bv] = True
                        inTop[tv] = False
                        tot[0] += bc * bv - tc * tv
                        heapq.heappush(top, (bc, bv))
                        heapq.heappush(bot, (-tc, -tv))
                        continue
                break

        def add(v):
            cnt[v] += 1
            if inTop.get(v, False):
                tot[0] += v
                heapq.heappush(top, (cnt[v], v))
            else:
                heapq.heappush(bot, (-cnt[v], -v))
            rebalance()

        def remove(v):
            if inTop.get(v, False):
                tot[0] -= v
            cnt[v] -= 1
            if cnt[v] == 0:
                del cnt[v]
                if inTop.get(v, False):
                    inTop[v] = False
                    ntop[0] -= 1
            else:
                if inTop.get(v, False):
                    heapq.heappush(top, (cnt[v], v))
                else:
                    heapq.heappush(bot, (-cnt[v], -v))
            rebalance()

        ans = []
        for i, v in enumerate(nums):
            add(v)
            if i >= k:
                remove(nums[i - k])
            if i >= k - 1:
                ans.append(tot[0])
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 14 行：`while top:` |
| 分支 | 15 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 17 行 `return`；第 25 行 `return` |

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
    A["读题：计算子数组的 x-sum II"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

