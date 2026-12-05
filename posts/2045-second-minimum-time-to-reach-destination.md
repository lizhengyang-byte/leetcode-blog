---
title: "2045. 到达目的地的第二短时间"
problem_id: "2045"
slug: "second-minimum-time-to-reach-destination"
difficulty: "困难"
category: "图论"
tags: ["广度优先搜索", "图", "k 短路", "最短路", "Dijkstra 算法"]
language: "Python 3"
source: "https://leetcode.cn/problems/second-minimum-time-to-reach-destination/"
generated: "2026-12-05"
---

# 2045. 到达目的地的第二短时间

> **难度**：困难　**主题**：广度优先搜索 · 图 · k 短路 · 最短路 · Dijkstra 算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/second-minimum-time-to-reach-destination/)

## 一、题意与约束

城市用一个 <strong>双向连通</strong> 图表示，图中有 `n` 个节点，从 `1` 到 `n` 编号（包含 `1` 和 `n`）。图中的边用一个二维整数数组 `edges` 表示，其中每个 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示一条节点 `u<sub>i</sub>` 和节点 `v<sub>i</sub>` 之间的双向连通边。每组节点对由 <strong>最多一条</strong> 边连通，顶点不存在连接到自身的边。穿过任意一条边的时间是 `time` 分钟。

每个节点都有一个交通信号灯，每 `change` 分钟改变一次，从绿色变成红色，再由红色变成绿色，循环往复。所有信号灯都 <strong>同时</strong> 改变。你可以在 <strong>任何时候</strong> 进入某个节点，但是 <strong>只能</strong> 在节点 <strong>信号灯是绿色时</strong> 才能离开。如果信号灯是 <strong>绿色</strong> ，你 <strong>不能</strong> 在节点等待，必须离开。

<strong>第二小的值</strong> 是 <strong>严格大于</strong> 最小值的所有值中最小的值。

- 例如，`[2, 3, 4]` 中第二小的值是 `3` ，而 `[2, 2, 4]` 中第二小的值是 `4` 。

给你 `n`、`edges`、`time` 和 `change` ，返回从节点 `1` 到节点 `n` 需要的 <strong>第二短时间</strong> 。

<strong>注意：</strong>

- 你可以 <strong>任意次</strong> 穿过任意顶点，<strong>包括</strong> `1` 和 `n` 。

- 你可以假设在 <strong>启程时</strong> ，所有信号灯刚刚变成 <strong>绿色</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/29/e1.png)

        

![题面示意图](https://assets.leetcode.com/uploads/2021/09/29/e2.png)

```
输入：n = 5, edges = [[1,2],[1,3],[1,4],[3,4],[4,5]], time = 3, change = 5
输出：13
解释：
上面的左图展现了给出的城市交通图。
右图中的蓝色路径是最短时间路径。
花费的时间是：
- 从节点 1 开始，总花费时间=0
- 1 -> 4：3 分钟，总花费时间=3
- 4 -> 5：3 分钟，总花费时间=6
因此需要的最小时间是 6 分钟。

右图中的红色路径是第二短时间路径。
- 从节点 1 开始，总花费时间=0
- 1 -> 3：3 分钟，总花费时间=3
- 3 -> 4：3 分钟，总花费时间=6
- 在节点 4 等待 4 分钟，总花费时间=10
- 4 -> 5：3 分钟，总花费时间=13
因此第二短时间是 13 分钟。 
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/29/eg2.png)

```
输入：n = 2, edges = [[1,2]], time = 3, change = 2
输出：11
解释：
最短时间路径是 1 -> 2 ，总花费时间 = 3 分钟
第二短时间路径是 1 -> 2 -> 1 -> 2 ，总花费时间 = 11 分钟
```

<strong>提示：</strong>

- `2 <= n <= 10⁴`

- `n - 1 <= edges.length <= min(2 * 10⁴, n * (n - 1) / 2)`

- `edges[i].length == 2`

- `1 <= u<sub>i</sub>, v<sub>i</sub><= n`

- `u<sub>i</sub>!= v<sub>i</sub>`

- 不含重复边

- 每个节点都可以从其他节点直接或者间接到达

- `1 <= time, change <= 10³`

## 二、思考过程

先抓住题目的对象与目标：**到达目的地的第二短时间**。它被标记为「广度优先搜索、图、k 短路、最短路」，难度为「困难」。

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

from typing import List
from collections import deque, defaultdict

class Solution:
    def secondMinimum(self, n: int, edges: List[List[int]], time: int, change: int) -> int:
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        INF = float('inf')
        dist1 = [INF] * (n + 1)
        dist2 = [INF] * (n + 1)
        dist1[1] = 0
        q = deque([(1, 0)])
        while q:
            u, t = q.popleft()
            if (t // change) % 2 == 1:
                t += change - (t % change)
            for v in adj[u]:
                nt = t + time
                if nt < dist1[v]:
                    dist2[v] = dist1[v]
                    dist1[v] = nt
                    q.append((v, nt))
                elif dist1[v] < nt < dist2[v]:
                    dist2[v] = nt
                    q.append((v, nt))
        return dist2[n]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 5 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`for u, v in edges:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 29 行 `return dist2[n]` |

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
    A["读题：到达目的地的第二短时间"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

