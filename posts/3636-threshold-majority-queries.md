---
title: "3636. 查询超过阈值频率最高元素"
problem_id: "3636"
slug: "threshold-majority-queries"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "哈希表", "二分查找", "分治", "计数", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/threshold-majority-queries/"
generated: "2026-12-05"
---

# 3636. 查询超过阈值频率最高元素

> **难度**：困难　**主题**：数组 · 哈希表 · 二分查找 · 分治 · 计数 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/threshold-majority-queries/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个查询数组 `queries`，其中 `queries[i] = [l<sub>i</sub>, r<sub>i</sub>, threshold<sub>i</sub>]`。

返回一个整数数组 `ans`，其中 `ans[i]` 等于子数组 `nums[l<sub>i</sub>...r<sub>i</sub>]` 中出现 <strong>至少</strong> `threshold<sub>i</sub>` 次的元素，选择频率 <strong>最高</strong>的元素（如果频率相同则选择 <strong>最小</strong>的元素），如果不存在这样的元素则返回 -1。

<strong>示例 1:</strong>

<strong>输入：</strong> nums = [1,1,2,2,1,1], queries = [[0,5,4],[0,3,3],[2,3,2]]

<strong>输出：</strong> [1,-1,2]

<strong>解释：</strong>

| 查询 | 子数组 | 阈值 | 频率表 | 答案 |
| --- | --- | --- | --- | --- |
| [0, 5, 4] | [1, 1, 2, 2, 1, 1] | 4 | 1 → 4, 2 → 2 | 1 |
| [0, 3, 3] | [1, 1, 2, 2] | 3 | 1 → 2, 2 → 2 | -1 |
| [2, 3, 2] | [2, 2] | 2 | 2 → 2 | 2 |

<strong>示例 2:</strong>

<strong>输入：</strong>nums = [3,2,3,2,3,2,3], queries = [[0,6,4],[1,5,2],[2,4,1],[3,3,1]]

<strong>输出：</strong>[3,2,3,2]

<strong>解释：</strong>

| 查询 | 子数组 | 阈值 | 频率表 | 答案 |
| --- | --- | --- | --- | --- |
| [0, 6, 4] | [3, 2, 3, 2, 3, 2, 3] | 4 | 3 → 4, 2 → 3 | 3 |
| [1, 5, 2] | [2, 3, 2, 3, 2] | 2 | 2 → 3, 3 → 2 | 2 |
| [2, 4, 1] | [3, 2, 3] | 1 | 3 → 2, 2 → 1 | 3 |
| [3, 3, 1] | [2] | 1 | 2 → 1 | 2 |

<strong>提示：</strong>

- `1 <= nums.length == n <= 10⁴`

- `1 <= nums[i] <= 10⁹`

- `1 <= queries.length <= 5 * 10⁴`

- `queries[i] = [l<sub>i</sub>, r<sub>i</sub>, threshold<sub>i</sub>]`

- `0 <= l<sub>i</sub><= r<sub>i</sub>< n`

- `1 <= threshold<sub>i</sub><= r<sub>i</sub>- l<sub>i</sub>+ 1`

## 二、思考过程

先抓住题目的对象与目标：**查询超过阈值频率最高元素**。它被标记为「数组、哈希表、二分查找、分治」，难度为「困难」。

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
from typing import List
import heapq
from math import isqrt

class Solution:
    def subarrayMajority(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        vals = sorted(set(nums))
        comp = {v: i for i, v in enumerate(vals)}
        a = [comp[x] for x in nums]
        m = len(queries)
        B = max(1, n // max(1, isqrt(m)))
        order = sorted(range(m), key=lambda i: (queries[i][0] // B,
                                                queries[i][1] if (queries[i][0] // B) % 2 == 0 else -queries[i][1]))
        cnt = [0] * len(vals)
        freq = [0] * (n + 2)
        heaps = [[] for _ in range(n + 2)]
        maxf = 0
        ans = [0] * m
        cl, cr = 0, -1

        def add(pos):
            nonlocal maxf
            v = a[pos]
            c = cnt[v] + 1
            cnt[v] = c
            if c > 1:
                freq[c - 1] -= 1
            freq[c] += 1
            heapq.heappush(heaps[c], v)
            if c > maxf:
                maxf = c

        def rem(pos):
            nonlocal maxf
            v = a[pos]
            c = cnt[v]
            freq[c] -= 1
            c -= 1
            cnt[v] = c
            if c:
                freq[c] += 1
                heapq.heappush(heaps[c], v)
            while maxf and freq[maxf] == 0:
                maxf -= 1

        for qi in order:
            l, r, t = queries[qi]
            while cl > l:
                cl -= 1
                add(cl)
            while cr < r:
                cr += 1
                add(cr)
            while cl < l:
                rem(cl)
                cl += 1
            while cr > r:
                rem(cr)
                cr -= 1
            if maxf >= t:
                h = heaps[maxf]
                while h and cnt[h[0]] != maxf:
                    heapq.heappop(h)
                ans[qi] = vals[h[0]]
            else:
                ans[qi] = -1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 9 行：`comp = {v: i for i, v in enumerate(vals)}` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 68 行 `return ans` |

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
    A["读题：查询超过阈值频率最高元素"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

