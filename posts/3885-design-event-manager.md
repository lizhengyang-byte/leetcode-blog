---
title: "3885. 设计事件管理器"
problem_id: "3885"
slug: "design-event-manager"
difficulty: "中等"
category: "哈希表"
tags: ["设计", "数组", "哈希表", "有序集合", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/design-event-manager/"
generated: "2026-12-05"
---

# 3885. 设计事件管理器

> **难度**：中等　**主题**：设计 · 数组 · 哈希表 · 有序集合 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/design-event-manager/)

## 一、题意与约束

给你一组初始事件列表，其中每个事件有一个唯一的 `eventId` 和一个 `priority`（优先级）。

实现 `EventManager` 类：

- `EventManager(int[][] events)` 使用给定事件初始化管理器，其中 `events[i] = [eventId<sub>i</sub>, priority<sub>i</sub>]`。

- `void updatePriority(int eventId, int newPriority)` 更新具有 id 为 `eventId` 的<strong>活跃</strong>事件的优先级为 `newPriority`。

- `int pollHighest()` 移除并返回具有 <strong>最高优先级</strong>的<strong>活跃事件</strong>的 `eventId`。如果有多个活动事件具有相同的优先级，则返回 `eventId` 最小的事件。如果没有活跃事件，则返回 -1。

如果一个事件没有被 `pollHighest()` 移除，则称其为 <strong>活跃事件</strong>。

<strong>示例 1：</strong>

<strong>输入：</strong>

["EventManager", "pollHighest", "updatePriority", "pollHighest", "pollHighest"]

[[[[5, 7], [2, 7], [9, 4]]], [], [9, 7], [], []]

<strong>输出：</strong>

[null, 2, null, 5, 9] 

<strong>解释</strong>

EventManager eventManager = new EventManager([[5,7], [2,7], [9,4]]); // 使用三个事件初始化管理器

eventManager.pollHighest(); // 两个事件 5 和 2 的优先级均为 7，因此返回 id 最小的事件 2

eventManager.updatePriority(9, 7); // 将事件 9 的优先级更新为 7

eventManager.pollHighest(); // 剩下的优先级最高的事件是 5 和 9，返回 5

eventManager.pollHighest(); // 返回 9

<strong>示例 2：</strong>

<strong>输入：</strong>

["EventManager", "pollHighest", "pollHighest", "pollHighest"]

[[[[4, 1], [7, 2]]], [], [], []]

<strong>输出：</strong>

[null, 7, 4, -1] 

<strong>解释</strong>

EventManager eventManager = new EventManager([[4,1], [7,2]]); // 使用两个事件初始化管理器

eventManager.pollHighest(); // 返回 7

eventManager.pollHighest(); // 返回 4

eventManager.pollHighest(); // 没有剩余事件，返回 -1

<strong>提示：</strong>

- `1 <= events.length <= 10⁵`

- `events[i] = [eventId, priority]`

- `1 <= eventId <= 10⁹`

- `1 <= priority <= 10⁹`

- `events` 中的所有 `eventId` 值都是 <strong>唯一的</strong>。

- `1 <= newPriority <= 10⁹`

- 对每次调用 `updatePriority`，`eventId` 都指向一个<strong>活跃事件</strong>。

- 对 `updatePriority` 和 `pollHighest` 的总调用次数最多为 `10⁵` 次。

## 二、思考过程

先抓住题目的对象与目标：**设计事件管理器**。它被标记为「设计、数组、哈希表、有序集合」，难度为「中等」。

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
import heapq
from typing import List

class EventManager:

    def __init__(self, events: List[List[int]]):
        self.active = {}
        self.heap = []
        for eid, pr in events:
            self.active[eid] = pr
            heapq.heappush(self.heap, (-pr, eid))

    def updatePriority(self, eventId: int, newPriority: int) -> None:
        self.active[eventId] = newPriority
        heapq.heappush(self.heap, (-newPriority, eventId))

    def pollHighest(self) -> int:
        while self.heap:
            neg, eid = self.heap[0]
            if eid not in self.active or self.active[eid] != -neg:
                heapq.heappop(self.heap)
                continue
            heapq.heappop(self.heap)
            del self.active[eid]
            return eid
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 9 行：`for eid, pr in events:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 25 行 `return eid`；第 26 行 `return -1` |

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
    A["读题：设计事件管理器"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

