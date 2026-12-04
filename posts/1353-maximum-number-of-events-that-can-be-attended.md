---
title: "1353. 最多可以参加的会议数目"
problem_id: "1353"
slug: "maximum-number-of-events-that-can-be-attended"
difficulty: "中等"
category: "堆与有序集合"
tags: ["贪心", "数组", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-number-of-events-that-can-be-attended/"
generated: "2026-12-04"
---

# 1353. 最多可以参加的会议数目

> **难度**：中等　**主题**：贪心 · 数组 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-number-of-events-that-can-be-attended/)

## 一、题意与约束

给你一个数组 `events`，其中 `events[i] = [startDay<sub>i</sub>, endDay<sub>i</sub>]` ，表示会议 `i` 开始于 `startDay<sub>i</sub>` ，结束于 `endDay<sub>i</sub>` 。

你可以在满足 `startDay<sub>i</sub><= d <= endDay<sub>i</sub>`<sub></sub>中的任意一天 `d` 参加会议 `i` 。在任意一天 `d` 中只能参加一场会议。

请你返回你可以参加的 <strong>最大</strong>会议数目。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/02/16/e1.png)

```
输入：events = [[1,2],[2,3],[3,4]]
输出：3
解释：你可以参加所有的三个会议。
安排会议的一种方案如上图。
第 1 天参加第一个会议。
第 2 天参加第二个会议。
第 3 天参加第三个会议。
```

<strong>示例 2：</strong>

```
输入：events= [[1,2],[2,3],[3,4],[1,2]]
输出：4
```

<strong>提示：</strong>​​​​​​

- `1 <= events.length <= 10⁵`

- `events[i].length == 2`

- `1 <= startDay<sub>i</sub><= endDay<sub>i</sub><= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**最多可以参加的会议数目**。它被标记为「贪心、数组、排序、堆」，难度为「中等」。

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
    def maxEvents(self, events):
        import heapq
        events.sort()
        heap = []
        res = 0
        day = 0
        i = 0
        n = len(events)
        while i < n or heap:
            if not heap:
                day = events[i][0]
            while i < n and events[i][0] <= day:
                heapq.heappush(heap, events[i][1])
                i += 1
            while heap and heap[0] < day:
                heapq.heappop(heap)
            if heap:
                heapq.heappop(heap)
                res += 1
            day += 1
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 10 行：`while i < n or heap:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 22 行 `return res` |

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
    A["读题：最多可以参加的会议数目"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

