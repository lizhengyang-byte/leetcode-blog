---
title: "3909. 比较双调部分的和"
problem_id: "3909"
slug: "compare-sums-of-bitonic-parts"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/compare-sums-of-bitonic-parts/"
generated: "2026-12-05"
---

# 3909. 比较双调部分的和

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/compare-sums-of-bitonic-parts/)

## 一、题意与约束

给你一个长度为 `n` 的 <strong>双调</strong> 数组 `nums`。

将数组分为 <strong>两</strong> 部分：

- <strong>递增部分</strong>：从下标 0 到峰值元素（包含）。

- <strong>递减部分</strong>：从峰值元素到下标 `n - 1`（包含）。

峰值元素同时属于这两部分。

返回：

- 如果 <strong>递增</strong> 部分的和更大，返回 0。

- 如果 <strong>递减</strong> 部分的和更大，返回 1。

- 如果两部分的和 <strong>相等</strong>，返回 -1。

<strong>注意</strong>：

- <strong>双调</strong> 数组是指在达到 <strong>单个峰值</strong> 元素之前 <strong>严格递增</strong>，然后 <strong>严格递减</strong> 的数组。

- 如果一个数组的每个元素都 <strong>严格大于</strong> 它的 <strong>前一个</strong> 元素（如果存在），则称该数组是 <strong>严格递增</strong> 的。

- 如果一个数组的每个元素都 <strong>严格小于</strong> 它的 <strong>前一个</strong> 元素（如果存在），则称该数组是 <strong>严格递减</strong> 的。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,3,2,1]

<strong>输出：</strong> 1

<strong>解释：</strong>

- 峰值元素是 `nums[1] = 3`

- 递增部分 = `[1, 3]`，和为 `1 + 3 = 4`

- 递减部分 = `[3, 2, 1]`，和为 `3 + 2 + 1 = 6`

- 因为递减部分的和更大，返回 1。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [2,4,5,2]

<strong>输出：</strong> 0

<strong>解释：</strong>

- 峰值元素是 `nums[2] = 5`

- 递增部分 = `[2, 4, 5]`，和为 `2 + 4 + 5 = 11`

- 递减部分 = `[5, 2]`，和为 `5 + 2 = 7`

- 因为递增部分的和更大，返回 0。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [1,2,4,3]

<strong>输出：</strong> -1

<strong>解释：</strong>

- 峰值元素是 `nums[2] = 4`

- 递增部分 = `[1, 2, 4]`，和为 `1 + 2 + 4 = 7`

- 递减部分 = `[4, 3]`，和为 `4 + 3 = 7`

- 因为两部分的和相等，返回 -1。

<strong>提示：</strong>

- `3 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁹`

- `nums` 是一个双调数组。

## 二、思考过程

先抓住题目的对象与目标：**比较双调部分的和**。它被标记为「基础算法」，难度为「中等」。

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
from typing import List

class Solution:
    def compareBitonicSums(self, nums: List[int]) -> int:
        peak = len(nums) - 1
        for i in range(len(nums) - 1):
            if nums[i] > nums[i + 1]:
                peak = i
                break
        left = sum(nums[:peak + 1])
        right = sum(nums[peak:])
        if left > right:
            return 0
        if right > left:
            return 1
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 6 行：`for i in range(len(nums) - 1):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `return 0`；第 15 行 `return 1` |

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
    A["读题：比较双调部分的和"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

