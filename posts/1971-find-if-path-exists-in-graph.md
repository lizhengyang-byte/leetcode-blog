---
title: "1971. 寻找图中是否存在路径"
problem_id: "1971"
slug: "find-if-path-exists-in-graph"
difficulty: "简单"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "图"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-if-path-exists-in-graph/"
generated: "2026-12-05"
---

# 1971. 寻找图中是否存在路径

> **难度**：简单　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-if-path-exists-in-graph/)

## 一、题意与约束

有一个具有 `n` 个顶点的 <strong>双向</strong> 图，其中每个顶点标记从 `0` 到 `n - 1`（包含 `0` 和 `n - 1`）。图中的边用一个二维整数数组 `edges` 表示，其中 `edges[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示顶点 `ui` 和顶点 `vi` 之间的双向边。 每个顶点对由 <strong>最多一条</strong> 边连接，并且没有顶点存在与自身相连的边。

请你确定是否存在从顶点 `source` 开始，到顶点 `destination` 结束的 <strong>有效路径</strong> 。

给你数组 `edges` 和整数 `n`、`source` 和 `destination`，如果从 `source` 到 `destination` 存在 <strong>有效路径</strong> ，则返回 `true`，否则返回 `false` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/08/14/validpath-ex1.png)

```
输入：n = 3, edges = [[0,1],[1,2],[2,0]], source = 0, destination = 2
输出：true
解释：存在由顶点 0 到顶点 2 的路径:
- 0 → 1 → 2 
- 0 → 2
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/08/14/validpath-ex2.png)

```
输入：n = 6, edges = [[0,1],[0,2],[3,5],[5,4],[4,3]], source = 0, destination = 5
输出：false
解释：不存在由顶点 0 到顶点 5 的路径.
```

<strong>提示：</strong>

- `1 <= n <= 2 * 10⁵`

- `0 <= edges.length <= 2 * 10⁵`

- `edges[i].length == 2`

- `0 <= u<sub>i</sub>, v<sub>i</sub><= n - 1`

- `u<sub>i</sub>!= v<sub>i</sub>`

- `0 <= source, destination <= n - 1`

- 不存在重复边

- 不存在指向顶点自身的边

## 二、思考过程

先抓住题目的对象与目标：**寻找图中是否存在路径**。它被标记为「深度优先搜索、广度优先搜索、并查集、图」，难度为「简单」。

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
    def validPath(self, n, edges, source, destination):
        par=list(range(n))
        def f(x):
            while par[x]!=x:
                par[x]=par[par[x]]; x=par[x]
            return x
        for a,b in edges:
            ra,rb=f(a),f(b)
            if ra!=rb: par[ra]=rb
        return f(source)==f(destination)
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`while par[x]!=x:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 7 行 `return x`；第 11 行 `return f(source)==f(destination)` |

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
    A["读题：寻找图中是否存在路径"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

