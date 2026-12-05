---
title: "4054. 统计影子数对 I"
problem_id: "4054"
slug: "count-shadow-pairs-i"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/count-shadow-pairs-i/"
generated: "2026-12-05"
---

# 4054. 统计影子数对 I

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-shadow-pairs-i/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`。

如果一对下标 `(i, j)` 满足以下所有条件，则称其为一个<strong>影子对</strong> ：

- `0 <= i < j < n`

- `nums[i] < nums[j]`

- <strong>不存在</strong> 下标 `k`，使得 `i < k < j` 且 `nums[k] < nums[i] < nums[j]`。

返回 <strong>影子对</strong> 的总数。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [3,1,4,1,5]

<strong>输出：</strong> 3

<strong>解释：</strong>

| (i, j) | nums[i] | nums[j] | 为何是影子对 |
| --- | --- | --- | --- |
| (1, 2) | 1 | 4 | 不存在满足 1 < k < 2 的下标 k |
| (1, 4) | 1 | 5 | nums[2] = 4 和 nums[3] = 1 都不小于 1 |
| (3, 4) | 1 | 5 | 不存在满足 3 < k < 4 的下标 k |

因此，答案为 3。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [6,7,6,6,7]

<strong>输出：</strong> 4

<strong>解释：</strong>

| (i, j) | nums[i] | nums[j] | 为何是影子对 |
| --- | --- | --- | --- |
| (0, 1) | 6 | 7 | 不存在满足 0 < k < 1 的下标 k |
| (0, 4) | 6 | 7 | nums[1] = 7 、 nums[2] = 6 和 nums[3] = 6 都不小于 6 |
| (2, 4) | 6 | 7 | nums[3] = 6 不小于 6 |
| (3, 4) | 6 | 7 | 不存在满足 3 < k < 4 的下标 k |

因此，答案为 4。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [1,2,3,4]

<strong>输出：</strong> 6

<strong>解释：</strong>

| (i, j) | nums[i] | nums[j] | 为何是影子对 |
| --- | --- | --- | --- |
| (0, 1) | 1 | 2 | 不存在满足 0 < k < 1 的下标 k |
| (0, 2) | 1 | 3 | nums[1] = 2 不小于 1 |
| (0, 3) | 1 | 4 | nums[1] = 2 和 nums[2] = 3 都不小于 1 |
| (1, 2) | 2 | 3 | 不存在满足 1 < k < 2 的下标 k |
| (1, 3) | 2 | 4 | nums[2] = 3 不小于 2 |
| (2, 3) | 3 | 4 | 不存在满足 2 < k < 3 的下标 k |

因此，答案为 6。

<strong>提示：</strong>

- `3 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**统计影子数对 I**。它被标记为「基础算法」，难度为「中等」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3

class Solution:
    def shadowPairs(self, nums: list[int]) -> int:
        n = len(nums)
        # nxt[i]: 右侧第一个比 nums[i] 小的位置，没有则为 n
        nxt = [n] * n
        st = []
        for i in range(n - 1, -1, -1):
            while st and nums[st[-1]] >= nums[i]:
                st.pop()
            nxt[i] = st[-1] if st else n
            st.append(i)
        # 按值降序加入位置，BIT 统计位置区间内的数量
        bit = [0] * (n + 2)

        def add(p):
            p += 1
            while p <= n + 1:
                bit[p] += 1
                p += p & (-p)

        def qsum(p):  # [0, p)
            s = 0
            while p > 0:
                s += bit[p]
                p -= p & (-p)
            return s

        order = sorted(range(n), key=lambda i: -nums[i])
        queries = sorted(range(n), key=lambda i: -nums[i])
        ans = 0
        ptr = 0
        for i in queries:
            while ptr < n and nums[order[ptr]] > nums[i]:
                add(order[ptr])
                ptr += 1
            hi = nxt[i] - 1
            if hi >= i + 1:
                ans += qsum(hi + 1) - qsum(i + 1)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 8 行：`for i in range(n - 1, -1, -1):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 27 行 `return s`；第 40 行 `return ans` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：统计影子数对 I"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

