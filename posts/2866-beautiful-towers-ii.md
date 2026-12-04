---
title: "2866. 美丽塔 II"
problem_id: "2866"
slug: "beautiful-towers-ii"
difficulty: "中等"
category: "堆与有序集合"
tags: ["栈", "数组", "单调栈"]
language: "Python 3"
source: "https://leetcode.cn/problems/beautiful-towers-ii/"
generated: "2026-12-04"
---

# 2866. 美丽塔 II

> **难度**：中等　**主题**：栈 · 数组 · 单调栈　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/beautiful-towers-ii/)

## 一、题意与约束

给你一个长度为 `n` 下标从 <strong>0</strong> 开始的整数数组 `maxHeights` 。

你的任务是在坐标轴上建 `n` 座塔。第 `i` 座塔的下标为 `i` ，高度为 `heights[i]` 。

如果以下条件满足，我们称这些塔是 <strong>美丽</strong> 的：

- `1 <= heights[i] <= maxHeights[i]`

- `heights` 是一个 <strong>山脉</strong> 数组。

如果存在下标 `i` 满足以下条件，那么我们称数组 `heights` 是一个 <strong>山脉</strong> 数组：

- 对于所有 `0 < j <= i` ，都有 `heights[j - 1] <= heights[j]`

- 对于所有 `i <= k < n - 1` ，都有 `heights[k + 1] <= heights[k]`

请你返回满足 <strong>美丽塔</strong> 要求的方案中，<strong>高度和的最大值</strong> 。

<strong>示例 1：</strong>

```
输入：maxHeights = [5,3,4,1,1]
输出：13
解释：和最大的美丽塔方案为 heights = [5,3,3,1,1] ，这是一个美丽塔方案，因为：
- 1 <= heights[i] <= maxHeights[i] 
- heights 是个山脉数组，峰值在 i = 0 处。
13 是所有美丽塔方案中的最大高度和。
```

<strong>示例 2：</strong>

```
输入：maxHeights = [6,5,3,9,2,7]
输出：22
解释： 和最大的美丽塔方案为 heights = [3,3,3,9,2,2] ，这是一个美丽塔方案，因为：
- 1 <= heights[i] <= maxHeights[i]
- heights 是个山脉数组，峰值在 i = 3 处。
22 是所有美丽塔方案中的最大高度和。
```

<strong>示例 3：</strong>

```
输入：maxHeights = [3,2,5,5,2,3]
输出：18
解释：和最大的美丽塔方案为 heights = [2,2,5,5,2,2] ，这是一个美丽塔方案，因为：
- 1 <= heights[i] <= maxHeights[i]
- heights 是个山脉数组，最大值在 i = 2 处。
注意，在这个方案中，i = 3 也是一个峰值。
18 是所有美丽塔方案中的最大高度和。
```

<strong>提示：</strong>

- `1 <= n == maxHeights.length <= 10⁵`

- `1 <= maxHeights[i] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**美丽塔 II**。它被标记为「栈、数组、单调栈」，难度为「中等」。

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
    def maximumSumOfHeights(self, maxHeights: List[int]) -> int:
        n = len(maxHeights)
        def side(arr):
            st = []
            res = [0] * n
            cur = 0
            for i in range(n):
                cnt = 1
                while st and st[-1][0] >= arr[i]:
                    h, c = st.pop()
                    cur -= h * c
                    cnt += c
                st.append((arr[i], cnt))
                cur += arr[i] * cnt
                res[i] = cur
            return res
        L = side(maxHeights)
        R = side(maxHeights[::-1])[::-1]
        return max(L[i] + R[i] - maxHeights[i] for i in range(n))

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`for i in range(n):` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return res`；第 20 行 `return max(L[i] + R[i] - maxHeights[i] for i in range(n))` |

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
    A["读题：美丽塔 II"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

