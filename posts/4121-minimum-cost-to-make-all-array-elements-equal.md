---
title: "4121. 使数组中所有元素相等的最小成本"
problem_id: "4121"
slug: "minimum-cost-to-make-all-array-elements-equal"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-to-make-all-array-elements-equal/"
generated: "2026-12-04"
---

# 4121. 使数组中所有元素相等的最小成本

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-to-make-all-array-elements-equal/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`。

你可以从以下操作中 <strong>任意</strong> 选择，执行 <strong>任意</strong> 次，顺序 <strong>任意</strong>。

- <strong>前缀操作</strong>：选择一个满足 `0 < i < n - 1` 的下标 `i`，将下标从 0 到 `i - 1` 的 <strong>所有</strong> 元素设为 `nums[i]`。该操作的成本为 `i * nums[i]`。

- <strong>后缀操作</strong>：选择一个满足 `0 < i < n - 1` 的下标 `i`，将下标从 `i + 1` 到 `n - 1` 的 <strong>所有</strong> 元素设为 `nums[i]`。该操作的成本为 `(n - i - 1) * nums[i]`。

操作的成本根据 `nums[i]` 的 <strong>当前</strong> 值计算。所选前缀或后缀中的每个元素都计入成本，即使该元素已经等于 `nums[i]`。

返回使 `nums` 中 <strong>所有</strong> 元素都相等所需的 <strong>最小总成本</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,3]

<strong>输出：</strong> 4

<strong>解释：</strong>

以下是一种达到最小成本的操作序列：

| nums | 操作 | i | 修改后的 nums | 成本 |
| --- | --- | --- | --- | --- |
| [1, 2, 3] | 后缀 | 1 | [1, 2, 2] | (3 - 1 - 1) * 2 = 2 |
| [1, 2, 2] | 前缀 | 1 | [2, 2, 2] | 1 * 2 = 2 |

因此，总成本为 `2 + 2 = 4`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [3,3,3,6,3,3]

<strong>输出：</strong> 9

<strong>解释：</strong>

以下是一种达到最小成本的操作序列：

| nums | 操作 | i | 修改后的 nums | 成本 |
| --- | --- | --- | --- | --- |
| [3, 3, 3, 6, 3, 3] | 后缀 | 2 | [3, 3, 3, 3, 3, 3] | (6 - 2 - 1) * 3 = 9 |

因此，总成本为 9。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [3,4,4,5,4,4,3]

<strong>输出：</strong> 20

<strong>解释：</strong>

以下是一种达到最小成本的操作序列：

| nums | 操作 | i | 修改后的 nums | 成本 |
| --- | --- | --- | --- | --- |
| [3, 4, 4, 5, 4, 4, 3] | 前缀 | 4 | [4, 4, 4, 4, 4, 4, 3] | 4 * 4 = 16 |
| [4, 4, 4, 4, 4, 4, 3] | 后缀 | 5 | [4, 4, 4, 4, 4, 4, 4] | (7 - 5 - 1) * 4 = 4 |

因此，总成本为 `16 + 4 = 20`。

<strong>提示：</strong>

- `3 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**使数组中所有元素相等的最小成本**。它被标记为「基础算法」，难度为「中等」。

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
    def minCost(self, nums: List[int]) -> int:
        n = len(nums)
        INF = float('inf')
        ans = INF
        i = 0
        while i < n:
            j = i
            while j + 1 < n and nums[j + 1] == nums[i]:
                j += 1
            v = nums[i]
            left = 0 if i == 0 else (i if i <= n - 2 else None)
            right = 0 if j == n - 1 else ((n - 1 - j) if j >= 1 else None)
            if left is not None and right is not None:
                cand = (left + right) * v
                if cand < ans:
                    ans = cand
            i = j + 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 8 行：`while i < n:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return ans` |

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
    A["读题：使数组中所有元素相等的最小成本"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

