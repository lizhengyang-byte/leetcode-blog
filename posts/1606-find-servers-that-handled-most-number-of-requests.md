---
title: "1606. 找到处理最多请求的服务器"
problem_id: "1606"
slug: "find-servers-that-handled-most-number-of-requests"
difficulty: "困难"
category: "堆与有序集合"
tags: ["数组", "有序集合", "模拟", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-servers-that-handled-most-number-of-requests/"
generated: "2026-12-04"
---

# 1606. 找到处理最多请求的服务器

> **难度**：困难　**主题**：数组 · 有序集合 · 模拟 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-servers-that-handled-most-number-of-requests/)

## 一、题意与约束

你有 `k` 个服务器，编号为 `0` 到 `k-1` ，它们可以同时处理多个请求组。每个服务器有无穷的计算能力但是 <strong>不能同时处理超过一个请求</strong> 。请求分配到服务器的规则如下：

- 第 `i` （序号从 0 开始）个请求到达。

- 如果所有服务器都已被占据，那么该请求被舍弃（完全不处理）。

- 如果第 `(i % k)` 个服务器空闲，那么对应服务器会处理该请求。

- 否则，将请求安排给下一个空闲的服务器（服务器构成一个环，必要的话可能从第 0 个服务器开始继续找下一个空闲的服务器）。比方说，如果第 `i` 个服务器在忙，那么会查看第 `(i+1)` 个服务器，第 `(i+2)` 个服务器等等。

给你一个 <strong>严格递增</strong> 的正整数数组 `arrival` ，表示第 `i` 个任务的到达时间，和另一个数组 `load` ，其中 `load[i]` 表示第 `i` 个请求的工作量（也就是服务器完成它所需要的时间）。你的任务是找到 <strong>最繁忙的服务器</strong> 。最繁忙定义为一个服务器处理的请求数是所有服务器里最多的。

请你返回包含所有 <strong>最繁忙服务器</strong> 序号的列表，你可以以任意顺序返回这个列表。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/10/03/load-1.png)

```
输入：k = 3, arrival = [1,2,3,4,5], load = [5,2,3,3,3] 
输出：[1] 
解释：
所有服务器一开始都是空闲的。
前 3 个请求分别由前 3 台服务器依次处理。
请求 3 进来的时候，服务器 0 被占据，所以它被安排到下一台空闲的服务器，也就是服务器 1 。
请求 4 进来的时候，由于所有服务器都被占据，该请求被舍弃。
服务器 0 和 2 分别都处理了一个请求，服务器 1 处理了两个请求。所以服务器 1 是最忙的服务器。
```

<strong>示例 2：</strong>

```
输入：k = 3, arrival = [1,2,3,4], load = [1,2,1,2]
输出：[0]
解释：
前 3 个请求分别被前 3 个服务器处理。
请求 3 进来，由于服务器 0 空闲，它被服务器 0 处理。
服务器 0 处理了两个请求，服务器 1 和 2 分别处理了一个请求。所以服务器 0 是最忙的服务器。
```

<strong>示例 3：</strong>

```
输入：k = 3, arrival = [1,2,3], load = [10,12,11]
输出：[0,1,2]
解释：每个服务器分别处理了一个请求，所以它们都是最忙的服务器。
```

<strong>示例 4：</strong>

```
输入：k = 3, arrival = [1,2,3,4,8,9,10], load = [5,2,10,3,1,2,2]
输出：[1]
```

<strong>示例 5：</strong>

```
输入：k = 1, arrival = [1], load = [1]
输出：[0]
```

<strong>提示：</strong>

- `1 <= k <= 10⁵`

- `1 <= arrival.length, load.length <= 10⁵`

- `arrival.length == load.length`

- `1 <= arrival[i], load[i] <= 10⁹`

- `arrival` 保证 <strong>严格递增</strong> 。

## 二、思考过程

先抓住题目的对象与目标：**找到处理最多请求的服务器**。它被标记为「数组、有序集合、模拟、堆」，难度为「困难」。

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
    def busiestServers(self, k, arrival, load):
        import heapq
        tree = [0] * (k + 1)
        def add(i, delta):
            i += 1
            while i <= k:
                tree[i] += delta
                i += i & (-i)
        def pref(i):
            s = 0
            while i > 0:
                s += tree[i]
                i -= i & (-i)
            return s
        def kth(rank):
            idx = 0
            bit = 1 << (k.bit_length() - 1)
            while bit:
                nxt = idx + bit
                if nxt <= k and tree[nxt] < rank:
                    idx = nxt
                    rank -= tree[nxt]
                bit >>= 1
            return idx
        for i in range(k):
            add(i, 1)
        busy = []
        counts = [0] * k
        for i, (t, l) in enumerate(zip(arrival, load)):
            while busy and busy[0][0] <= t:
                _, s = heapq.heappop(busy)
                add(s, 1)
            start = i % k
            total = pref(k)
            if total == 0:
                continue
            before = pref(start)
            if total - before > 0:
                rank = before + 1
            else:
                rank = 1
            s = kth(rank)
            add(s, -1)
            counts[s] += 1
            heapq.heappush(busy, (t + l, s))
        mx = max(counts)
        return [i for i, c in enumerate(counts) if c == mx]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 7 行：`while i <= k:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 15 行 `return s`；第 25 行 `return idx` |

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
    A["读题：找到处理最多请求的服务器"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

