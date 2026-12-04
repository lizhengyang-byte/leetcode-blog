---
title: "2532. 过桥的时间"
problem_id: "2532"
slug: "time-to-cross-a-bridge"
difficulty: "困难"
category: "堆与有序集合"
tags: ["数组", "模拟", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/time-to-cross-a-bridge/"
generated: "2026-12-04"
---

# 2532. 过桥的时间

> **难度**：困难　**主题**：数组 · 模拟 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/time-to-cross-a-bridge/)

## 一、题意与约束

共有 `k` 位工人计划将 `n` 个箱子从右侧的（旧）仓库移动到左侧的（新）仓库。给你两个整数 `n` 和 `k`，以及一个二维整数数组 `time` ，数组的大小为 `k x 4` ，其中 `time[i] = [right<sub>i</sub>, pick<sub>i</sub>, left<sub>i</sub>, put<sub>i</sub>]` 。

一条河将两座仓库分隔，只能通过一座桥通行。旧仓库位于河的右岸，新仓库在河的左岸。开始时，所有 `k` 位工人都在桥的左侧等待。为了移动这些箱子，第 `i` 位工人（下标从 <strong>0</strong> 开始）可以：

- 从左岸（新仓库）跨过桥到右岸（旧仓库），用时 `right<sub>i</sub>` 分钟。

- 从旧仓库选择一个箱子，并返回到桥边，用时 `pick<sub>i</sub>` 分钟。不同工人可以同时搬起所选的箱子。

- 从右岸（旧仓库）跨过桥到左岸（新仓库），用时 `left<sub>i</sub>` 分钟。

- 将箱子放入新仓库，并返回到桥边，用时 `put<sub>i</sub>` 分钟。不同工人可以同时放下所选的箱子。

如果满足下面任一条件，则认为工人 `i` 的 <strong>效率低于</strong> 工人 `j` ：

- `left<sub>i</sub>+ right<sub>i</sub>> left<sub>j</sub>+ right<sub>j</sub>`

- `left<sub>i</sub>+ right<sub>i</sub>== left<sub>j</sub>+ right<sub>j</sub>` 且 `i > j`

工人通过桥时需要遵循以下规则：

- 同时只能有一名工人过桥。

- 当桥梁未被使用时，优先让右侧 <strong>效率最低</strong> 的工人（已经拿起盒子的工人）过桥。如果不是，优先让左侧 <strong>效率最低</strong> 的工人通过。

- 如果左侧已经派出足够的工人来拾取所有剩余的箱子，则 <strong>不会</strong> 再从左侧派出工人。

请你返回最后一个箱子 <strong>到达桥左侧</strong> 的时间。

<strong>示例 1：</strong>

<strong>输入：</strong>n = 1, k = 3, time = [[1,1,2,1],[1,1,3,1],[1,1,4,1]]

<strong>输出：</strong>6

<strong>解释：</strong>

```
从 0 到 1 分钟：工人 2 通过桥到达右侧。
从 1 到 2 分钟：工人 2 从右侧仓库拿起箱子。
从 2 到 6 分钟：工人 2 通过桥到达左侧。
从 6 到 7 分钟：工人 2 向左侧仓库放下箱子。
整个过程在 7 分钟后结束。我们返回 6 因为该问题要求的是最后一名工人到达桥梁左侧的时间。
```

<strong>示例 2：</strong>

<strong>输入：</strong>n = 3, k = 2, time = [[1,5,1,8],[10,10,10,10]]

<strong>输出：</strong>37

<strong>解释：</strong>

```

```

最后一个盒子在37秒时到达左侧。请注意，我们并 <strong>没有</strong> 放下最后一个箱子，因为那样会花费更多时间，而且它们已经和工人们一起在左边。

<strong>提示：</strong>

- `1 <= n, k <= 10⁴`

- `time.length == k`

- `time[i].length == 4`

- `1 <= left<sub>i</sub>, pick<sub>i</sub>, right<sub>i</sub>, put<sub>i</sub><= 1000`

## 二、思考过程

先抓住题目的对象与目标：**过桥的时间**。它被标记为「数组、模拟、堆」，难度为「困难」。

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

class Solution:
    def findCrossingTime(self, n: int, k: int, time: list) -> int:
        eff = [(time[i][2] + time[i][0], i) for i in range(k)]
        left_ready = [(-s, -i) for s, i in eff]
        heapq.heapify(left_ready)
        right_ready = []
        pick_q = []
        put_q = []
        t = 0
        moved = 0
        claimed = 0
        while moved < n:
            while pick_q and pick_q[0][0] <= t:
                ft, negs, negi = heapq.heappop(pick_q)
                heapq.heappush(right_ready, (negs, negi))
            while put_q and put_q[0][0] <= t:
                ft, negs, negi = heapq.heappop(put_q)
                heapq.heappush(left_ready, (negs, negi))
            if right_ready:
                negs, negi = heapq.heappop(right_ready)
                i = -negi
                t += time[i][2]
                moved += 1
                if moved == n:
                    return t
                heapq.heappush(put_q, (t + time[i][3], negs, negi))
            elif left_ready and claimed < n:
                negs, negi = heapq.heappop(left_ready)
                i = -negi
                t += time[i][0]
                claimed += 1
                heapq.heappush(pick_q, (t + time[i][1], negs, negi))
            else:
                cand = None
                if pick_q:
                    cand = pick_q[0][0]
                if put_q:
                    cand = put_q[0][0] if cand is None else min(cand, put_q[0][0])
                if cand is None:
                    return t
                t = cand

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`eff = [(time[i][2] + time[i][0], i) for i in range(k)]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 28 行 `return t`；第 43 行 `return t` |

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
    A["读题：过桥的时间"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

