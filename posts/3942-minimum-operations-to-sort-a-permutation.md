---
title: "3942. 排序排列的最少操作数"
problem_id: "3942"
slug: "minimum-operations-to-sort-a-permutation"
difficulty: "中等"
category: "数组与序列"
tags: ["数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-sort-a-permutation/"
generated: "2026-12-05"
---

# 3942. 排序排列的最少操作数

> **难度**：中等　**主题**：数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-sort-a-permutation/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`，其中 `nums` 是区间 `[0..n - 1]` 中所有数字的一个<strong>排列</strong>。

你<strong>只能</strong>执行以下操作：

- <strong>反转</strong>整个数组。

- <strong>左旋一位</strong>：将第一个元素移动到数组末尾，其余元素整体向左移动一位。

返回将数组按<strong>递增</strong>顺序排序所需的<strong>最少</strong> 操作次数。如果仅使用给定操作无法将数组排序，则返回 `-1`。

<strong>排列</strong>是数组中所有元素的一种重新排列。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [0,2,1]

<strong>输出：</strong> 2

<strong>解释：</strong>

- 左旋一位：`[2, 1, 0]`

- 反转数组：`[0, 1, 2]`

数组在 2 次操作后变为有序，这是最少操作次数。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [1,0,2]

<strong>输出：</strong> 2

<strong>解释：</strong>

- 反转数组：`[2, 0, 1]`

- 左旋一位：`[0, 1, 2]`

数组在 2 次操作后变为有序，这是最少操作次数。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [2,0,1,3]

<strong>输出：</strong> -1

<strong>解释：</strong>

无法将该数组变为 `[0, 1, 2, 3]`。因此答案为 `-1`。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `0 <= nums[i] <= n - 1`

- `nums` 是从 0 到 `n - 1` 的整数排列。

## 二、思考过程

先抓住题目的对象与目标：**排序排列的最少操作数**。它被标记为「数组」，难度为「中等」。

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
from typing import List
from collections import deque

class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        off0 = nums[0]
        dir0 = all(nums[i] == (i + off0) % n for i in range(n))
        dir1 = all(nums[i] == (off0 - i) % n for i in range(n))
        if not dir0 and not dir1: return -1
        start = (0, off0 % n) if dir0 else (1, off0 % n)
        dist = {start: 0}; q = deque([start])
        while q:
            d, o = q.popleft()
            if (d, o) == (0, 0): return dist[(d, o)]
            nxt = []
            if d == 0: nxt.append((0, (o + 1) % n))
            else: nxt.append((1, (o - 1) % n))
            if d == 0: nxt.append((1, (o - 1) % n))
            else: nxt.append((0, (o + 1) % n))
            for s in nxt:
                if s not in dist:
                    dist[s] = dist[(d, o)] + 1; q.append(s)
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 8 行：`dir0 = all(nums[i] == (i + off0) % n for i in range(n))` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 10 行 `if not dir0 and not dir1: return -1`；第 15 行 `if (d, o) == (0, 0): return dist[(d, o)]` |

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
    A["读题：排序排列的最少操作数"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

