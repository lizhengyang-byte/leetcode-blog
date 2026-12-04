---
title: "4103. 按类型和颜色删除元素"
problem_id: "4103"
slug: "remove-elements-by-type-and-color"
difficulty: "中等"
category: "堆与有序集合"
tags: ["栈", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/remove-elements-by-type-and-color/"
generated: "2026-12-04"
---

# 4103. 按类型和颜色删除元素

> **难度**：中等　**主题**：栈 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/remove-elements-by-type-and-color/)

## 一、题意与约束

给你三个整数数组 `types`、`colors` 和 `groupSize`，其中 `types` 和 `colors` 的长度为 `n`，`groupSize` 的长度为 `m`。

- `types[i]` 表示下标 `i` 处元素的类型。

- `colors[i]` 表示下标 `i` 处元素的颜色。

- `groupSize[t]` 表示类型为 `t` 的删除组需要的元素数量。

在一次操作中，如果 <strong>恰好</strong> `groupSize[t]` 个 <strong>连续</strong>元素都具有类型 `t` 且颜色 <strong>相同</strong>，你可以将它们移除。

在每次移除后，剩余的元素会重新 <strong>相邻</strong>，同时保持它们的相对顺序。

如果可以通过一系列有效操作移除所有元素，返回 `true`。否则，返回 `false`。

<strong>示例 1：</strong>

<strong>输入：</strong> types = [0,1,1,0], colors = [5,3,3,5] , groupSize = [2,2]

<strong>输出：</strong> true

<strong>解释：</strong>

- 首先，移除下标 1 和 2 处的连续元素。这两个元素的类型均为 1，颜色均为 3，且组大小等于 `groupSize[1] = 2`。

- 剩余的序列为：`types = [0, 0]`，`colors = [5, 5]`

- 现在移除剩下的两个元素。它们的类型为 0，颜色为 5，且组大小等于 `groupSize[0] = 2`。

- 所有元素已被移除，因此答案是 `true`。

<strong>示例 2：</strong>

<strong>输入：</strong> types = [0,1,0], colors = [9,9,9], groupSize = [3,2]

<strong>输出：</strong> false

<strong>解释：</strong>

- 无法执行任何有效操作，因为没有一个连续组满足其所需的大小。

- 因此，无法移除所有元素，所以答案是 `false`。

<strong>示例 3：</strong>

<strong>输入：</strong> types = [2,0,1,2], colors = [7,5,4,7], groupSize = [3,1,2]

<strong>输出：</strong> false

<strong>解释：</strong>

- 移除下标 2 处的元素。它的类型为 1，颜色为 4，并形成一个大小为 `groupSize[1] = 1` 的连续组。

- 剩余的序列为：`types = [2, 0, 2]`，`colors = [7, 5, 7]`。

- 无法再执行进一步的操作，因此答案是 `false`。

<strong>提示：</strong>

- `1 <= n == types.length == colors.length <= 10⁵`

- `1 <= m == groupSize.length <= 10⁵`

- `0 <= types[i] <= m - 1`

- `1 <= colors[i] <= 10⁵`

- `1 <= groupSize[t] <= n`

## 二、思考过程

先抓住题目的对象与目标：**按类型和颜色删除元素**。它被标记为「栈、数组」，难度为「中等」。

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
class Solution:
    def canRemoveAll(self, types: list[int], colors: list[int], groupSize: list[int]) -> bool:
        stack = []
        for t, c in zip(types, colors):
            if stack and stack[-1][0] == t and stack[-1][1] == c:
                stack[-1][2] += 1
            else:
                stack.append([t, c, 1])
            while stack and stack[-1][2] == groupSize[stack[-1][0]]:
                stack.pop()
        return len(stack) == 0

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`for t, c in zip(types, colors):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 栈保存待处理状态 |
| 返回 | 第 11 行 `return len(stack) == 0` |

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
    A["读题：按类型和颜色删除元素"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

