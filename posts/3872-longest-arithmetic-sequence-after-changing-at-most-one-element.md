---
title: "3872. 替换最多一个元素后的最长等差子数组"
problem_id: "3872"
slug: "longest-arithmetic-sequence-after-changing-at-most-one-element"
difficulty: "中等"
category: "回溯与搜索"
tags: ["数组", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/"
generated: "2026-12-04"
---

# 3872. 替换最多一个元素后的最长等差子数组

> **难度**：中等　**主题**：数组 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/)

## 一、题意与约束

给你一个整数数组 `nums`。

如果子数组中相邻元素的差值是一个常数，那么这个子数组被称为 <strong>等差子数组</strong>。

你可以将 `nums` 中的<strong>最多 一个</strong>元素替换为任意一个<strong>整数</strong>。然后，从 `nums` 中选择一个等差子数组。

返回一个整数，该整数表示你可以选择的 <strong>最长</strong>等差子数组的长度。

<strong>子数组</strong> 是数组中一段连续的元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [9,7,5,10,1]

<strong>输出：</strong> 5

<strong>解释：</strong>

- 将 `nums[3] = 10` 替换为 3，数组变为 `[9, 7, 5, 3, 1]`。

- 选择子数组 `[9, 7, 5, 3, 1]`，它是等差数组，相邻元素的公差为 -2。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,2,6,7]

<strong>输出：</strong> 3

<strong>解释：</strong>

- 将 `nums[0] = 1` 替换为 -2，数组变为 `[-2, 2, 6, 7]`。

- 选择子数组 `[-2, 2, 6, 7]`，它是等差数组，相邻元素的公差为 4。

<strong>提示：</strong>

- `4 <= nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**替换最多一个元素后的最长等差子数组**。它被标记为「数组、枚举」，难度为「中等」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3

from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        d = [0] * n
        for i in range(1, n):
            d[i] = nums[i] - nums[i - 1]
        f = [2] * n
        g = [2] * n
        f[0] = g[n - 1] = 1
        for i in range(2, n):
            if d[i] == d[i - 1]:
                f[i] = f[i - 1] + 1
        for i in range(n - 3, -1, -1):
            if d[i + 1] == d[i + 2]:
                g[i] = g[i + 1] + 1
        ans = 3
        for i in range(n):
            ans = max(ans, f[i], g[i])
            if i > 0:
                ans = max(ans, f[i - 1] + 1)
            if i + 1 < n:
                ans = max(ans, g[i + 1] + 1)
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]
                if diff % 2 == 0:
                    diff //= 2
                    k = 3
                    if i > 1 and diff == d[i - 1]:
                        k += f[i - 1] - 1
                    if i < n - 2 and diff == d[i + 2]:
                        k += g[i + 1] - 1
                    ans = max(ans, k)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 10 行：`for i in range(1, n):` |
| 分支 | 9 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 8 行 `return n`；第 38 行 `return ans` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：替换最多一个元素后的最长等差子数组"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

