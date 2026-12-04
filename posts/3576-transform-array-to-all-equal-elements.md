---
title: "3576. 数组元素相等转换"
problem_id: "3576"
slug: "transform-array-to-all-equal-elements"
difficulty: "中等"
category: "数组与序列"
tags: ["贪心", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/transform-array-to-all-equal-elements/"
generated: "2026-12-04"
---

# 3576. 数组元素相等转换

> **难度**：中等　**主题**：贪心 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/transform-array-to-all-equal-elements/)

## 一、题意与约束

给你一个大小为 `n` 的整数数组 `nums`，其中只包含 `1` 和 `-1`，以及一个整数 `k`。

你可以最多进行 `k` 次以下操作：

- 

选择一个下标 `i`（`0 <= i < n - 1`），然后将 `nums[i]` 和 `nums[i + 1]` 同时 <strong>乘以</strong> `-1`。

<strong>注意：</strong>你可以在 <strong>不同</strong>的操作中多次选择相同的下标 `i`。

如果在最多 `k` 次操作后可以使数组的所有元素相等，则返回 `true`；否则，返回 `false`。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,-1,1,-1,1], k = 3

<strong>输出：</strong> true

<strong>解释：</strong>

我们可以通过以下两次操作使数组的所有元素相等：

- 选择下标 `i = 1`，将 `nums[1]` 和 `nums[2]` 同时乘以 -1。此时 `nums = [1,1,-1,-1,1]`。

- 选择下标 `i = 2`，将 `nums[2]` 和 `nums[3]` 同时乘以 -1。此时 `nums = [1,1,1,1,1]`。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [-1,-1,-1,1,1,1], k = 5

<strong>输出：</strong> false

<strong>解释：</strong>

在最多 5 次操作内，无法使数组的所有元素相等。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `nums[i]` 的值为 `-1` 或 `1`。

- `1 <= k <= n`

## 二、思考过程

先抓住题目的对象与目标：**数组元素相等转换**。它被标记为「贪心、数组」，难度为「中等」。

第一层思考：数组问题的第一抓手是下标与区间。先明确要维护的是前缀、后缀、窗口还是差分，再决定扫描方向。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数组与序列**。形式化建模如下：

数组 $a_0,\ldots,a_{n-1}$ 的前缀和定义为
$$S_i=\sum_{j<i}a_j,\qquad \sum_{j=l}^{r-1}a_j=S_r-S_l.$$
差分是其逆运算：区间加 $x$ 只需修改 $d_l+=x,\ d_r-=x$，最后前缀还原。

![数组与序列结构示意图](../assets/diagrams/array.svg)

*图：前缀和：区间和化为两个前缀之差。*

## 四、算法设计

1. 确定扫描方向
2. 维护前缀/差分/窗口
3. 逐元素更新
4. 输出区间结果

## 五、代码实现

```python3
class Solution:
    def canMakeEqual(self, nums: List[int], k: int) -> bool:
        n = len(nums)
        def need(target):
            a = list(nums)
            ops = 0
            for i in range(n - 1):
                if a[i] != target:
                    a[i] = -a[i]
                    a[i + 1] = -a[i + 1]
                    ops += 1
                    if ops > k:
                        return 10 ** 9
            if a[-1] != target:
                return 10 ** 9
            return ops
        return min(need(1), need(-1)) <= k

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`for i in range(n - 1):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `return 10 ** 9`；第 15 行 `return 10 ** 9` |

代码的骨架是“维护 数组与序列 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀和归纳：$S_{i+1}=S_i+a_i$，故任意区间和可由两个前缀相减得到；差分与前缀互为逆运算。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空数组
- 单元素
- 下标越界与负数下标

## 十、算法地图

```mermaid
flowchart LR
    A["读题：数组元素相等转换"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

