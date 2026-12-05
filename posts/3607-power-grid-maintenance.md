---
title: "3607. 电网维护"
problem_id: "3607"
slug: "power-grid-maintenance"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "图", "数组", "哈希表", "有序集合", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/power-grid-maintenance/"
generated: "2026-12-05"
---

# 3607. 电网维护

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 图 · 数组 · 哈希表 · 有序集合 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/power-grid-maintenance/)

## 一、题意与约束

给你一个整数 `c`，表示 `c` 个电站，每个电站有一个唯一标识符 `id`，从 1 到 `c` 编号。

这些电站通过 `n` 条 <strong>双向</strong>电缆互相连接，表示为一个二维数组 `connections`，其中每个元素 `connections[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示电站 `u<sub>i</sub>` 和电站 `v<sub>i</sub>` 之间的连接。直接或间接连接的电站组成了一个 <strong>电网</strong>。

最初，<strong>所有</strong>电站均处于在线（正常运行）状态。

另给你一个二维数组 `queries`，其中每个查询属于以下 <strong>两种类型之一</strong>：

- 

`[1, x]`：请求对电站 `x` 进行维护检查。如果电站 `x` 在线，则它自行解决检查。如果电站 `x` 已离线，则检查由与 `x` 同一 <strong>电网</strong>中 <strong>编号最小</strong>的在线电站解决。如果该电网中 <strong>不存在</strong>任何 <strong>在线</strong>电站，则返回 -1。

- 

`[2, x]`：电站 `x` 离线（即变为非运行状态）。

返回一个整数数组，表示按照查询中出现的顺序，所有类型为 `[1, x]` 的查询结果。

<strong>注意：</strong>电网的结构是固定的；离线（非运行）的节点仍然属于其所在的电网，且离线操作不会改变电网的连接性。

<strong>示例 1：</strong>

<strong>输入：</strong> c = 5, connections = [[1,2],[2,3],[3,4],[4,5]], queries = [[1,3],[2,1],[1,1],[2,2],[1,2]]

<strong>输出：</strong> [3,2,3]

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/04/15/powergrid.jpg)

- 最初，所有电站 `{1, 2, 3, 4, 5}` 都在线，并组成一个电网。

- 查询 `[1,3]`：电站 3 在线，因此维护检查由电站 3 自行解决。

- 查询 `[2,1]`：电站 1 离线。剩余在线电站为 `{2, 3, 4, 5}`。

- 查询 `[1,1]`：电站 1 离线，因此检查由电网中编号最小的在线电站解决，即电站 2。

- 查询 `[2,2]`：电站 2 离线。剩余在线电站为 `{3, 4, 5}`。

- 查询 `[1,2]`：电站 2 离线，因此检查由电网中编号最小的在线电站解决，即电站 3。

<strong>示例 2：</strong>

<strong>输入：</strong> c = 3, connections = [], queries = [[1,1],[2,1],[1,1]]

<strong>输出：</strong> [1,-1]

<strong>解释：</strong>

- 没有连接，因此每个电站是一个独立的电网。

- 查询 `[1,1]`：电站 1 在线，且属于其独立电网，因此维护检查由电站 1 自行解决。

- 查询 `[2,1]`：电站 1 离线。

- 查询 `[1,1]`：电站 1 离线，且其电网中没有其他电站，因此结果为 -1。

<strong>提示：</strong>

- `1 <= c <= 10⁵`

- `0 <= n == connections.length <= min(10⁵, c * (c - 1) / 2)`

- `connections[i].length == 2`

- `1 <= u<sub>i</sub>, v<sub>i</sub><= c`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `1 <= queries.length <= 2 * 10⁵`

- `queries[i].length == 2`

- `queries[i][0]` 为 1 或 2。

- `1 <= queries[i][1] <= c`

## 二、思考过程

先抓住题目的对象与目标：**电网维护**。它被标记为「深度优先搜索、广度优先搜索、并查集、图」，难度为「中等」。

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
    def processQueries(self, c: int, connections: List[List[int]], queries: List[List[int]]) -> List[int]:
        p = list(range(c + 1))
        def find(a):
            while p[a] != a:
                p[a] = p[p[a]]
                a = p[a]
            return a
        for u, v in connections:
            a, b = find(u), find(v)
            if a != b:
                p[a] = b
        heaps = {}
        for i in range(1, c + 1):
            r = find(i)
            heaps.setdefault(r, []).append(i)
        for r in heaps:
            heapq.heapify(heaps[r])
        offline = [False] * (c + 1)
        out = []
        for q, x in queries:
            if q == 2:
                offline[x] = True
            else:
                if not offline[x]:
                    out.append(x)
                else:
                    r = find(x)
                    h = heaps.get(r, [])
                    while h and offline[h[0]]:
                        heapq.heappop(h)
                    out.append(h[0] if h else -1)
        return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 6 行：`while p[a] != a:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；堆维护候选顺序 |
| 返回 | 第 9 行 `return a`；第 34 行 `return out` |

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
    A["读题：电网维护"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

