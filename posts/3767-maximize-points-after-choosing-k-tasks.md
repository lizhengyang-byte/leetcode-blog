---
title: "3767. 选择 K 个任务的最大总分数"
problem_id: "3767"
slug: "maximize-points-after-choosing-k-tasks"
difficulty: "中等"
category: "堆与有序集合"
tags: ["贪心", "数组", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-points-after-choosing-k-tasks/"
generated: "2026-12-04"
---

# 3767. 选择 K 个任务的最大总分数

> **难度**：中等　**主题**：贪心 · 数组 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-points-after-choosing-k-tasks/)

## 一、题意与约束

给你两个整数数组 `technique1` 和 `technique2`，长度均为 `n`，其中 `n` 代表需要完成的任务数量。

- 如果第 `i` 个任务使用技巧 1 完成，你将获得 `technique1[i]` 分。

- 如果使用技巧 2 完成，你将获得 `technique2[i]` 分。

此外给你一个整数 `k`，表示 <strong>必须</strong> 使用技巧 1 完成的 <strong>最少</strong> 任务数量。

你 <strong>必须</strong> 使用技巧 1 完成 <strong>至少</strong> `k` 个任务（不需要是前 `k` 个任务）。

剩余的任务可以使用 <strong>任一</strong> 技巧完成。

返回一个整数，表示你能获得的 <strong>最大总分数</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong>technique1 = [5,2,10], technique2 = [10,3,8], k = 2

<strong>输出：</strong>22

<strong>解释：</strong>

我们必须使用 `technique1` 完成至少 `k = 2` 个任务。

选择 `technique1[1]` 和 `technique1[2]`（使用技巧 1 完成），以及 `technique2[0]`（使用技巧 2 完成），可以获得最大分数：`2 + 10 + 10 = 22`。

<strong>示例 2：</strong>

<strong>输入：</strong>technique1 = [10,20,30], technique2 = [5,15,25], k = 2

<strong>输出：</strong>60

<strong>解释：</strong>

我们必须使用 `technique1` 完成至少 `k = 2` 个任务。

选择所有任务都使用技巧 1 完成，可以获得最大分数：`10 + 20 + 30 = 60`。

<strong>示例 3：</strong>

<strong>输入：</strong>technique1 = [1,2,3], technique2 = [4,5,6], k = 0

<strong>输出：</strong>15

<strong>解释：</strong>

由于 `k = 0`，我们不需要选择任何使用 `technique1` 的任务。

选择所有任务都使用技巧 2 完成，可以获得最大分数：`4 + 5 + 6 = 15`。

<strong>提示：</strong>

- `1 <= n == technique1.length == technique2.length <= 10⁵`

- `1 <= technique1[i], technique2[i] <= 10⁵`

- `0 <= k <= n`

## 二、思考过程

先抓住题目的对象与目标：**选择 K 个任务的最大总分数**。它被标记为「贪心、数组、排序、堆」，难度为「中等」。

第一层思考：每次只需要当前最小/最大候选，而不需要完整排序。堆用局部有序性换取更低的维护成本；有序集合则支持排名与前后驱查询。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **堆与有序集合**。形式化建模如下：

堆维护偏序：父节点不大于（或不小于）子节点。插入与删除堆顶的代价为 $O(\log n)$，取极值为 $O(1)$。若只需前 $k$ 个候选，保留大小为 $k$ 的堆即可把空间压到 $O(k)$。

![堆与有序集合结构示意图](../assets/diagrams/heap.svg)

*图：局部堆序：堆顶始终是当前最优候选。*

## 四、算法设计

1. 选择极值方向
2. 维护容量或堆序
3. 弹出无效候选
4. 取堆顶作为答案

## 五、代码实现

```python3
from typing import List

class Solution:
    def maxPoints(self, technique1: List[int], technique2: List[int], k: int) -> int:
        base = 0
        cnt = 0
        losses = []
        for a, b in zip(technique1, technique2):
            if a >= b:
                base += a
                cnt += 1
            else:
                base += b
                losses.append(b - a)
        if cnt < k:
            losses.sort()
            for _ in range(k - cnt):
                base -= losses.pop(0)
        return base

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 8 行：`for a, b in zip(technique1, technique2):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 19 行 `return base` |

代码的骨架是“维护 堆与有序集合 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

堆序保证堆顶是当前极值；每次弹出后下沉恢复堆序，因此连续取出的序列单调。

## 八、复杂度分析

- **时间**：O(n log n)（堆操作）或 O(n log k)
- **空间**：O(n) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 堆顶为空
- 相同优先级元素的稳定性
- 容量 k 大于元素数

## 十、算法地图

```mermaid
flowchart LR
    A["读题：选择 K 个任务的最大总分数"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

