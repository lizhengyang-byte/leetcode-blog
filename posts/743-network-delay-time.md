---
title: "743. 网络延迟时间"
problem_id: "743"
slug: "network-delay-time"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "图", "最短路", "Dijkstra 算法", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/network-delay-time/"
generated: "2026-12-05"
---

# 743. 网络延迟时间

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 图 · 最短路 · Dijkstra 算法 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/network-delay-time/)

## 一、题意与约束

有 `n` 个网络节点，标记为 `1` 到 `n`。

给你一个列表 `times`，表示信号经过 <strong>有向</strong> 边的传递时间。 `times[i] = (u<sub>i</sub>, v<sub>i</sub>, w<sub>i</sub>)`，其中 `u<sub>i</sub>` 是源节点，`v<sub>i</sub>` 是目标节点， `w<sub>i</sub>` 是一个信号从源节点传递到目标节点的时间。

现在，从某个节点 `K` 发出一个信号。需要多久才能使所有节点都收到信号？如果不能使所有节点收到信号，返回 `-1` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2019/05/23/931_example_1.png)

```
输入：times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2
输出：2
```

<strong>示例 2：</strong>

```
输入：times = [[1,2,1]], n = 2, k = 1
输出：1
```

<strong>示例 3：</strong>

```
输入：times = [[1,2,1]], n = 2, k = 2
输出：-1
```

<strong>提示：</strong>

- `1 <= k <= n <= 100`

- `1 <= times.length <= 6000`

- `times[i].length == 3`

- `1 <= u<sub>i</sub>, v<sub>i</sub><= n`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `0 <= w<sub>i</sub><= 100`

- 所有 `(u<sub>i</sub>, v<sub>i</sub>)` 对都 <strong>互不相同</strong>（即，不含重复边）

## 二、思考过程

先抓住题目的对象与目标：**网络延迟时间**。它被标记为「深度优先搜索、广度优先搜索、图、最短路」，难度为「中等」。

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
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        import heapq
        g = [[] for _ in range(n+1)]
        for u, v, w in times:
            g[u].append((v, w))
        dist = [10**18]*(n+1)
        dist[k] = 0
        h = [(0, k)]
        while h:
            d, u = heapq.heappop(h)
            if d > dist[u]:
                continue
            for v, w in g[u]:
                if d + w < dist[v]:
                    dist[v] = d + w
                    heapq.heappush(h, (d+w, v))
        mx = max(dist[1:])
        return -1 if mx >= 10**18 else mx

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 4 行：`g = [[] for _ in range(n+1)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；堆维护候选顺序 |
| 返回 | 第 19 行 `return -1 if mx >= 10**18 else mx` |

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
    A["读题：网络延迟时间"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

