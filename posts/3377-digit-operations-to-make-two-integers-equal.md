---
title: "3377. 使两个整数相等的数位操作"
problem_id: "3377"
slug: "digit-operations-to-make-two-integers-equal"
difficulty: "中等"
category: "图论"
tags: ["图", "数学", "数论", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/digit-operations-to-make-two-integers-equal/"
generated: "2026-12-05"
---

# 3377. 使两个整数相等的数位操作

> **难度**：中等　**主题**：图 · 数学 · 数论 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/digit-operations-to-make-two-integers-equal/)

## 一、题意与约束

给你两个整数 `n` 和 `m` ，两个整数有 <strong>相同的</strong> 数位数目。

你可以执行以下操作 <strong>任意</strong> 次：

- 从 `n` 中选择 <strong>任意一个</strong> 不是 9 的数位，并将它 <strong>增加</strong>1 。

- 从 `n` 中选择 <strong>任意一个</strong> 不是 0 的数位，并将它 <strong>减少</strong>1 。

任意时刻，整数 `n` 都不能是一个 质数 ，意味着一开始以及每次操作以后 `n` 都不能是质数。

进行一系列操作的代价为 `n` 在变化过程中 <strong>所有</strong> 值之和。

请你返回将 `n` 变为 `m` 需要的 <strong>最小</strong> 代价，如果无法将 `n` 变为 `m` ，请你返回 -1 。

<strong>示例 1：</strong>

<strong>输入：</strong>n = 10, m = 12

<strong>输出：</strong>85

<strong>解释：</strong>

我们执行以下操作：

- 增加第一个数位，得到 `n =20` 。

- 增加第二个数位，得到 `n = 21`<strong></strong>。

- 增加第二个数位，得到 `n = 22` 。

- 减少第一个数位，得到 `n =12` 。

<strong>示例 2：</strong>

<strong>输入：</strong>n = 4, m = 8

<strong>输出：</strong>-1

<strong>解释：</strong>

无法将 `n` 变为 `m` 。

<strong>示例 3：</strong>

<strong>输入：</strong>n = 6, m = 2

<strong>输出：</strong>-1

<strong>解释：</strong>

由于 2 已经是质数，我们无法将 `n` 变为 `m` 。

<strong>提示：</strong>

- `1 <= n, m < 10⁴`

- `n` 和 `m` 包含的数位数目相同。

## 二、思考过程

先抓住题目的对象与目标：**使两个整数相等的数位操作**。它被标记为「图、数学、数论、最短路」，难度为「中等」。

第一层思考：把元素间关系写成边，问题就从“枚举组合”转为“在图上传播信息”。先确认是有向/无向、带权/无权，再选择遍历、最短路或连通性工具。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **图论**。形式化建模如下：

图 $G=(V,E)$，边权 $w:E\to\mathbb{R}$。BFS 按层扩展，满足
$$dist[v]=dist[u]+1,\quad (u,v)\in E,$$
得到无权图最短路；带权非负边使用 Dijkstra 的松弛
$$dist[v]=\min(dist[v],dist[u]+w(u,v)).$$
连通分量则等价于顶点集上的等价关系。

![图论结构示意图](../assets/diagrams/graph.svg)

*图：图模型：顶点是对象，边是关系或代价。*

## 四、算法设计

1. 建图并确定边权
2. 选择 BFS/DFS/最短路
3. 维护距离或访问标记
4. 汇总连通块或目标点

## 五、代码实现

```python3

import heapq

class Solution:
    def minOperations(self, n: int, m: int) -> int:
        LIMIT = 10000
        is_prime = [True] * LIMIT
        is_prime[0] = is_prime[1] = False
        for i in range(2, LIMIT):
            if is_prime[i]:
                for j in range(i * i, LIMIT, i):
                    is_prime[j] = False

        if is_prime[n] or is_prime[m]:
            return -1

        L = len(str(n))
        dist = {n: n}
        pq = [(n, n)]

        while pq:
            d, u = heapq.heappop(pq)
            if d != dist[u]:
                continue
            if u == m:
                return d
            s = list(str(u))
            for i in range(L):
                for delta in (1, -1):
                    nd = int(s[i]) + delta
                    if nd < 0 or nd > 9:
                        continue
                    if i == 0 and nd == 0:
                        continue
                    t = s[:]
                    t[i] = str(nd)
                    v = int("".join(t))
                    if v >= LIMIT or is_prime[v]:
                        continue
                    ndist = d + v
                    if ndist < dist.get(v, float("inf")):
                        dist[v] = ndist
                        heapq.heappush(pq, (ndist, v))
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 9 行：`for i in range(2, LIMIT):` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 15 行 `return -1`；第 26 行 `return d` |

代码的骨架是“维护 图论 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

BFS 按距离分层，首次到达即最短；Dijkstra 每次取出当前最小未确定点，非负边保证其距离不再被改进。

## 八、复杂度分析

- **时间**：O(|V| + |E|)（BFS/DFS）或 O(|E| log |V|)（最短路）
- **空间**：O(|V| + |E|)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 重边与自环
- 节点编号 0/1 基准
- 非连通图

## 十、算法地图

```mermaid
flowchart LR
    A["读题：使两个整数相等的数位操作"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

