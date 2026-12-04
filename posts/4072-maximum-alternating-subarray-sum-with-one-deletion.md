---
title: "4072. 一次删除后的最大交替子数组和"
problem_id: "4072"
slug: "maximum-alternating-subarray-sum-with-one-deletion"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-alternating-subarray-sum-with-one-deletion/"
generated: "2026-12-04"
---

# 4072. 一次删除后的最大交替子数组和

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-alternating-subarray-sum-with-one-deletion/)

## 一、题意与约束

给你一个整数数组 `nums`。

你最多可以从 `nums` 中删除 <strong>一个</strong>元素，然后在剩下数组里选一个 <strong>子数组</strong>。

返回所选子数组的最大可能 <strong>交替和</strong>。

<strong>子数组</strong>是数组中连续的 <strong>非空</strong>元素序列。

数组的 <strong>交替和</strong>是其偶数下标处元素之和减去奇数下标处元素之和。在计算其交替和之前，所选子数组会<strong>从 0 开始重新编下标</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [5,-5,1]

<strong>输出：</strong> 11

<strong>解释：</strong>

选择不删除元素，并选择整个数组。其交替和为 `5 - (-5) + 1 = 11`，这是最大可能的值。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [10,-5,-100]

<strong>输出：</strong> 110

<strong>解释：</strong>

删除 `nums[1] = -5` 得到 `[10,-100]`，然后选择整个所得数组。其交替和为 `10 - (-100) = 110`，这是最大可能的值。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [4,7]

<strong>输出：</strong> 7

<strong>解释：</strong>

选择不删除元素，并选择子数组 `[7]`。其交替和为 7，这是最大可能的值。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `-10⁵<= nums[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**一次删除后的最大交替子数组和**。它被标记为「基础算法」，难度为「中等」。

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
    def maxAlternatingSum(self, nums: List[int]) -> int:
        n = len(nums)
        NEG = float('-inf')
        ans = nums[0]
        # states for index i: A0,A1 (no deletion used), B0,B1 (deletion used at some j <= i-1)
        A0 = nums[0]
        A1 = NEG
        B0 = NEG
        B1 = NEG
        Am1_0 = NEG  # states at i-2
        Am1_1 = NEG
        ans = max(ans, A0)
        for i in range(1, n):
            x = nums[i]
            nA0 = max(x, A1 + x)
            nA1 = A0 - x
            nB0 = NEG
            nB1 = NEG
            # continue subarray from i-1 with deletion already used
            if B1 != NEG:
                nB0 = B1 + x
            if B0 != NEG:
                nB1 = B0 - x
            # deletion at i-1: from i-2 states, element i has offset parity flipped
            if Am1_0 != NEG:
                nB1 = max(nB1, Am1_0 - x)
            if Am1_1 != NEG:
                nB0 = max(nB0, Am1_1 + x)
            Am1_0, Am1_1 = A0, A1
            A0, A1, B0, B1 = nA0, nA1, nB0, nB1
            for v in (A0, A1, B0, B1):
                if v > ans:
                    ans = v
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 7 行：`# states for index i: A0,A1 (no deletion used), B0,B1 (deletion used at some j <= i-1)` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 36 行 `return ans` |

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
    A["读题：一次删除后的最大交替子数组和"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

