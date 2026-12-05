---
title: "3086. 拾起 K 个 1 需要的最少行动次数"
problem_id: "3086"
slug: "minimum-moves-to-pick-k-ones"
difficulty: "困难"
category: "滑动窗口"
tags: ["贪心", "数组", "前缀和", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-moves-to-pick-k-ones/"
generated: "2026-12-05"
---

# 3086. 拾起 K 个 1 需要的最少行动次数

> **难度**：困难　**主题**：贪心 · 数组 · 前缀和 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-moves-to-pick-k-ones/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的二进制数组 `nums`，其长度为 `n` ；另给你一个 <strong>正整数</strong>`k` 以及一个 <strong>非负整数</strong>`maxChanges` 。

Alice 在玩一个游戏，游戏的目标是让 Alice 使用 <strong>最少</strong>数量的 <strong>行动</strong>次数从 `nums` 中拾起 `k` 个 1 。游戏开始时，Alice 可以选择数组 `[0, n - 1]` 范围内的任何索引 `aliceIndex` 站立。如果 `nums[aliceIndex] == 1` ，Alice 会拾起一个 1 ，并且 `nums[aliceIndex]` 变成`0`（这<strong>不算</strong>作一次行动）。之后，Alice 可以执行 <strong>任意数量</strong> 的 <strong>行动</strong>（<strong>包括</strong><strong>零次</strong>），在每次行动中 Alice 必须 <strong>恰好</strong>执行以下动作之一：

- 选择任意一个下标 `j != aliceIndex` 且满足 `nums[j] == 0` ，然后将 `nums[j]` 设置为 `1` 。这个动作最多可以执行 `maxChanges` 次。

- 选择任意两个相邻的下标 `x` 和 `y`（`|x - y| == 1`）且满足 `nums[x] == 1`, `nums[y] == 0` ，然后交换它们的值（将 `nums[y] = 1` 和 `nums[x] = 0`）。如果 `y == aliceIndex`，在这次行动后 Alice 拾起一个 1 ，并且 `nums[y]` 变成 `0` 。

返回 Alice 拾起 <strong>恰好</strong>`k` 个 1 所需的 <strong>最少</strong>行动次数。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [1,1,0,0,0,1,1,0,0,1], k = 3, maxChanges = 1

<strong>输出：</strong>3

<strong>解释：</strong>如果游戏开始时 Alice 在 `aliceIndex == 1` 的位置上，按照以下步骤执行每个动作，他可以利用 `3` 次行动拾取 `3` 个 1 ：

- 游戏开始时 Alice 拾取了一个 1 ，`nums[1]` 变成了 `0`。此时 `nums` 变为 `[1,0,0,0,0,1,1,0,0,1]` 。

- 选择 `j == 2` 并执行第一种类型的动作。`nums` 变为 `[1,0,1,0,0,1,1,0,0,1]`

- 选择 `x == 2` 和 `y == 1` ，并执行第二种类型的动作。`nums` 变为 `[1,1,0,0,0,1,1,0,0,1]` 。由于 `y == aliceIndex`，Alice 拾取了一个 1 ，`nums` 变为 `[1,0,0,0,0,1,1,0,0,1]` 。

- 选择 `x == 0` 和 `y == 1` ，并执行第二种类型的动作。`nums` 变为 `[0,1,0,0,0,1,1,0,0,1]` 。由于 `y == aliceIndex`，Alice 拾取了一个 1 ，`nums` 变为 `[0,0,0,0,0,1,1,0,0,1]` 。

请注意，Alice 也可能执行其他的 `3` 次行动序列达成拾取 `3` 个 1 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [0,0,0,0], k = 2, maxChanges = 3

<strong>输出：</strong>4

<strong>解释：</strong>如果游戏开始时 Alice 在 `aliceIndex == 0` 的位置上，按照以下步骤执行每个动作，他可以利用 `4` 次行动拾取 `2` 个 1 ：

- 选择 `j == 1` 并执行第一种类型的动作。`nums` 变为 `[0,1,0,0]` 。

- 选择 `x == 1` 和 `y == 0` ，并执行第二种类型的动作。`nums` 变为 `[1,0,0,0]` 。由于 `y == aliceIndex`，Alice 拾起了一个 1 ，`nums` 变为 `[0,0,0,0]` 。

- 再次选择 `j == 1` 并执行第一种类型的动作。`nums` 变为 `[0,1,0,0]` 。

- 再次选择 `x == 1` 和 `y == 0` ，并执行第二种类型的动作。`nums` 变为 `[1,0,0,0]` 。由于`y == aliceIndex`，Alice 拾起了一个 1 ，`nums` 变为 `[0,0,0,0]` 。

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `0 <= nums[i] <= 1`

- `1 <= k <= 10⁵`

- `0 <= maxChanges <= 10⁵`

- `maxChanges + sum(nums) >= k`

## 二、思考过程

先抓住题目的对象与目标：**拾起 K 个 1 需要的最少行动次数**。它被标记为「贪心、数组、前缀和、滑动窗口」，难度为「困难」。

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
    def minimumMoves(self, nums: List[int], k: int, maxChanges: int) -> int:
        pos=[i for i,x in enumerate(nums) if x==1]
        m=len(pos)
        pre=[0]
        for x in pos:pre.append(pre[-1]+x)
        lo=max(0,k-maxChanges)
        hi=min(k,lo+3,m)
        ans=10**18
        for t in range(lo,hi+1):
            extra=2*(k-t)
            if t==0:
                cand=extra
            else:
                best=10**18
                for l in range(m-t+1):
                    r=l+t-1;mid=l+t//2;p=pos[mid]
                    left=p*(mid-l)-(pre[mid]-pre[l])
                    right=(pre[r+1]-pre[mid+1])-p*(r-mid)
                    c=left+right
                    if c<best:best=c
                cand=best+extra
            if cand<ans:ans=cand
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 4 行：`pos=[i for i,x in enumerate(nums) if x==1]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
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
    A["读题：拾起 K 个 1 需要的最少行动次数"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

