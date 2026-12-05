---
title: "4074. 和为目标值的最大乘积对"
problem_id: "4074"
slug: "maximum-product-pair-with-target-sum"
difficulty: "简单"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-product-pair-with-target-sum/"
generated: "2026-12-05"
---

# 4074. 和为目标值的最大乘积对

> **难度**：简单　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-product-pair-with-target-sum/)

## 一、题意与约束

给你一个整数数组 `nums` 和一个整数 `target`。

当一个由 <strong>不同</strong>下标组成的二元组 `(i, j)` 满足以下条件，称它是 <strong>有效的</strong>：

- `nums[i] + nums[j] == target`

- `nums[i] > nums[j]`

返回一个 <strong>有效的</strong>二元组 `[i, j]`，使其 <strong>乘积</strong> `nums[i] * nums[j]` 在所有有效二元组中是 <strong>最大</strong>的。如果不存在有效的二元组，返回 `[-1, -1]`。

如果有多个有效二元组都能达到 <strong>最大</strong>乘积，你可以返回其中的 <strong>任意一个</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,2,3,4], target = 5

<strong>输出：</strong> [2,1]

<strong>解释：</strong>

存在 2 个有效的二元组：

| 序号 | (i, j) | nums[i] | nums[j] | 和 | 积 |
| --- | --- | --- | --- | --- | --- |
| 1 | (3, 0) | 4 | 1 | 5 | 4 |
| 2 | (2, 1) | 3 | 2 | 5 | 6 |

两个二元组的和均为 5 且满足 `nums[i] > nums[j]`。第二个二元组的乘积更大，`3 * 2 = 6`，因此答案是 `[2, 1]`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [-3,-1,4,2], target = 1

<strong>输出：</strong> [3,1]

<strong>解释：</strong>

存在 2 个有效的二元组：

| 序号 | (i, j) | nums[i] | nums[j] | 和 | 积 |
| --- | --- | --- | --- | --- | --- |
| 1 | (2, 0) | 4 | -3 | 1 | -12 |
| 2 | (3, 1) | 2 | -1 | 1 | -2 |

由于 `-2 > -12`，因此选择下标 `(3, 1)` 对应的二元组，答案是 `[3, 1]`。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [3,3,5], target = 6

<strong>输出：</strong> [-1,-1]

<strong>解释：</strong>

不存在有效的二元组，因为 `nums[0]` 和 `nums[1]` 的和虽然为 6，但它们是相等的。

<strong>提示：</strong>

- `2 <= nums.length <= 100`

- `-100 <= nums[i], target <= 100`

## 二、思考过程

先抓住题目的对象与目标：**和为目标值的最大乘积对**。它被标记为「基础算法」，难度为「简单」。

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
    def maxProductPair(self, nums: list[int], target: int) -> list[int]:
        n = len(nums); best = -10**18; bi = bj = -1
        for i in range(n):
            for j in range(n):
                if i != j and nums[i] + nums[j] == target and nums[i] > nums[j]:
                    p = nums[i] * nums[j]
                    if p > best:
                        best = p; bi, bj = i, j
        return [bi, bj]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`for i in range(n):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return [bi, bj]` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n²) 或更高（存在嵌套扫描）
- **空间**：O(n) 或 O(n²)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：和为目标值的最大乘积对"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

