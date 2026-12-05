---
title: "3748. 统计稳定子数组的数目"
problem_id: "3748"
slug: "count-stable-subarrays"
difficulty: "困难"
category: "二分查找"
tags: ["数组", "二分查找", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-stable-subarrays/"
generated: "2026-12-05"
---

# 3748. 统计稳定子数组的数目

> **难度**：困难　**主题**：数组 · 二分查找 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-stable-subarrays/)

## 一、题意与约束

给你一个整数数组 `nums`。

如果 `nums` 的一个 <strong>子数组</strong>中 <strong>没有逆序对</strong>，即不存在满足 `i < j` 且 `nums[i] > nums[j]` 的下标对，则该子数组被称为 <strong>稳定</strong>子数组。

同时给你一个长度为 `q` 的 <strong>二维整数数组</strong> `queries`，其中每个 `queries[i] = [l<sub>i</sub>, r<sub>i</sub>]` 表示一个查询。对于每个查询 `[l<sub>i</sub>, r<sub>i</sub>]`，请你计算完全包含在 `nums[l<sub>i</sub>..r<sub>i</sub>]` 内的 <strong>稳定子数组</strong>的数量。

返回一个长度为 `q` 的整数数组 `ans`，其中 `ans[i]` 是第 `i` 个查询的答案。

<strong>注意</strong>：

- <strong>子数组</strong>是数组中一个连续且 <strong>非空</strong>的元素序列。

- 单个元素的子数组被认为是稳定的。

<strong>示例 1：</strong>

<strong>输入：</strong>nums = [3,1,2], queries = [[0,1],[1,2],[0,2]]

<strong>输出：</strong>[2,3,4]

<strong>解释：</strong>

- 对于 `queries[0] = [0, 1]`，子数组为 `[nums[0], nums[1]] = [3, 1]`。

- 稳定子数组包括 `[3]` 和 `[1]`。稳定子数组的总数为 2。

- 对于 `queries[1] = [1, 2]`，子数组为 `[nums[1], nums[2]] = [1, 2]`。

- 稳定子数组包括 `[1]`、`[2]` 和 `[1, 2]`。稳定子数组的总数为 3。

- 对于 `queries[2] = [0, 2]`，子数组为 `[nums[0], nums[1], nums[2]] = [3, 1, 2]`。

- 稳定子数组包括 `[3]`、`[1]`、`[2]` 和 `[1, 2]`。稳定子数组的总数为 4。

因此，`ans = [2, 3, 4]`。

<strong>示例 2：</strong>

<strong>输入：</strong>nums = [2,2], queries = [[0,1],[0,0]]

<strong>输出：</strong>[3,1]

<strong>解释：</strong>

- 对于 `queries[0] = [0, 1]`，子数组为 `[nums[0], nums[1]] = [2, 2]`。

- 稳定子数组包括 `[2]`、`[2]` 和 `[2, 2]`。稳定子数组的总数为 3。

- 对于 `queries[1] = [0, 0]`，子数组为 `[nums[0]] = [2]`。

- 稳定子数组包括 `[2]`。稳定子数组的总数为 1。

因此，`ans = [3, 1]`。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `queries[i] = [l<sub>i</sub>, r<sub>i</sub>]`

- `0 <= l<sub>i</sub><= r<sub>i</sub><= nums.length - 1`

## 二、思考过程

先抓住题目的对象与目标：**统计稳定子数组的数目**。它被标记为「数组、二分查找、前缀和」，难度为「困难」。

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
    def countStableSubarrays(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        import bisect
        n = len(nums)
        R = [0] * n
        R[n - 1] = n - 1
        for i in range(n - 2, -1, -1):
            R[i] = R[i + 1] if nums[i] <= nums[i + 1] else i
        A = [0] * (n + 1)
        B = [0] * (n + 1)
        for i in range(n):
            A[i + 1] = A[i] + (R[i] - i + 1)
            B[i + 1] = B[i] + i
        res = []
        for l, r in queries:
            p = bisect.bisect_right(R, r, l, r + 1) - 1
            ans = A[p + 1] - A[l]
            cnt = r - p
            if cnt > 0:
                ans += (r + 1) * cnt - (B[r + 1] - B[p + 1])
            res.append(ans)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`for i in range(n - 2, -1, -1):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 23 行 `return res` |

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
    A["读题：统计稳定子数组的数目"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

