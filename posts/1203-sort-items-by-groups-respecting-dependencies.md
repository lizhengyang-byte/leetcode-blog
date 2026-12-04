---
title: "1203. 项目管理"
problem_id: "1203"
slug: "sort-items-by-groups-respecting-dependencies"
difficulty: "困难"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "图", "拓扑排序", "有向无环图"]
language: "Python 3"
source: "https://leetcode.cn/problems/sort-items-by-groups-respecting-dependencies/"
generated: "2026-12-04"
---

# 1203. 项目管理

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 图 · 拓扑排序 · 有向无环图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/sort-items-by-groups-respecting-dependencies/)

## 一、题意与约束

有 `n` 个项目，每个项目或者不属于任何小组，或者属于 `m` 个小组之一。`group[i]` 表示第 `i` 个项目所属的小组，如果第 `i` 个项目不属于任何小组，则 `group[i]` 等于 `-1`。项目和小组都是从零开始编号的。可能存在小组不负责任何项目，即没有任何项目属于这个小组。

请你帮忙按要求安排这些项目的进度，并返回排序后的项目列表：

- 同一小组的项目，排序后在列表中彼此相邻。

- 项目之间存在一定的依赖关系，我们用一个列表 `beforeItems` 来表示，其中 `beforeItems[i]` 表示在进行第 `i` 个项目前（位于第 `i` 个项目左侧）应该完成的所有项目。

如果存在多个解决方案，只需要返回其中任意一个即可。如果没有合适的解决方案，就请返回一个 <strong>空列表</strong>。

<strong>示例 1：</strong>

<strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/09/22/1359_ex1.png)

</strong>

```
输入：n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3,6],[],[],[]]
输出：[6,3,4,1,5,2,0,7]
```

<strong>示例 2：</strong>

```
输入：n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3],[],[4],[]]
输出：[]
解释：与示例 1 大致相同，但是在排序后的列表中，4 必须放在 6 的前面。
```

<strong>提示：</strong>

- `1 <= m <= n <= 3 * 10⁴`

- `group.length == beforeItems.length == n`

- `-1 <= group[i] <= m - 1`

- `0 <= beforeItems[i].length <= n - 1`

- `0 <= beforeItems[i][j] <= n - 1`

- `i != beforeItems[i][j]`

- `beforeItems[i]` 不含重复元素

## 二、思考过程

先抓住题目的对象与目标：**项目管理**。它被标记为「深度优先搜索、广度优先搜索、图、拓扑排序」，难度为「困难」。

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
    def sortItems(self, n, m, group, beforeItems):
        g = group[:]
        nxt = m
        for i in range(n):
            if g[i] == -1:
                g[i] = nxt
                nxt += 1
        from collections import defaultdict
        intra = [[] for _ in range(n)]
        indeg_item = [0] * n
        inter = defaultdict(set)
        indeg_group = defaultdict(int)
        for i in range(n):
            for u in beforeItems[i]:
                if g[u] == g[i]:
                    intra[u].append(i)
                    indeg_item[i] += 1
                else:
                    if g[i] not in inter[g[u]]:
                        inter[g[u]].add(g[i])
                        indeg_group[g[i]] += 1
        from collections import deque
        def topo(nodes, adj, indeg):
            q = deque([x for x in nodes if indeg[x] == 0])
            res = []
            while q:
                u = q.popleft()
                res.append(u)
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return res
        members = defaultdict(list)
        for i in range(n):
            members[g[i]].append(i)
        groups = list(members.keys())
        gt = topo(groups, inter, indeg_group)
        if len(gt) != len(groups):
            return []
        res = []
        for grp in gt:
            items = members[grp]
            order = topo(items, intra, indeg_item)
            if len(order) != len(items):
                return []
            res.extend(order)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 5 行：`for i in range(n):` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 34 行 `return res`；第 41 行 `return []` |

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
    A["读题：项目管理"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

