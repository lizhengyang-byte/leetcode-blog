---
title: "1703. 得到连续 K 个 1 的最少相邻交换次数"
problem_id: "1703"
slug: "minimum-adjacent-swaps-for-k-consecutive-ones"
difficulty: "困难"
category: "滑动窗口"
tags: ["贪心", "数组", "前缀和", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-adjacent-swaps-for-k-consecutive-ones/"
generated: "2026-12-04"
---

# 1703. 得到连续 K 个 1 的最少相邻交换次数

> **难度**：困难　**主题**：贪心 · 数组 · 前缀和 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-adjacent-swaps-for-k-consecutive-ones/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `k` 。 `nums` 仅包含 `0` 和 `1` 。每一次移动，你可以选择 <strong>相邻</strong> 两个数字并将它们交换。

请你返回使 `nums` 中包含 `k` 个 <strong>连续</strong>`1` 的 <strong>最少</strong> 交换次数。

<strong>示例 1：</strong>

```
输入：nums = [1,0,0,1,0,1], k = 2
输出：1
解释：在第一次操作时，nums 可以变成 [1,0,0,0,1,1] 得到连续两个 1 。
```

<strong>示例 2：</strong>

```
输入：nums = [1,0,0,0,0,0,1,1], k = 3
输出：5
解释：通过 5 次操作，最左边的 1 可以移到右边直到 nums 变为 [0,0,0,0,0,1,1,1] 。
```

<strong>示例 3：</strong>

```
输入：nums = [1,1,0,1], k = 2
输出：0
解释：nums 已经有连续 2 个 1 了。
```

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `nums[i]` 要么是 `0` ，要么是 `1` 。

- `1 <= k <= sum(nums)`

## 二、思考过程

先抓住题目的对象与目标：**得到连续 K 个 1 的最少相邻交换次数**。它被标记为「贪心、数组、前缀和、滑动窗口」，难度为「困难」。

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
    def minMoves(self, nums, k):
        pos = [i for i, v in enumerate(nums) if v == 1]
        n = len(pos)
        c = [pos[i] - i for i in range(n)]
        pre = [0]
        for v in c:
            pre.append(pre[-1] + v)
        best = float("inf")
        for l in range(0, n - k + 1):
            r = l + k - 1
            m = l + k // 2
            left = c[m] * (m - l) - (pre[m] - pre[l])
            right = (pre[r + 1] - pre[m + 1]) - c[m] * (r - m)
            if left + right < best:
                best = left + right
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 3 行：`pos = [i for i, v in enumerate(nums) if v == 1]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 17 行 `return best` |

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
    A["读题：得到连续 K 个 1 的最少相邻交换次数"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

