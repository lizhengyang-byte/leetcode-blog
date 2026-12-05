---
title: "3355. 零数组变换 I"
problem_id: "3355"
slug: "zero-array-transformation-i"
difficulty: "中等"
category: "数组与序列"
tags: ["数组", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/zero-array-transformation-i/"
generated: "2026-12-05"
---

# 3355. 零数组变换 I

> **难度**：中等　**主题**：数组 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/zero-array-transformation-i/)

## 一、题意与约束

给定一个长度为 `n` 的整数数组 `nums` 和一个二维数组 `queries`，其中 `queries[i] = [l<sub>i</sub>, r<sub>i</sub>]`。

对于每个查询 `queries[i]`：

- 在 `nums` 的下标范围 `[l<sub>i</sub>, r<sub>i</sub>]` 内选择一个下标 子集。

- 将选中的每个下标对应的元素值减 1。

<strong>零数组</strong>是指所有元素都等于 0 的数组。

如果在按顺序处理所有查询后，可以将 `nums` 转换为 <strong>零数组</strong>，则返回 `true`，否则返回 `false`。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [1,0,1], queries = [[0,2]]

<strong>输出：</strong> true

<strong>解释：</strong>

- <strong>对于 i = 0：</strong>

- 选择下标子集 `[0, 2]` 并将这些下标处的值减 1。

- 数组将变为 `[0, 0, 0]`，这是一个零数组。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [4,3,2,1], queries = [[1,3],[0,2]]

<strong>输出：</strong> false

<strong>解释：</strong>

- <strong>对于 i = 0：</strong> 

- 选择下标子集 `[1, 2, 3]` 并将这些下标处的值减 1。

- 数组将变为 `[4, 2, 1, 0]`。

- <strong>对于 i = 1：</strong>

- 选择下标子集 `[0, 1, 2]` 并将这些下标处的值减 1。

- 数组将变为 `[3, 1, 0, 0]`，这不是一个零数组。

<strong>提示：</strong>

- `1 <= nums.length <= 10⁵`

- `0 <= nums[i] <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `queries[i].length == 2`

- `0 <= l<sub>i</sub><= r<sub>i</sub>< nums.length`

## 二、思考过程

先抓住题目的对象与目标：**零数组变换 I**。它被标记为「数组、前缀和」，难度为「中等」。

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
    def isZeroArray(self, nums: List[int], queries: List[List[int]]) -> bool:
        n = len(nums)
        d = [0] * (n + 1)
        for l, r in queries:
            d[l] += 1
            d[r + 1] -= 1
        cur = 0
        for i in range(n):
            cur += d[i]
            if nums[i] > cur:
                return False
        return True

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`for l, r in queries:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return False`；第 13 行 `return True` |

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
    A["读题：零数组变换 I"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

