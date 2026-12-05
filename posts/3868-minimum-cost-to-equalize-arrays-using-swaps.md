---
title: "3868. 通过交换使数组相等的最小花费"
problem_id: "3868"
slug: "minimum-cost-to-equalize-arrays-using-swaps"
difficulty: "中等"
category: "哈希表"
tags: ["贪心", "数组", "哈希表", "计数"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-to-equalize-arrays-using-swaps/"
generated: "2026-12-05"
---

# 3868. 通过交换使数组相等的最小花费

> **难度**：中等　**主题**：贪心 · 数组 · 哈希表 · 计数　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-to-equalize-arrays-using-swaps/)

## 一、题意与约束

给你两个大小为 `n` 的整数数组 `nums1` 和 `nums2`。

你可以对这两个数组执行以下两种操作任意次：

- <strong>在同一个数组内交换</strong>：选择两个下标 `i` 和 `j`。然后，选择交换 `nums1[i]` 和 `nums1[j]`，或者交换 `nums2[i]` 和 `nums2[j]`。此操作是 <strong>免费的</strong>。

- <strong>在两个数组之间交换</strong>：选择一个下标 `i`。然后，交换 `nums1[i]` 和 `nums2[i]`。此操作 <strong>花费为 1</strong>。

返回一个整数，表示使 `nums1` 和 `nums2` <strong>相同</strong> 的 <strong>最小花费</strong>。如果不可能做到，返回 -1。

<strong>示例 1：</strong>

<strong>输入：</strong> nums1 = [10,20], nums2 = [20,10]

<strong>输出：</strong> 0

<strong>解释：</strong>

- 交换 `nums2[0] = 20` 和 `nums2[1] = 10`。

- `nums2` 变为 `[10, 20]`。

- 此操作是免费的。

- `nums1` 和 `nums2` 现在相同。花费为 0。

<strong>示例 2：</strong>

<strong>输入：</strong> nums1 = [10,10], nums2 = [20,20]

<strong>输出：</strong> 1

<strong>解释：</strong>

- 交换 `nums1[0] = 10` 和 `nums2[0] = 20`。

- `nums1` 变为 `[20, 10]`。

- `nums2` 变为 `[10, 20]`。

- 此操作花费 1。

- 交换 `nums2[0] = 10` 和 `nums2[1] = 20`。

- `nums2` 变为 `[20, 10]`。

- 此操作是免费的。

- `nums1` 和 `nums2` 现在相同。花费为 1。

<strong>示例 3：</strong>

<strong>输入：</strong> nums1 = [10,20], nums2 = [30,40]

<strong>输出：</strong> -1

<strong>解释：</strong>

不可能使两个数组相同。因此，答案为 -1。

<strong>提示：</strong>

- `2 <= n == nums1.length == nums2.length <= 8 * 10⁴`

- `1 <= nums1[i], nums2[i] <= 8 * 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**通过交换使数组相等的最小花费**。它被标记为「贪心、数组、哈希表、计数」，难度为「中等」。

第一层思考：需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **哈希表**。形式化建模如下：

把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。

![哈希表结构示意图](../assets/diagrams/hash.svg)

*图：桶与链地址法：键经哈希进入桶，冲突串成链。*

## 四、算法设计

1. 选择键与值
2. 边扫描边插入/查询
3. 命中时更新答案
4. 处理重复键

## 五、代码实现

```python3
from typing import List
from collections import Counter

class Solution:
    def minCost(self, nums1: List[int], nums2: List[int]) -> int:
        c1 = Counter(nums1)
        c2 = Counter(nums2)
        E = 0
        for v in set(c1) | set(c2):
            if (c1[v] + c2[v]) % 2:
                return -1
            if c1[v] > c2[v]:
                E += (c1[v] - c2[v]) // 2
        return E

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 9 行：`for v in set(c1) | set(c2):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 11 行 `return -1`；第 14 行 `return E` |

代码的骨架是“维护 哈希表 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。

## 八、复杂度分析

- **时间**：期望 O(n)，最坏 O(n²)（哈希退化时）
- **空间**：O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 键是否存在与键值为 0 的区分
- 重复元素计数
- 哈希冲突与最坏复杂度

## 十、算法地图

```mermaid
flowchart LR
    A["读题：通过交换使数组相等的最小花费"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

