---
title: "3356. 零数组变换 II"
problem_id: "3356"
slug: "zero-array-transformation-ii"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "双指针", "二分查找", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/zero-array-transformation-ii/"
generated: "2026-12-05"
---

# 3356. 零数组变换 II

> **难度**：中等　**主题**：数组 · 双指针 · 二分查找 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/zero-array-transformation-ii/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个二维数组 `queries`，其中 `queries[i] = [l<sub>i</sub>, r<sub>i</sub>, val<sub>i</sub>]`。

每个 `queries[i]` 表示在 `nums` 上执行以下操作：

- 将 `nums` 中 `[l<sub>i</sub>, r<sub>i</sub>]` 范围内的每个下标对应元素的值 <strong>最多</strong>减少 `val<sub>i</sub>`。

- 每个下标的减少的数值可以<strong>独立</strong>选择。

<strong>零数组</strong>是指所有元素都等于 0 的数组。

返回 `k` 可以取到的 <strong>最小</strong><strong>非负</strong>值，使得在 <strong>顺序</strong>处理前 `k` 个查询后，`nums` 变成 <strong>零数组</strong>。如果不存在这样的 `k`，则返回 -1。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [2,0,2], queries = [[0,2,1],[0,2,1],[1,1,3]]

<strong>输出：</strong> 2

<strong>解释：</strong>

- <strong>对于 i = 0（l = 0, r = 2, val = 1）：</strong>

- 在下标 `[0, 1, 2]` 处分别减少 `[1, 0, 1]`。

- 数组将变为 `[1, 0, 1]`。

- <strong>对于 i = 1（l = 0, r = 2, val = 1）：</strong>

- 在下标 `[0, 1, 2]` 处分别减少 `[1, 0, 1]`。

- 数组将变为 `[0, 0, 0]`，这是一个零数组。因此，`k` 的最小值为 2。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [4,3,2,1], queries = [[1,3,2],[0,2,1]]

<strong>输出：</strong> -1

<strong>解释：</strong>

- <strong>对于 i = 0（l = 1, r = 3, val = 2）：</strong>

- 在下标 `[1, 2, 3]` 处分别减少 `[2, 2, 1]`。

- 数组将变为 `[4, 1, 0, 0]`。

- <strong>对于 i = 1（l = 0, r = 2, val = 1）：</strong>

- 在下标 `[0, 1, 2]` 处分别减少 `[1, 1, 0]`。

- 数组将变为 `[3, 0, 0, 0]`，这不是一个零数组。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `0 <= nums[i] <= 5 * 10⁵`

- `1 <= queries.length <= 10⁵`

- `queries[i].length == 3`

- `0 <= l<sub>i</sub><= r<sub>i</sub>< nums.length`

- `1 <= val<sub>i</sub><= 5`

## 二、思考过程

先抓住题目的对象与目标：**零数组变换 II**。它被标记为「数组、双指针、二分查找、前缀和」，难度为「中等」。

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
    def minZeroArray(self, nums: List[int], queries: List[List[int]]) -> int:
        n = len(nums)
        qn = len(queries)
        def ok(k):
            d = [0] * (n + 1)
            for i in range(k):
                l, r, v = queries[i]
                d[l] += v
                d[r + 1] -= v
            cur = 0
            for i in range(n):
                cur += d[i]
                if nums[i] > cur:
                    return False
            return True
        if not ok(qn):
            return -1
        lo, hi = 0, qn
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 7 行：`for i in range(k):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return False`；第 16 行 `return True` |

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
    A["读题：零数组变换 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

