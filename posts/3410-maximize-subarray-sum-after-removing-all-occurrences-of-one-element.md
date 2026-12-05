---
title: "3410. 删除所有值为某个元素后的最大子数组和"
problem_id: "3410"
slug: "maximize-subarray-sum-after-removing-all-occurrences-of-one-element"
difficulty: "困难"
category: "动态规划"
tags: ["线段树", "数组", "哈希表", "分治", "动态规划", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-subarray-sum-after-removing-all-occurrences-of-one-element/"
generated: "2026-12-05"
---

# 3410. 删除所有值为某个元素后的最大子数组和

> **难度**：困难　**主题**：线段树 · 数组 · 哈希表 · 分治 · 动态规划 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-subarray-sum-after-removing-all-occurrences-of-one-element/)

## 一、题意与约束

给你一个整数数组 `nums` 。

你可以对数组执行以下操作 <strong>至多</strong> 一次：

- 选择 `nums` 中存在的 <strong>任意</strong> 整数 `X` ，确保删除所有值为 `X` 的元素后剩下数组 <strong>非空</strong> 。

- 将数组中 <strong>所有</strong> 值为 `X` 的元素都删除。

请你返回 <strong>所有</strong> 可能得到的数组中 <strong>最大</strong> 子数组 和为多少。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [-3,2,-2,-1,3,-2,3]

<strong>输出：</strong>7

<strong>解释：</strong>

我们执行至多一次操作后可以得到以下数组：

- 原数组是 `nums = [-3, 2, -2, -1,3, -2, 3]` 。最大子数组和为 `3 + (-2) + 3 = 4` 。

- 删除所有 `X = -3` 后得到 `nums = [2, -2, -1,3, -2, 3]` 。最大子数组和为 `3 + (-2) + 3 = 4` 。

- 删除所有 `X = -2` 后得到 `nums = [-3,2, -1, 3, 3]` 。最大子数组和为 `2 + (-1) + 3 + 3 = 7` 。

- 删除所有 `X = -1` 后得到 `nums = [-3, 2, -2,3, -2, 3]` 。最大子数组和为 `3 + (-2) + 3 = 4` 。

- 删除所有 `X = 3` 后得到 `nums = [-3,2, -2, -1, -2]` 。最大子数组和为 2 。

输出为 `max(4, 4, 7, 4, 2) = 7` 。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [1,2,3,4]

<strong>输出：</strong>10

<strong>解释：</strong>

最优操作是不删除任何元素。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `-10⁶<= nums[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**删除所有值为某个元素后的最大子数组和**。它被标记为「线段树、数组、哈希表、分治」，难度为「困难」。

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
class Solution:
    def maxSubarraySum(self, nums: list[int]) -> int:
        n = len(nums)
        size = 4 * n
        sm = [0] * size
        pre = [0] * size
        suf = [0] * size
        best = [0] * size
        NEG = -10**30

        def build(o, l, r):
            if l == r:
                v = nums[l]
                sm[o] = v
                pre[o] = suf[o] = best[o] = v
                return
            mid = (l + r) // 2
            build(o * 2, l, mid)
            build(o * 2 + 1, mid + 1, r)
            a, b = o * 2, o * 2 + 1
            sm[o] = sm[a] + sm[b]
            pre[o] = max(pre[a], sm[a] + pre[b])
            suf[o] = max(suf[b], sm[b] + suf[a])
            best[o] = max(best[a], best[b], suf[a] + pre[b])

        def query(o, l, r, ql, qr):
            if ql <= l and r <= qr:
                return sm[o], pre[o], suf[o], best[o]
            mid = (l + r) // 2
            if qr <= mid:
                return query(o * 2, l, mid, ql, qr)
            if ql > mid:
                return query(o * 2 + 1, mid + 1, r, ql, qr)
            a = query(o * 2, l, mid, ql, qr)
            b = query(o * 2 + 1, mid + 1, r, ql, qr)
            s1, p1, u1, b1 = a
            s2, p2, u2, b2 = b
            return (s1 + s2, max(p1, s1 + p2), max(u2, s2 + u1), max(b1, b2, u1 + p2))

        build(1, 0, n - 1)
        ans = query(1, 0, n - 1, 0, n - 1)[3]
        pos = {}
        for i, v in enumerate(nums):
            pos.setdefault(v, []).append(i)
        def merge(a, b):
            if a is None:
                return b
            s1, p1, u1, b1 = a
            s2, p2, u2, b2 = b
            return (s1 + s2, max(p1, s1 + p2), max(u2, s2 + u1), max(b1, b2, u1 + p2))

        for ps in pos.values():
            cur = None
            last = -1
            for p in ps:
                if p > last + 1:
                    cur = merge(cur, query(1, 0, n - 1, last + 1, p - 1))
                last = p
            if last + 1 <= n - 1:
                cur = merge(cur, query(1, 0, n - 1, last + 1, n - 1))
            if cur is not None and cur[3] > ans:
                ans = cur[3]
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 43 行：`for i, v in enumerate(nums):` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引 |
| 返回 | 第 16 行 `return`；第 28 行 `return sm[o], pre[o], suf[o], best[o]` |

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
    A["读题：删除所有值为某个元素后的最大子数组和"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

