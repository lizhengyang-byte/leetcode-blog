---
title: "4122. 信号激活的最早时刻"
problem_id: "4122"
slug: "earliest-signal-activation-times"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/earliest-signal-activation-times/"
generated: "2026-12-04"
---

# 4122. 信号激活的最早时刻

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/earliest-signal-activation-times/)

## 一、题意与约束

给你一个整数 `n` 和一张包含 `n` 个节点的 <strong>有向</strong> 图，节点编号从 0 到 `n - 1`。该图用二维数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, delay<sub>i</sub>]` 表示一条从节点 `u<sub>i</sub>` 指向节点 `v<sub>i</sub>` 的边，信号沿这条边传播需要 `delay<sub>i</sub>` 个时间单位。

如果存在一条从节点 `u` 指向节点 `v` 的边，则称节点 `u` 是节点 `v` 的一个 <strong>入邻居</strong>。

节点 0 在时刻 0 处于 <strong>激活</strong> 状态，其余节点初始时均未激活。

当一个节点在时刻 `t` 激活时，它会 <strong>立即</strong> 沿每条 <strong>出边</strong> 各发送一个信号。节点一旦激活，就会保持激活状态，不会再次发送这些信号。沿一条延迟为 `d` 的边发送的信号会在时刻 `t + d` 到达。

另给你一个长度为 `n` 的整数数组 `requiredSignals`，其中 `requiredSignals[i]` 表示节点 `i` 在激活之前 <strong>必须</strong> 从多少个 <strong>不同的入邻居</strong> 收到信号。

对于尚未激活的节点 `i`，它会在收到来自 <strong>至少</strong> `requiredSignals[i]` 个 <strong>不同的入邻居</strong> 的信号的 <strong>最早</strong> 时刻 `t` 激活。

返回一个长度为 `n` 的数组 `ans`，其中 `ans[i]` 是节点 `i` 激活的 <strong>最早</strong> 时刻。如果节点 `i` <strong>永远不会</strong> 激活，则 `ans[i]` 应为 -1。

<strong>注意：</strong> `requiredSignals[0]` 的值不影响结果，因为节点 0 在时刻 0 就已激活，并在该时刻沿出边发送信号。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 3, edges = [[0,1,1],[0,2,1]], requiredSignals = [1,1,2]

<strong>输出：</strong> [0,1,-1]

<strong>解释：</strong>

- 节点 0 在时刻 0 处于激活状态，向节点 1 和节点 2 发送信号。

- 在时刻 1，两个信号均已到达。节点 1 收到了所需的 1 个信号，因此激活。

- 节点 2 需要收到来自 2 个不同入邻居的信号，但它只有一个入邻居，因此永远不会激活。

- 因此，`ans = [0, 1, -1]`。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 4, edges = [[0,1,1],[0,2,1],[1,3,2],[2,3,2]], requiredSignals = [3,1,1,2]

<strong>输出：</strong> [0,1,1,3]

<strong>解释：</strong>

- 尽管 `requiredSignals[0] = 3`，节点 0 在时刻 0 仍处于激活状态，并向节点 1 和节点 2 发送信号。

- 在时刻 1，节点 1 和节点 2 各自收到所需的 1 个信号并激活，随后各自立即向节点 3 发送一个信号。

- 两个信号都在时刻 `1 + 2 = 3` 到达节点 3。它们来自两个不同的入邻居，因此节点 3 在时刻 3 激活。

- 因此，`ans = [0, 1, 1, 3]`。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 4, edges = [[0,1,2],[1,2,3],[0,2,5],[2,3,1]], requiredSignals = [3,1,2,1]

<strong>输出：</strong> [0,2,5,6]

<strong>解释：</strong>

- 节点 0 在时刻 0 处于激活状态，向节点 1 和节点 2 发送信号。

- 节点 1 在时刻 2 收到信号，随即激活并向节点 2 发送一个信号。

- 在时刻 5，节点 2 收到来自节点 0 和节点 1 的信号，其中来自节点 1 的信号到达时刻为 `2 + 3 = 5`。节点 2 已收到来自 2 个不同入邻居的信号，满足激活条件，于是激活并向节点 3 发送一个信号。

- 节点 3 在时刻 `5 + 1 = 6` 收到该信号并激活。

- 因此，`ans = [0, 2, 5, 6]`。

<strong>示例 4：</strong>

<strong>输入：</strong> n = 4, edges = [[0,1,2],[1,0,1],[1,2,1],[2,3,1],[3,2,1]], requiredSignals = [3,1,2,1]

<strong>输出：</strong> [0,2,-1,-1]

<strong>解释：</strong>

- 节点 0 在时刻 0 处于激活状态，向节点 1 发送一个信号。

- 节点 1 在时刻 2 激活，并向节点 0 和节点 2 发送信号。这两个信号都在时刻 3 到达。

- 节点 0 已经激活，因此收到另一个信号后不会再次发送信号。

- 节点 2 必须收到节点 1 和节点 3 各自发出的信号，但它只收到了节点 1 发出的信号。节点 3 正在等待来自节点 2 的信号，因此节点 2 和节点 3 都不会激活。

- 因此，`ans = [0, 2, -1, -1]`。

<strong>提示：</strong>

- `2 <= n == requiredSignals.length <= 10⁵`

- `0 <= edges.length <= 10⁵`

- `edges[i] = [u<sub>i</sub>, v<sub>i</sub>, delay<sub>i</sub>]`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `1 <= delay<sub>i</sub><= 10⁹`

- 从任意节点 `u<sub>i</sub>` 到任意节点 `v<sub>i</sub>` 至多有一条有向边。

- `1 <= requiredSignals[i] <= n - 1`

## 二、思考过程

先抓住题目的对象与目标：**信号激活的最早时刻**。它被标记为「基础算法」，难度为「中等」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3
import heapq

class Solution:
    def earliestActivationTimes(self, n: int, edges: list[list[int]], requiredSignals: list[int]) -> list[int]:
        adj = [[] for _ in range(n)]
        for u, v, d in edges:
            adj[u].append((v, d))
        ans = [-1] * n
        active = [False] * n
        arrived = [dict() for _ in range(n)]
        ans[0] = 0
        active[0] = True
        pq = []
        for v, d in adj[0]:
            heapq.heappush(pq, (d, v, 0))
        while pq:
            t, u, src = heapq.heappop(pq)
            if active[u] or src in arrived[u]:
                continue
            arrived[u][src] = t
            if len(arrived[u]) >= requiredSignals[u]:
                ans[u] = max(arrived[u].values())
                active[u] = True
                for v, d in adj[u]:
                    if not active[v]:
                        heapq.heappush(pq, (ans[u] + d, v, u))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 5 行：`adj = [[] for _ in range(n)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 27 行 `return ans` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：信号激活的最早时刻"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

