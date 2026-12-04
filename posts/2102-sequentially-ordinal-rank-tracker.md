---
title: "2102. 序列顺序查询"
problem_id: "2102"
slug: "sequentially-ordinal-rank-tracker"
difficulty: "困难"
category: "堆与有序集合"
tags: ["设计", "数据流", "有序集合", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/sequentially-ordinal-rank-tracker/"
generated: "2026-12-04"
---

# 2102. 序列顺序查询

> **难度**：困难　**主题**：设计 · 数据流 · 有序集合 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/sequentially-ordinal-rank-tracker/)

## 一、题意与约束

一个观光景点由它的名字 `name` 和景点评分 `score` 组成，其中 `name` 是所有观光景点中 <strong>唯一</strong> 的字符串，`score` 是一个整数。景点按照最好到最坏排序。景点评分 <strong>越高</strong> ，这个景点越好。如果有两个景点的评分一样，那么 <strong>字典序较小</strong> 的景点更好。

你需要搭建一个系统，查询景点的排名。初始时系统里没有任何景点。这个系统支持：

- <strong>添加</strong> 景点，每次添加 <strong>一个</strong> 景点。

- <strong>查询</strong>已经添加景点中第 `i` <strong>好</strong> 的景点，其中 `i` 是系统目前位置查询的次数（包括当前这一次）。

- 比方说，如果系统正在进行第 `4` 次查询，那么需要返回所有已经添加景点中第 `4` 好的。

注意，测试数据保证 <strong>任意查询时刻</strong> ，查询次数都 <strong>不超过</strong> 系统中景点的数目。

请你实现 `SORTracker` 类：

- `SORTracker()` 初始化系统。

- `void add(string name, int score)` 向系统中添加一个名为 `name` 评分为 `score` 的景点。

- `string get()` 查询第 `i` 好的景点，其中 `i` 是目前系统查询的次数（包括当前这次查询）。

<strong>示例：</strong>

```
输入：
["SORTracker", "add", "add", "get", "add", "get", "add", "get", "add", "get", "add", "get", "get"]
[[], ["bradford", 2], ["branford", 3], [], ["alps", 2], [], ["orland", 2], [], ["orlando", 3], [], ["alpine", 2], [], []]
输出：
[null, null, null, "branford", null, "alps", null, "bradford", null, "bradford", null, "bradford", "orland"]

解释：
SORTracker tracker = new SORTracker(); // 初始化系统
tracker.add("bradford", 2); // 添加 name="bradford" 且 score=2 的景点。
tracker.add("branford", 3); // 添加 name="branford" 且 score=3 的景点。
tracker.get(); // 从好到坏的景点为：branford ，bradford 。
 // 注意到 branford 比 bradford 好，因为它的 评分更高 (3 > 2) 。
 // 这是第 1 次调用 get() ，所以返回最好的景点："branford" 。
tracker.add("alps", 2); // 添加 name="alps" 且 score=2 的景点。
tracker.get(); // 从好到坏的景点为：branford, alps, bradford 。
 // 注意 alps 比 bradford 好，虽然它们评分相同，都为 2 。
 // 这是因为 "alps" 字典序 比 "bradford" 小。
 // 返回第 2 好的地点 "alps" ，因为当前为第 2 次调用 get() 。
tracker.add("orland", 2); // 添加 name="orland" 且 score=2 的景点。
tracker.get(); // 从好到坏的景点为：branford, alps, bradford, orland 。
 // 返回 "bradford" ，因为当前为第 3 次调用 get() 。
tracker.add("orlando", 3); // 添加 name="orlando" 且 score=3 的景点。
tracker.get(); // 从好到坏的景点为：branford, orlando, alps, bradford, orland 。
 // 返回 "bradford".
tracker.add("alpine", 2); // 添加 name="alpine" 且 score=2 的景点。
tracker.get(); // 从好到坏的景点为：branford, orlando, alpine, alps, bradford, orland 。
 // 返回 "bradford" 。
tracker.get(); // 从好到坏的景点为：branford, orlando, alpine, alps, bradford, orland 。
 // 返回 "orland" 。
```

<strong>提示：</strong>

- `name` 只包含小写英文字母，且每个景点名字互不相同。

- `1 <= name.length <= 10`

- `1 <= score <= 10⁵`

- 任意时刻，调用 `get` 的次数都不超过调用 `add` 的次数。

- <strong>总共</strong> 调用 `add` 和 `get` 不超过 `4 * 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**序列顺序查询**。它被标记为「设计、数据流、有序集合、堆」，难度为「困难」。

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

class _WorstFirst:
    def __init__(self, score: int, name: str):
        self.score = score
        self.name = name

    def __lt__(self, other: "_WorstFirst") -> bool:
        if self.score != other.score:
            return self.score < other.score
        return self.name > other.name

class SORTracker:
    def __init__(self):
        self.top = []
        self.rest = []

    def add(self, name: str, score: int) -> None:
        heapq.heappush(self.top, _WorstFirst(score, name))
        worst = heapq.heappop(self.top)
        heapq.heappush(self.rest, (-worst.score, worst.name))

    def get(self) -> str:
        neg_score, name = heapq.heappop(self.rest)
        heapq.heappush(self.top, _WorstFirst(-neg_score, name))
        return self.top[0].name

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 11 行 `return self.score < other.score`；第 12 行 `return self.name > other.name` |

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
    A["读题：序列顺序查询"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

