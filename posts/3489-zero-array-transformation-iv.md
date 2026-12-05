---
title: "3489. 零数组变换 IV"
problem_id: "3489"
slug: "zero-array-transformation-iv"
difficulty: "中等"
category: "动态规划"
tags: ["数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/zero-array-transformation-iv/"
generated: "2026-12-05"
---

# 3489. 零数组变换 IV

> **难度**：中等　**主题**：数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/zero-array-transformation-iv/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums` 和一个二维数组 `queries` ，其中 `queries[i] = [l<sub>i</sub>, r<sub>i</sub>, val<sub>i</sub>]`。

每个 `queries[i]` 表示以下操作在 `nums` 上执行：

- 从数组 `nums` 中选择范围 `[l<sub>i</sub>, r<sub>i</sub>]` 内的一个下标子集。

- 将每个选中下标处的值减去 <strong>正好</strong> `val<sub>i</sub>`。

<strong>零数组</strong> 是指所有元素都等于 0 的数组。

返回使得经过前 `k` 个查询（按顺序执行）后，`nums` 转变为 <strong>零数组</strong> 的最小可能 <strong>非负</strong> 值 `k`。如果不存在这样的 `k`，返回 -1。

数组的 <strong>子集</strong> 是指从数组中选择的一些元素（可能为空）。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [2,0,2], queries = [[0,2,1],[0,2,1],[1,1,3]]

<strong>输出：</strong> 2

<strong>解释：</strong>

- <strong>对于查询 0 （l = 0, r = 2, val = 1）：</strong>

- 将下标 `[0, 2]` 的值减 1。

- 数组变为 `[1, 0, 1]`。

- <strong>对于查询 1 （l = 0, r = 2, val = 1）：</strong>

- 将下标 `[0, 2]` 的值减 1。

- 数组变为 `[0, 0, 0]`，这就是一个零数组。因此，最小的 `k` 值为 2。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [4,3,2,1], queries = [[1,3,2],[0,2,1]]

<strong>输出：</strong> -1

<strong>解释：</strong>

即使执行完所有查询，也无法使 `nums` 变为零数组。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [1,2,3,2,1], queries = [[0,1,1],[1,2,1],[2,3,2],[3,4,1],[4,4,1]]

<strong>输出：</strong> 4

<strong>解释：</strong>

- <strong>对于查询 0 （l = 0, r = 1, val = 1）：</strong>

- 将下标 `[0, 1]` 的值减 1。

- 数组变为 `[0, 1, 3, 2, 1]`。

- <strong>对于查询 1 （l = 1, r = 2, val = 1）：</strong>

- 将下标 `[1, 2]` 的值减 1。

- 数组变为 `[0, 0, 2, 2, 1]`。

- <strong>对于查询 2 （l = 2, r = 3, val = 2）：</strong>

- 将下标 `[2, 3]` 的值减 2。

- 数组变为 `[0, 0, 0, 0, 1]`。

- <strong>对于查询 3 （l = 3, r = 4, val = 1）：</strong>

- 将下标 `4` 的值减 1。

- 数组变为 `[0, 0, 0, 0, 0]`。因此，最小的 `k` 值为 4。

<strong>示例 4：</strong>

<strong>输入：</strong> nums = [1,2,3,2,6], queries = [[0,1,1],[0,2,1],[1,4,2],[4,4,4],[3,4,1],[4,4,5]]

<strong>输出：</strong> 4

<strong>提示：</strong>

- `1 <= nums.length <= 10`

- `0 <= nums[i] <= 1000`

- `1 <= queries.length <= 1000`

- `queries[i] = [l<sub>i</sub>, r<sub>i</sub>, val<sub>i</sub>]`

- `0 <= l<sub>i</sub><= r<sub>i</sub>< nums.length`

- `1 <= val<sub>i</sub><= 10`

## 二、思考过程

先抓住题目的对象与目标：**零数组变换 IV**。它被标记为「数组、动态规划」，难度为「中等」。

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
from typing import List

class Solution:
    def minZeroArray(self, nums: List[int], queries: List[List[int]]) -> int:
        n = len(nums)
        if all(x == 0 for x in nums):
            return 0

        def ok(k):
            for i in range(n):
                need = nums[i]
                bits = 1
                mask = (1 << (need + 1)) - 1
                for qi in range(k):
                    l, r, v = queries[qi]
                    if l <= i <= r:
                        bits |= (bits << v) & mask
                if (bits >> need) & 1 == 0:
                    return False
            return True

        if not ok(len(queries)):
            return -1
        lo, hi = 0, len(queries)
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
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 6 行：`if all(x == 0 for x in nums):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return 0`；第 19 行 `return False` |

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
    A["读题：零数组变换 IV"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

