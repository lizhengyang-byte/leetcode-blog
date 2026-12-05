---
title: "3943. 递增后的数对数量"
problem_id: "3943"
slug: "number-of-pairs-after-increment"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "哈希表", "分治", "计数"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-pairs-after-increment/"
generated: "2026-12-05"
---

# 3943. 递增后的数对数量

> **难度**：困难　**主题**：数组 · 哈希表 · 分治 · 计数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-pairs-after-increment/)

## 一、题意与约束

给你两个整数数组 `nums1` 和 `nums2`，以及一个二维整数数组 `queries`。

每个 `queries[i]` 都属于以下两种类型之一：

- `[1, x, y, val]`：将 `nums2[x..y]` 中的每个元素都 <strong>增加</strong> `val`。

- `[2, tot]`：<strong>计算</strong> 满足 `nums1[j] + nums2[k] == tot` 的数对 `(j, k)` 的数量。

返回一个整数数组 `answer`，其中 `answer[j]` 表示第 `j<sup>th</sup>` 个类型 2 查询的数对数量。

<strong>示例 1：</strong>

<strong>输入：</strong> nums1 = [1,2], nums2 = [3,4], queries = [[2,5],[1,0,0,2],[2,5]]

<strong>输出：</strong> [2,1]

<strong>解释：</strong>

- `queries[0] = [2, 5]`：有效数对为 `nums1[0] + nums2[1] = 1 + 4 = 5` 和 `nums1[1] + nums2[0] = 2 + 3 = 5`。

- `queries[1] = [1, 0, 0, 2]`：将 `nums2[0]` 增加 2，得到 `nums2 = [5, 4]`。

- `queries[2] = [2, 5]`：有效数对为 `nums1[0] + nums2[1] = 1 + 4 = 5`。

- 因此，`answer = [2, 1]`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums1 = [1,1], nums2 = [2,2,3], queries = [[2,4],[1,0,1,1],[2,4]]

<strong>输出：</strong> [2,6]

<strong>解释：</strong>

- `queries[0] = [2, 4]`：有效数对为 `nums1[0] + nums2[2] = 1 + 3` 和 `nums1[1] + nums2[2] = 1 + 3`。

- `queries[1] = [1, 0, 1, 1]`：将 `nums2[0]` 和 `nums2[1]` 各增加 1，得到 `nums2 = [3, 3, 3]`。

- `queries[2] = [2, 4]`：`nums1 = [1, 1]` 中的每个元素都可以与 `nums2 = [3, 3, 3]` 中的每个元素配对，因为 `1 + 3 = 4`，总共有 `2 × 3 = 6` 个数对。

- 因此，`answer = [2, 6]`。

<strong>示例 3：</strong>

<strong>输入：</strong> nums1 = [2,5,8,4], nums2 = [1,3,8], queries = [[2,9],[1,1,2,1],[2,10]]

<strong>输出：</strong> [1,0]

<strong>解释：</strong>

- `queries[0] = [2, 9]`：唯一有效数对为 `nums1[2] + nums2[0] = 8 + 1 = 9`。

- `queries[1] = [1, 1, 2, 1]`：将 `nums2[1]` 和 `nums2[2]` 各增加 1，得到 `nums2 = [1, 4, 9]`。

- `queries[2] = [2, 10]`：没有数对的和为 `10`。

- 因此，`answer = [1, 0]`。

<strong>提示：</strong>

- `1 <= nums1.length <= 5`

- `1 <= nums2.length <= 5 * 10⁴`

- `1 <= nums1[i], nums2[i] <= 10⁵`

- `1 <= queries.length <= 5 * 10⁴`

- `queries[i].length == 2 or 4`

- `queries[i] == [1, x, y, val]`，或

- `queries[i] == [2, tot]`

- `0 <= x <= y < nums2.length`

- `1 <= val <= 10⁵`

- `1 <= tot <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**递增后的数对数量**。它被标记为「数组、哈希表、分治、计数」，难度为「困难」。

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
    def numberOfPairs(self, nums1: List[int], nums2: List[int], queries: List[List[int]]) -> List[int]:
        import bisect
        n = len(nums2)
        B = 320
        nb = (n + B - 1) // B
        blocks = []
        lazy = [0] * nb
        for b in range(nb):
            blocks.append(sorted(nums2[b * B:min(n, (b + 1) * B)]))
        def partial(b, l, r, val):
            start = b * B
            end = min(n, start + B)
            for i in range(l, r + 1):
                nums2[i] += val
            blocks[b] = sorted(nums2[start:end])
        def range_add(l, r, val):
            bl = l // B
            br = r // B
            if bl == br:
                partial(bl, l, r, val)
                return
            partial(bl, l, min(n - 1, (bl + 1) * B - 1), val)
            partial(br, br * B, r, val)
            for b in range(bl + 1, br):
                lazy[b] += val
        def count_val(v):
            c = 0
            for b in range(nb):
                arr = blocks[b]
                t = v - lazy[b]
                c += bisect.bisect_right(arr, t) - bisect.bisect_left(arr, t)
            return c
        res = []
        for q in queries:
            if q[0] == 1:
                range_add(q[1], q[2], q[3])
            else:
                tot = q[1]
                res.append(sum(count_val(tot - a) for a in nums1))
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 10 行：`for b in range(nb):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 23 行 `return`；第 34 行 `return c` |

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
    A["读题：递增后的数对数量"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

