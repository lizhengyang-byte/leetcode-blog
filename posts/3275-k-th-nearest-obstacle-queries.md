---
title: "3275. 第 K 近障碍物查询"
problem_id: "3275"
slug: "k-th-nearest-obstacle-queries"
difficulty: "中等"
category: "堆与有序集合"
tags: ["数组", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/k-th-nearest-obstacle-queries/"
generated: "2026-12-05"
---

# 3275. 第 K 近障碍物查询

> **难度**：中等　**主题**：数组 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/k-th-nearest-obstacle-queries/)

## 一、题意与约束

有一个无限大的二维平面。

给你一个正整数 `k` ，同时给你一个二维数组 `queries` ，包含一系列查询：

- `queries[i] = [x, y]` ：在平面上坐标 `(x, y)` 处建一个障碍物，数据保证之前的查询 <strong>不会</strong> 在这个坐标处建立任何障碍物。

每次查询后，你需要找到离原点第 `k` <strong>近</strong> 障碍物到原点的 <strong>距离</strong> 。

请你返回一个整数数组 `results` ，其中 `results[i]` 表示建立第 `i` 个障碍物以后，离原地第 `k` 近障碍物距离原点的距离。如果少于 `k` 个障碍物，`results[i] == -1` 。

<strong>注意</strong>，一开始 <strong>没有</strong> 任何障碍物。

坐标在 `(x, y)` 处的点距离原点的距离定义为 `|x| + |y|` 。

<strong>示例 1：</strong>

<strong>输入：</strong>queries = [[1,2],[3,4],[2,3],[-3,0]], k = 2

<strong>输出：</strong>[-1,7,5,3]

<strong>解释：</strong>

最初，不存在障碍物。

- `queries[0]` 之后，少于 2 个障碍物。

- `queries[1]` 之后， 两个障碍物距离原点的距离分别为 3 和 7 。

- `queries[2]` 之后，障碍物距离原点的距离分别为 3 ，5 和 7 。

- `queries[3]` 之后，障碍物距离原点的距离分别为 3，3，5 和 7 。

<strong>示例 2：</strong>

<strong>输入：</strong>queries = [[5,5],[4,4],[3,3]], k = 1

<strong>输出：</strong>[10,8,6]

<strong>解释：</strong>

- `queries[0]` 之后，只有一个障碍物，距离原点距离为 10 。

- `queries[1]` 之后，障碍物距离原点距离分别为 8 和 10 。

- `queries[2]` 之后，障碍物距离原点的距离分别为 6， 8 和10 。

<strong>提示：</strong>

- `1 <= queries.length <= 2 * 10⁵`

- 所有 `queries[i]` 互不相同。

- `-10⁹<= queries[i][0], queries[i][1] <= 10⁹`

- `1 <= k <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**第 K 近障碍物查询**。它被标记为「数组、堆」，难度为「中等」。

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
import heapq
from typing import List

class Solution:
    def resultsArray(self, queries: List[List[int]], k: int) -> List[int]:
        heap = []
        res = []
        for x, y in queries:
            d = abs(x) + abs(y)
            heapq.heappush(heap, -d)
            if len(heap) > k:
                heapq.heappop(heap)
            res.append(-heap[0] if len(heap) == k else -1)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 8 行：`for x, y in queries:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 14 行 `return res` |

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
    A["读题：第 K 近障碍物查询"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

