---
title: "4067. 数对和受限的最长子数组"
problem_id: "4067"
slug: "longest-subarray-with-restricted-pair-sums"
difficulty: "中等"
category: "滑动窗口"
tags: ["数组", "哈希表", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-subarray-with-restricted-pair-sums/"
generated: "2026-12-04"
---

# 4067. 数对和受限的最长子数组

> **难度**：中等　**主题**：数组 · 哈希表 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-subarray-with-restricted-pair-sums/)

## 一、题意与约束

给你一个整数数组 `nums`。

如果不存在三个<strong>互不相同</strong> 的下标 `i`、`j` 和 `k`，满足 `l <= i, j, k <= r` 且：

- `nums[i] + nums[j] == nums[k]`

则 子数组 `nums[l..r]` 是<strong>有效</strong> 子数组。

返回 `nums` 中有效子数组的 <strong>最大</strong>长度。

<strong>子数组</strong>是数组中一个连续<strong>非空</strong> 元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [2,3,5,3,2,1]

<strong>输出：</strong> 3

<strong>解释：</strong>

考虑子数组 `[3, 5, 3]`。由不同下标处的元素组成的数对，其元素和如下：

- `3 + 5 = 8`

- `3 + 3 = 6`，这里使用的是两个不同位置上的 3

- `5 + 3 = 8`

这些和都不等于剩余下标处的元素，因此该子数组是有效的。

每个长度为 4 的子数组都包含位于不同下标处的 2、3 和 5，并且 `2 + 3 = 5`。因此，不存在更长的有效子数组，答案为 3。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [3,4,5,6]

<strong>输出：</strong> 4

<strong>解释：</strong>

由不同下标处的任意两个元素相加，得到的和分别为 7、8、9、9、10 和 11。这些值都不等于剩余下标处的元素，因此整个数组都是有效的。

<strong>提示：</strong>

- `1 <= nums.length <= 1000`

- `1 <= nums[i] <= 500`

## 二、思考过程

先抓住题目的对象与目标：**数对和受限的最长子数组**。它被标记为「数组、哈希表、滑动窗口」，难度为「中等」。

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
    def maxSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        from collections import defaultdict
        cnt = defaultdict(int)
        pair = defaultdict(int)

        def bad_new(v):
            if pair.get(v, 0) > 0:
                return True
            for u in list(cnt):
                if cnt.get(v + u, 0) > 0:
                    return True
            return False

        def add(v):
            for u in list(cnt):
                pair[u + v] += cnt[u]
            cnt[v] += 1

        def remove(v):
            cnt[v] -= 1
            if cnt[v] == 0:
                del cnt[v]
            for u in list(cnt):
                pair[u + v] -= cnt[u]
            for u in list(pair):
                if pair[u] <= 0:
                    del pair[u]

        best = 1
        l = 0
        added = 0
        for r in range(n):
            v = nums[r]
            while l <= r and bad_new(v):
                remove(nums[l])
                l += 1
            add(v)
            if r - l + 1 > best:
                best = r - l + 1
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 12 行：`for u in list(cnt):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 11 行 `return True`；第 14 行 `return True` |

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
    A["读题：数对和受限的最长子数组"] --> B["抽象：滑动窗口"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **滑动窗口** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

