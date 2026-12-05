---
title: "3812. 翻转树上最少边"
problem_id: "3812"
slug: "minimum-edge-toggles-on-a-tree"
difficulty: "困难"
category: "图论"
tags: ["树", "深度优先搜索", "图", "拓扑排序", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-edge-toggles-on-a-tree/"
generated: "2026-12-05"
---

# 3812. 翻转树上最少边

> **难度**：困难　**主题**：树 · 深度优先搜索 · 图 · 拓扑排序 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-edge-toggles-on-a-tree/)

## 一、题意与约束

给你一棵包含 `n` 个节点的 <strong>无向树</strong>，节点编号从 0 到 `n - 1`。该树由长度为 `n - 1` 的二维整数数组 `edges` 表示，其中 `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]` 表示树中节点 `a<sub>i</sub>` 和 `b<sub>i</sub>` 之间存在一条边。

另外给你两个长度为 `n` 的 <strong>二进制</strong> 字符串 `start` 和 `target`。对于每个节点 `x`，`start[x]` 是其初始颜色，而 `target[x]` 是其目标颜色。

在一次操作中，你可以选择下标为 `i` 的一条边并 <strong>翻转</strong> 它的两个端点。也就是说，如果这条边是 `[u, v]`，那么节点 `u` 和 `v` 的颜色 <strong>各自</strong> 从 `'0'` 变为 `'1'`，或者从 `'1'` 变为 `'0'`。

返回一个边下标数组，执行这些边对应的操作可以将 `start` 转换为 `target`。在所有有效序列中找出 <strong>长度最短</strong> 的序列，以 <strong>升序</strong> 返回边下标。

如果无法将 `start` 转换为 `target`，则返回一个仅包含单个元素 -1 的数组。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/12/18/example1.png)

</strong>

<strong>输入：</strong> n = 3, edges = [[0,1],[1,2]], start = "010", target = "100"

<strong>输出：</strong> [0]

<strong>解释：</strong>

翻转下标为 0 的边，这会改变节点 0 和 1 的颜色。

字符串从 `"010"` 变为 `"100"`，与目标匹配。

<strong>示例 2：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/12/18/example2.png)

</strong>

<strong>输入：</strong> n = 7, edges = [[0,1],[1,2],[2,3],[3,4],[3,5],[1,6]], start = "0011000", target = "0010001"

<strong>输出：</strong> [1,2,5]

<strong>解释：</strong>

- 翻转下标为 1 的边，改变节点 1 和 2 的颜色。

- 翻转下标为 2 的边，改变节点 2 和 3 的颜色。

- 翻转下标为 5 的边，改变节点 1 和 6 的颜色。

执行这些操作后，结果字符串变为 `"0010001"`，与目标匹配。

<strong>示例 3：</strong>

<strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/12/18/example3.png)

</strong>

<strong>输入：</strong> n = 2, edges = [[0,1]], start = "00", target = "01"

<strong>输出：</strong> [-1]

<strong>解释：</strong>

不存在可以将 `"00"` 转换为 `"01"` 的边翻转序列。因此，我们返回 `[-1]`。

<strong>提示：</strong>

- `2 <= n == start.length == target.length <= 10⁵`

- `edges.length == n - 1`

- `edges[i] = [a<sub>i</sub>, b<sub>i</sub>]`

- `0 <= a<sub>i</sub>, b<sub>i</sub>< n`

- `start[i]` 是 `'0'` 或 `'1'`。

- `target[i]` 是 `'0'` 或 `'1'`。

- 输入数据保证 `edges` 构成一棵有效的树。

## 二、思考过程

先抓住题目的对象与目标：**翻转树上最少边**。它被标记为「树、深度优先搜索、图、拓扑排序」，难度为「困难」。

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
    def minimumFlips(self, n: int, edges: list[list[int]], start: str, target: str) -> list[int]:
        diff = [1 if start[i] != target[i] else 0 for i in range(n)]
        adj = [[] for _ in range(n)]
        for idx, (u, v) in enumerate(edges):
            adj[u].append((v, idx))
            adj[v].append((u, idx))
        par = [-1] * n
        pidx = [-1] * n
        par[0] = -2
        order = [0]
        for u in order:
            for v, idx in adj[u]:
                if par[v] == -1:
                    par[v] = u
                    pidx[v] = idx
                    order.append(v)
        chosen = [False] * len(edges)
        for u in reversed(order):
            p = 0
            for v, idx in adj[u]:
                if par[v] == u and chosen[idx]:
                    p ^= 1
            if u == 0:
                if p != diff[u]:
                    return [-1]
            else:
                if p != diff[u]:
                    chosen[pidx[u]] = True
        return [i for i, c in enumerate(chosen) if c]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 8 处循环；首个循环在第 4 行：`diff = [1 if start[i] != target[i] else 0 for i in range(n)]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 27 行 `return [-1]`；第 31 行 `return [i for i, c in enumerate(chosen) if c]` |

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
    A["读题：翻转树上最少边"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

