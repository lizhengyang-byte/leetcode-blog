---
title: "2569. 更新数组后处理求和查询"
problem_id: "2569"
slug: "handling-sum-queries-after-update"
difficulty: "困难"
category: "树与递归"
tags: ["线段树", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/handling-sum-queries-after-update/"
generated: "2026-12-05"
---

# 2569. 更新数组后处理求和查询

> **难度**：困难　**主题**：线段树 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/handling-sum-queries-after-update/)

## 一、题意与约束

给你两个下标从 <strong>0</strong> 开始的数组 `nums1` 和 `nums2` ，和一个二维数组 `queries` 表示一些操作。总共有 3 种类型的操作：

- 操作类型 1 为 `queries[i] = [1, l, r]` 。你需要将 `nums1` 从下标 `l` 到下标 `r` 的所有 `0` 反转成 `1` 并且所有 `1` 反转成 `0` 。`l` 和 `r` 下标都从 <strong>0</strong> 开始。

- 操作类型 2 为 `queries[i] = [2, p, 0]` 。对于 `0 <= i < n` 中的所有下标，令 `nums2[i] = nums2[i] + nums1[i] * p` 。

- 操作类型 3 为 `queries[i] = [3, 0, 0]` 。求 `nums2` 中所有元素的和。

请你返回一个 <em>数组</em>，包含 <em>所有第三种操作类型</em>的答案。

<strong>示例 1：</strong>

```
输入：nums1 = [1,0,1], nums2 = [0,0,0], queries = [[1,1,1],[2,1,0],[3,0,0]]
输出：[3]
解释：第一个操作后 nums1 变为 [1,1,1] 。第二个操作后，nums2 变成 [1,1,1] ，所以第三个操作的答案为 3 。所以返回 [3] 。
```

<strong>示例 2：</strong>

```
输入：nums1 = [1], nums2 = [5], queries = [[2,0,0],[3,0,0]]
输出：[5]
解释：第一个操作后，nums2 保持不变为 [5] ，所以第二个操作的答案是 5 。所以返回 [5] 。
```

<strong>提示：</strong>

- `1 <= nums1.length,nums2.length <= 10⁵`

- `nums1.length = nums2.length`

- `1 <= queries.length <= 10⁵`

- `queries[i].length = 3`

- `0 <= l <= r <= nums1.length - 1`

- `0 <= p <= 10⁶`

- `0 <= nums1[i] <= 1`

- `0 <= nums2[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**更新数组后处理求和查询**。它被标记为「线段树、数组」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3

class Solution:
    def handleQuery(self, nums1: list, nums2: list, queries: list) -> list:
        n = len(nums1)
        size = 1
        log = 0
        while size < n:
            size <<= 1
            log += 1
        width = [0] * (2 * size)
        d = [0] * (2 * size)
        lz = [0] * (2 * size)
        for i in range(n):
            width[size + i] = 1
            d[size + i] = nums1[i]
        for k in range(size - 1, 0, -1):
            width[k] = width[2 * k] + width[2 * k + 1]
            d[k] = d[2 * k] + d[2 * k + 1]

        def all_apply(k):
            d[k] = width[k] - d[k]
            if k < size:
                lz[k] ^= 1

        def push(k):
            if lz[k]:
                all_apply(2 * k)
                all_apply(2 * k + 1)
                lz[k] = 0

        def update(k):
            d[k] = d[2 * k] + d[2 * k + 1]

        total = sum(nums2)
        res = []
        for q in queries:
            typ = q[0]
            if typ == 1:
                l = q[1] + size
                r = q[2] + 1 + size
                l0, r0 = l, r
                for i in range(log, 0, -1):
                    if ((l0 >> i) << i) != l0:
                        push(l0 >> i)
                    if ((r0 >> i) << i) != r0:
                        push((r0 - 1) >> i)
                while l < r:
                    if l & 1:
                        all_apply(l)
                        l += 1
                    if r & 1:
                        r -= 1
                        all_apply(r)
                    l >>= 1
                    r >>= 1
                for i in range(1, log + 1):
                    if ((l0 >> i) << i) != l0:
                        update(l0 >> i)
                    if ((r0 >> i) << i) != r0:
                        update((r0 - 1) >> i)
            elif typ == 2:
                total += q[1] * d[1]
            else:
                res.append(total)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 7 行：`while size < n:` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 65 行 `return res` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：更新数组后处理求和查询"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

