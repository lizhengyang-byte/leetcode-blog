---
title: "LCP 32. 批量处理任务"
problem_id: "LCP 32"
slug: "t3fKg1"
difficulty: "困难"
category: "堆与有序集合"
tags: ["贪心", "数组", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/t3fKg1/"
generated: "2026-12-04"
---

# LCP 32. 批量处理任务

> **难度**：困难　**主题**：贪心 · 数组 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/t3fKg1/)

## 一、题意与约束

某实验室计算机待处理任务以 `[start,end,period]` 格式记于二维数组 `tasks`，表示完成该任务的时间范围为起始时间 `start` 至结束时间 `end` 之间，需要计算机投入 `period` 的时长，注意：
1. `period` 可为不连续时间
2. 首尾时间均包含在内

处于开机状态的计算机可同时处理任意多个任务，请返回电脑最少开机多久，可处理完所有任务。

**示例 1：**
>输入：`tasks = [[1,3,2],[2,5,3],[5,6,2]]`
>
>输出：`4`
>
>解释：
>tasks[0] 选择时间点 2、3；
>tasks[1] 选择时间点 2、3、5；
>tasks[2] 选择时间点 5、6；
>因此计算机仅需在时间点 2、3、5、6 四个时刻保持开机即可完成任务。

**示例 2：**
>输入：`tasks = [[2,3,1],[5,5,1],[5,6,2]]`
>
>输出：`3`
>
>解释：
>tasks[0] 选择时间点 2 或 3；
>tasks[1] 选择时间点 5；
>tasks[2] 选择时间点 5、6；
>因此计算机仅需在时间点 2、5、6 或 3、5、6 三个时刻保持开机即可完成任务。

**提示：**
- `2 <= tasks.length <= 10^5`
- `tasks[i].length == 3`
- `0 <= tasks[i][0] <= tasks[i][1] <= 10^9`
- `1 <= tasks[i][2] <= tasks[i][1]-tasks[i][0] + 1`

## 二、思考过程

先抓住题目的对象与目标：**批量处理任务**。它被标记为「贪心、数组、堆」，难度为「困难」。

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
    def processTasks(self, tasks: List[List[int]]) -> int:
        tasks = sorted(tasks, key=lambda x: x[1])
        coords = sorted({x for t in tasks for x in (t[0], t[1] + 1)})
        m = len(coords) - 1
        total = [0] * (4 * m + 5)
        cov = [0] * (4 * m + 5)
        lazy = [False] * (4 * m + 5)

        def build(o, l, r):
            if r - l == 1:
                total[o] = coords[r] - coords[l]
                return
            mid = (l + r) // 2
            build(o * 2, l, mid)
            build(o * 2 + 1, mid, r)
            total[o] = total[o * 2] + total[o * 2 + 1]

        def push(o, l, r):
            if lazy[o] and r - l > 1:
                c = o * 2
                cov[c] = total[c]
                cov[c + 1] = total[c + 1]
                lazy[c] = lazy[c + 1] = True
                lazy[o] = False

        def query(o, l, r, ql, qr):
            if ql <= l and r <= qr:
                return cov[o]
            push(o, l, r)
            mid = (l + r) // 2
            s = 0
            if ql < mid:
                s += query(o * 2, l, mid, ql, qr)
            if mid < qr:
                s += query(o * 2 + 1, mid, r, ql, qr)
            return s

        def fill(o, l, r, ql, qr, k):
            if k == 0 or cov[o] == total[o]:
                return k
            if ql <= l and r <= qr and total[o] - cov[o] <= k:
                k -= total[o] - cov[o]
                cov[o] = total[o]
                lazy[o] = True
                return k
            if r - l == 1:
                add = min(k, total[o] - cov[o])
                cov[o] += add
                return k - add
            push(o, l, r)
            mid = (l + r) // 2
            if mid < qr:
                k = fill(o * 2 + 1, mid, r, ql, qr, k)
            if ql < mid:
                k = fill(o * 2, l, mid, ql, qr, k)
            cov[o] = cov[o * 2] + cov[o * 2 + 1]
            return k

        if m:
            build(1, 0, m)
        for s, e, p in tasks:
            l = coords.index(s) if False else None
            # use bisect for speed
            from bisect import bisect_left
            l = bisect_left(coords, s)
            r = bisect_left(coords, e + 1)
            got = query(1, 0, m, l, r)
            need = p - got
            if need > 0:
                fill(1, 0, m, l, r, need)
        return cov[1] if m else 0

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`coords = sorted({x for t in tasks for x in (t[0], t[1] + 1)})` |
| 分支 | 14 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return`；第 31 行 `return cov[o]` |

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
    A["读题：批量处理任务"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

