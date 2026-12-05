---
title: "2736. 最大和查询"
problem_id: "2736"
slug: "maximum-sum-queries"
difficulty: "困难"
category: "二分查找"
tags: ["栈", "树状数组", "线段树", "数组", "二分查找", "排序", "单调栈"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-sum-queries/"
generated: "2026-12-05"
---

# 2736. 最大和查询

> **难度**：困难　**主题**：栈 · 树状数组 · 线段树 · 数组 · 二分查找 · 排序 · 单调栈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-sum-queries/)

## 一、题意与约束

给你两个长度为 `n` 、下标从 <strong>0</strong> 开始的整数数组 `nums1` 和 `nums2` ，另给你一个下标从 <strong>1</strong> 开始的二维数组 `queries` ，其中 `queries[i] = [x<sub>i</sub>, y<sub>i</sub>]` 。

对于第 `i` 个查询，在所有满足 `nums1[j] >= x<sub>i</sub>` 且 `nums2[j] >= y<sub>i</sub>` 的下标 `j` `(0 <= j < n)` 中，找出 `nums1[j] + nums2[j]` 的 <strong>最大值</strong> ，如果不存在满足条件的 `j` 则返回 <strong>-1</strong> 。

返回数组<em></em>`answer`<em>，</em>其中<em></em>`answer[i]`<em></em>是第 `i` 个查询的答案。

<strong>示例 1：</strong>

```
输入：nums1 = [4,3,1,2], nums2 = [2,4,9,5], queries = [[4,1],[1,3],[2,5]]
输出：[6,10,7]
解释：
对于第 1 个查询：xi = 4 且 yi = 1 ，可以选择下标 j = 0 ，此时 nums1[j] >= 4 且 nums2[j] >= 1 。nums1[j] + nums2[j] 等于 6 ，可以证明 6 是可以获得的最大值。
对于第 2 个查询：xi = 1 且 yi = 3 ，可以选择下标 j = 2 ，此时 nums1[j] >= 1 且 nums2[j] >= 3 。nums1[j] + nums2[j] 等于 10 ，可以证明 10 是可以获得的最大值。
对于第 3 个查询：xi = 2 且 yi = 5 ，可以选择下标 j = 3 ，此时 nums1[j] >= 2 且 nums2[j] >= 5 。nums1[j] + nums2[j] 等于 7 ，可以证明 7 是可以获得的最大值。
因此，我们返回 [6,10,7] 。
```

<strong>示例 2：</strong>

```
输入：nums1 = [3,2,5], nums2 = [2,3,4], queries = [[4,4],[3,2],[1,1]]
输出：[9,9,9]
解释：对于这个示例，我们可以选择下标 j = 2 ，该下标可以满足每个查询的限制。
```

<strong>示例 3：</strong>

```
输入：nums1 = [2,1], nums2 = [2,3], queries = [[3,3]]
输出：[-1]
解释：示例中的查询 xi = 3 且 yi = 3 。对于每个下标 j ，都只满足 nums1[j] < xi 或者 nums2[j] < yi 。因此，不存在答案。 
```

<strong>提示：</strong>

- `nums1.length == nums2.length` 

- `n == nums1.length`

- `1 <= n <= 10⁵`

- `1 <= nums1[i], nums2[i] <= 10⁹`

- `1 <= queries.length <= 10⁵`

- `queries[i].length == 2`

- `x<sub>i</sub>== queries[i][1]`

- `y<sub>i</sub>== queries[i][2]`

- `1 <= x<sub>i</sub>, y<sub>i</sub><= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**最大和查询**。它被标记为「栈、树状数组、线段树、数组」，难度为「困难」。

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
    def maximumSumQueries(self, nums1: List[int], nums2: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums1)
        pairs = sorted(zip(nums1, nums2), reverse=True)
        qs = sorted(((queries[i][0], queries[i][1], i) for i in range(len(queries))), reverse=True)
        vals = sorted(set(nums2))
        N = len(vals)
        tree = [-1] * (2 * N + 2)

        def update(pos, val):
            pos += N
            if val > tree[pos]:
                tree[pos] = val
                pos //= 2
                while pos >= 1:
                    nv = tree[2 * pos] if tree[2 * pos] > tree[2 * pos + 1] else tree[2 * pos + 1]
                    if tree[pos] == nv:
                        break
                    tree[pos] = nv
                    pos //= 2

        def query(l, r):
            res = -1
            l += N
            r += N + 1
            while l < r:
                if l & 1:
                    if tree[l] > res:
                        res = tree[l]
                    l += 1
                if r & 1:
                    r -= 1
                    if tree[r] > res:
                        res = tree[r]
                l //= 2
                r //= 2
            return res

        ans = [-1] * len(queries)
        ptr = 0
        for x, y, qi in qs:
            while ptr < n and pairs[ptr][0] >= x:
                v2 = pairs[ptr][1]
                pos = bisect.bisect_left(vals, v2)
                update(pos, pairs[ptr][0] + v2)
                ptr += 1
            start = bisect.bisect_left(vals, y)
            if start < N:
                ans[qi] = query(start, N - 1)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`qs = sorted(((queries[i][0], queries[i][1], i) for i in range(len(queries))), reverse=True` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 38 行 `return res`；第 51 行 `return ans` |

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
    A["读题：最大和查询"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

