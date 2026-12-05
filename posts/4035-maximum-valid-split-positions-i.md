---
title: "4035. 最多有效分割位置 I"
problem_id: "4035"
slug: "maximum-valid-split-positions-i"
difficulty: "中等"
category: "回溯与搜索"
tags: ["数组", "数学", "枚举", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-valid-split-positions-i/"
generated: "2026-12-05"
---

# 4035. 最多有效分割位置 I

> **难度**：中等　**主题**：数组 · 数学 · 枚举 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-valid-split-positions-i/)

## 一、题意与约束

给你一个整数数组 `nums`。

你可以从 `nums` 中移除 <strong>至多一个</strong>元素。记 `arr` 为按原始顺序保留其余元素后得到的数组，`m` 为其长度。

如果 `arr` 的 <strong>分割位置</strong> `i` 满足以下条件，则称其为 <strong>有效的</strong>：

- `0 <= i < m - 1`，且

- `gcd(arr[0..i]) == gcd(arr[i + 1..m - 1])`。

长度为 1 的数组没有有效的分割位置。

`arr` 的 <strong>得分</strong>是其有效分割位置的数量。

返回 `arr` 的 <strong>最大可能得分</strong>。

在这里，`gcd(a)` 表示数组 `a` 中所有元素的最大公约数。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [10,30,15,10]

<strong>输出：</strong> 2

<strong>解释：</strong>

一种最优解是移除 `nums[2] = 15`。此时 `arr = [10, 30, 10]`。

分割位置如下：

| 分割位置 i | gcd(arr[0..i]) | gcd(arr[i + 1..m - 1]) |
| --- | --- | --- |
| 0 | 10 | 10 |
| 1 | 10 | 10 |

所有分割位置都是有效的。因此，答案为 2。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [2,10,14]

<strong>输出：</strong> 1

<strong>解释：</strong>

一种最优解是不移除任何元素。此时 `arr = [2, 10, 14]`。

分割位置如下：

| 分割位置 i | gcd(arr[0..i]) | gcd(arr[i + 1..m - 1]) |
| --- | --- | --- |
| 0 | 2 | 2 |
| 1 | 2 | 14 |

只有下标 0 处的分割位置是有效的。因此，答案为 1。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [2,4]

<strong>输出：</strong> 0

<strong>解释：</strong>

唯一拥有分割位置的剩余数组是 `arr = [2, 4]`。

分割位置如下：

| 分割位置 i | gcd(arr[0..i]) | gcd(arr[i + 1..m - 1]) |
| --- | --- | --- |
| 0 | 2 | 4 |

没有有效的分割位置。因此，答案为 0。

<strong>提示：</strong>

- `2 <= nums.length <= 1000`

- `1 <= nums[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**最多有效分割位置 I**。它被标记为「数组、数学、枚举、数论」，难度为「中等」。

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
import math
from typing import List

class Solution:
    def maxValidSplits(self, nums: List[int]) -> int:
        n = len(nums)
        best = 0
        for rem in range(-1, n):
            arr = [nums[i] for i in range(n) if i != rem]
            m = len(arr)
            if m < 2:
                continue
            pre = [0] * m
            pre[0] = arr[0]
            for i in range(1, m):
                pre[i] = math.gcd(pre[i - 1], arr[i])
            suf = [0] * m
            suf[m - 1] = arr[m - 1]
            for i in range(m - 2, -1, -1):
                suf[i] = math.gcd(suf[i + 1], arr[i])
            cnt = 0
            for i in range(m - 1):
                if pre[i] == suf[i + 1]:
                    cnt += 1
            best = max(best, cnt)
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 8 行：`for rem in range(-1, n):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 26 行 `return best` |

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
    A["读题：最多有效分割位置 I"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

