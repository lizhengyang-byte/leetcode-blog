---
title: "3762. 使数组元素相等的最小操作次数"
problem_id: "3762"
slug: "minimum-operations-to-equalize-subarrays"
difficulty: "困难"
category: "二分查找"
tags: ["树状数组", "线段树", "数组", "数学", "二分查找", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-equalize-subarrays/"
generated: "2026-12-05"
---

# 3762. 使数组元素相等的最小操作次数

> **难度**：困难　**主题**：树状数组 · 线段树 · 数组 · 数学 · 二分查找 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-equalize-subarrays/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `k`。

在一次操作中，你可以恰好将 `nums` 中的某个元素 <strong>增加或减少</strong> `k` 。

还给定一个二维整数数组 `queries`，其中每个 `queries[i] = [l<sub>i</sub>, r<sub>i</sub>]`。

对于每个查询，找到将 <strong>子数组</strong> `nums[l<sub>i</sub>..r<sub>i</sub>]` 中的 <strong>所有</strong>元素变为相等所需的 <strong>最小</strong>操作次数。如果无法实现，返回 `-1`。

返回一个数组 `ans`，其中 `ans[i]` 是第 `i` 个查询的答案。

<strong>子数组</strong>是数组中一个连续、<strong>非空</strong>的元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,4,7], k = 3, queries = [[0,1],[0,2]]

<strong>输出：</strong> [1,2]

<strong>解释：</strong>

一种最优操作方式：

| i | [l i , r i ] | nums[l i ..r i ] | 可行性 | 操作 | 最终 nums[l i ..r i ] | ans[i] |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | [0, 1] | [1, 4] | 是 | nums[0] + k = 1 + 3 = 4 = nums[1] | [4, 4] | 1 |
| 1 | [0, 2] | [1, 4, 7] | 是 | nums[0] + k = 1 + 3 = 4 = nums[1] nums[2] - k = 7 - 3 = 4 = nums[1] | [4, 4, 4] | 2 |

因此，`ans = [1, 2]`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,2,4], k = 2, queries = [[0,2],[0,0],[1,2]]

<strong>输出：</strong> [-1,0,1]

<strong>解释：</strong>

一种最优操作方式：

| i | [l i , r i ] | nums[l i ..r i ] | 可行性 | 操作 | 最终 nums[l i ..r i ] | ans[i] |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | [0, 2] | [1, 2, 4] | 否 | - | [1, 2, 4] | -1 |
| 1 | [0, 0] | [1] | 是 | 已相等 | [1] | 0 |
| 2 | [1, 2] | [2, 4] | 是 | nums[1] + k = 2 + 2 = 4 = nums[2] | [4, 4] | 1 |

因此，`ans = [-1, 0, 1]`。

<strong>提示：</strong>

- `1 <= n == nums.length <= 4 × 10⁴`

- `1 <= nums[i] <= 10⁹`

- `1 <= k <= 10⁹`

- `1 <= queries.length <= 4 × 10⁴`

- `queries[i] = [l<sub>i</sub>, r<sub>i</sub>]`

- `0 <= l<sub>i</sub><= r<sub>i</sub><= n - 1`

## 二、思考过程

先抓住题目的对象与目标：**使数组元素相等的最小操作次数**。它被标记为「树状数组、线段树、数组、数学」，难度为「困难」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3
class Solution:
    def minOperations(self, nums: List[int], k: int, queries: List[List[int]]) -> List[int]:
        n = len(nums)
        vals = sorted(set(nums))
        comp = {v: i for i, v in enumerate(vals)}
        m = len(vals)
        lc = [0]; rc = [0]; cnt = [0]; sm = [0]
        def update(prev, l, r, p, v):
            cur = len(cnt)
            lc.append(lc[prev]); rc.append(rc[prev]); cnt.append(cnt[prev]+1); sm.append(sm[prev]+v)
            if l != r:
                mid = (l + r) >> 1
                if p <= mid:
                    nl = update(lc[prev], l, mid, p, v)
                    lc[cur] = nl
                else:
                    nr = update(rc[prev], mid+1, r, p, v)
                    rc[cur] = nr
            return cur
        roots = [0]
        for i, v in enumerate(nums):
            roots.append(update(roots[-1], 0, m-1, comp[v], v))
        rem = [v % k for v in nums]
        badpref = [0] * n
        for i in range(1, n):
            badpref[i] = badpref[i-1] + (1 if rem[i] != rem[i-1] else 0)
        def kth(lu, ru, l, r, k):
            while l < r:
                mid = (l + r) >> 1
                c = cnt[lc[ru]] - cnt[lc[lu]]
                if k <= c:
                    lu, ru, r = lc[lu], lc[ru], mid
                else:
                    k -= c; lu, ru, l = rc[lu], rc[ru], mid + 1
            return l
        def cost(l, r):
            ln = r - l + 1
            kk = (ln + 1) // 2
            idx = kth(roots[l], roots[r+1], 0, m-1, kk)
            med = vals[idx]
            cl = 0; sl = 0; cl2 = 0; sl2 = 0
            lu, ru, lo, hi = roots[l], roots[r+1], 0, m-1
            while lo < hi:
                mid = (lo + hi) >> 1
                lcl = cnt[lc[ru]] - cnt[lc[lu]]
                if idx <= mid:
                    lu, ru, hi = lc[lu], lc[ru], mid
                else:
                    cl += lcl
                    sl += sm[lc[ru]] - sm[lc[lu]]
                    lu, ru, lo = rc[lu], rc[ru], mid + 1
            # now lo == idx; add left subtree counts at this node (values < lo) and count equal
            cl += cnt[lc[ru]] - cnt[lc[lu]]
            sl += sm[lc[ru]] - sm[lc[lu]]
            ceq = cnt[ru] - cnt[lu]
            se = sm[ru] - sm[lu]
            total = sm[roots[r+1]] - sm[roots[l]]
            ctot = cnt[roots[r+1]] - cnt[roots[l]]
            return (med * cl - sl + (total - sl - se) - med * (ctot - cl - ceq)) // k
        ans = []
        for l, r in queries:
            if l < r and badpref[r] - badpref[l] != 0:
                ans.append(-1)
            else:
                ans.append(cost(l, r))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 5 行：`comp = {v: i for i, v in enumerate(vals)}` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 19 行 `return cur`；第 35 行 `return l` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：使数组元素相等的最小操作次数"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

