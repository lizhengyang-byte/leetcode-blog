---
title: "3480. 删除一个冲突对后最大子数组数目"
problem_id: "3480"
slug: "maximize-subarrays-after-removing-one-conflicting-pair"
difficulty: "困难"
category: "树与递归"
tags: ["线段树", "数组", "枚举", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-subarrays-after-removing-one-conflicting-pair/"
generated: "2026-12-05"
---

# 3480. 删除一个冲突对后最大子数组数目

> **难度**：困难　**主题**：线段树 · 数组 · 枚举 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-subarrays-after-removing-one-conflicting-pair/)

## 一、题意与约束

给你一个整数 `n`，表示一个包含从 `1` 到 `n` 按顺序排列的整数数组 `nums`。此外，给你一个二维数组 `conflictingPairs`，其中 `conflictingPairs[i] = [a, b]` 表示 `a` 和 `b` 形成一个冲突对。

从 `conflictingPairs` 中删除 <strong>恰好</strong> 一个元素。然后，计算数组 `nums` 中的非空子数组数量，这些子数组都不能同时包含任何剩余冲突对 `[a, b]` 中的 `a` 和 `b`。

返回删除 <strong>恰好</strong> 一个冲突对后可能得到的 <strong>最大</strong> 子数组数量。

<strong>子数组</strong> 是数组中一个连续的 <strong>非空</strong> 元素序列。

<strong>示例 1</strong>

<strong>输入：</strong> n = 4, conflictingPairs = [[2,3],[1,4]]

<strong>输出：</strong> 9

<strong>解释：</strong>

- 从 `conflictingPairs` 中删除 `[2, 3]`。现在，`conflictingPairs = [[1, 4]]`。

- 在 `nums` 中，存在 9 个子数组，其中 `[1, 4]` 不会一起出现。它们分别是 `[1]`，`[2]`，`[3]`，`[4]`，`[1, 2]`，`[2, 3]`，`[3, 4]`，`[1, 2, 3]` 和 `[2, 3, 4]`。

- 删除 `conflictingPairs` 中一个元素后，能够得到的最大子数组数量是 9。

<strong>示例 2</strong>

<strong>输入：</strong> n = 5, conflictingPairs = [[1,2],[2,5],[3,5]]

<strong>输出：</strong> 12

<strong>解释：</strong>

- 从 `conflictingPairs` 中删除 `[1, 2]`。现在，`conflictingPairs = [[2, 5], [3, 5]]`。

- 在 `nums` 中，存在 12 个子数组，其中 `[2, 5]` 和 `[3, 5]` 不会同时出现。

- 删除 `conflictingPairs` 中一个元素后，能够得到的最大子数组数量是 12。

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `1 <= conflictingPairs.length <= 2 * n`

- `conflictingPairs[i].length == 2`

- `1 <= conflictingPairs[i][j] <= n`

- `conflictingPairs[i][0] != conflictingPairs[i][1]`

## 二、思考过程

先抓住题目的对象与目标：**删除一个冲突对后最大子数组数目**。它被标记为「线段树、数组、枚举、前缀和」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3
class Solution:
    def maxSubarrays(self, n: int, conflictingPairs: List[List[int]]) -> int:
        byB = [[] for _ in range(n + 1)]
        for pid, (a, b) in enumerate(conflictingPairs):
            if a > b:
                a, b = b, a
            byB[b].append((pid, a))
        base = 0
        top1 = 0; top2 = 0; top1id = -1
        gain = {}
        for r in range(1, n + 1):
            for pid, a in byB[r]:
                if a >= top1:
                    top2 = top1; top1 = a; top1id = pid
                elif a > top2:
                    top2 = a
            base += r - top1
            if top1id >= 0:
                gain[top1id] = gain.get(top1id, 0) + (top1 - top2)
        return base + (max(gain.values()) if gain else 0)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 3 行：`byB = [[] for _ in range(n + 1)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 20 行 `return base + (max(gain.values()) if gain else 0)` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：删除一个冲突对后最大子数组数目"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

