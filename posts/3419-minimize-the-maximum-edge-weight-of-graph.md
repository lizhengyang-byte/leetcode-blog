---
title: "3419. 图的最大边权的最小值"
problem_id: "3419"
slug: "minimize-the-maximum-edge-weight-of-graph"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "图", "二分查找", "最短路"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimize-the-maximum-edge-weight-of-graph/"
generated: "2026-12-05"
---

# 3419. 图的最大边权的最小值

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 图 · 二分查找 · 最短路　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimize-the-maximum-edge-weight-of-graph/)

## 一、题意与约束

给你两个整数 `n` 和 `threshold` ，同时给你一个 `n` 个节点的 <strong>有向</strong> 带权图，节点编号为 `0` 到 `n - 1` 。这个图用 <strong>二维</strong> 整数数组 `edges` 表示，其中 `edges[i] = [A<sub>i</sub>, B<sub>i</sub>, W<sub>i</sub>]` 表示节点 `A<sub>i</sub>` 到节点 `B<sub>i</sub>` 之间有一条边权为 `W<sub>i</sub>`的有向边。

你需要从这个图中删除一些边（也可能 <strong>不</strong> 删除任何边），使得这个图满足以下条件：

- 所有其他节点都可以到达节点 0 。

- 图中剩余边的 <strong>最大</strong> 边权值尽可能小。

- 每个节点都 <strong>至多</strong> 有 `threshold` 条出去的边。

请你返回删除必要的边后，<strong>最大</strong> 边权的 <strong>最小值</strong> 为多少。如果无法满足所有的条件，请你返回 -1 。

<strong>示例 1：</strong>

<strong>输入：</strong>n = 5, edges = [[1,0,1],[2,0,2],[3,0,1],[4,3,1],[2,1,1]], threshold = 2

<strong>输出：</strong>1

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/12/09/s-1.png)

删除边 `2 -> 0` 。剩余边中的最大值为 1 。

<strong>示例 2：</strong>

<strong>输入：</strong>n = 5, edges = [[0,1,1],[0,2,2],[0,3,1],[0,4,1],[1,2,1],[1,4,1]], threshold = 1

<strong>输出：</strong>-1

<strong>解释：</strong>

无法从节点 2 到节点 0 。

<strong>示例 3：</strong>

<strong>输入：</strong>n = 5, edges = [[1,2,1],[1,3,3],[1,4,5],[2,3,2],[3,4,2],[4,0,1]], threshold = 1

<strong>输出：</strong>2

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/12/09/s2-1.png)

删除边 `1 -> 3` 和 `1 -> 4` 。剩余边中的最大值为 2 。

<strong>示例 4：</strong>

<strong>输入：</strong>n = 5, edges = [[1,2,1],[1,3,3],[1,4,5],[2,3,2],[4,0,1]], threshold = 1

<strong>输出：</strong>-1

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `1 <= threshold <= n - 1`

- `1 <= edges.length <= min(10⁵, n * (n - 1) / 2).`

- `edges[i].length == 3`

- `0 <= A<sub>i</sub>, B<sub>i</sub>< n`

- `A<sub>i</sub>!= B<sub>i</sub>`

- `1 <= W<sub>i</sub><= 10⁶`

- 一对节点之间 <strong>可能</strong> 会有多条边，但它们的权值互不相同。

## 二、思考过程

先抓住题目的对象与目标：**图的最大边权的最小值**。它被标记为「深度优先搜索、广度优先搜索、图、二分查找」，难度为「中等」。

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
from collections import deque
class Solution:
    def minMaxWeight(self, n: int, edges: List[List[int]], threshold: int) -> int:
        rev = [[] for _ in range(n)]
        maxw = 0
        for a, b, w in edges:
            rev[b].append((a, w))
            maxw = max(maxw, w)
        def ok(W):
            seen = [False] * n
            seen[0] = True
            q = deque([0])
            cnt = 1
            while q:
                v = q.popleft()
                for u, w in rev[v]:
                    if not seen[u] and w <= W:
                        seen[u] = True
                        cnt += 1
                        q.append(u)
            return cnt == n
        if not ok(maxw):
            return -1
        lo, hi = 0, maxw
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 4 行：`rev = [[] for _ in range(n)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 21 行 `return cnt == n`；第 23 行 `return -1` |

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
    A["读题：图的最大边权的最小值"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

