---
title: "797. 所有可能的路径"
problem_id: "797"
slug: "all-paths-from-source-to-target"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "图", "回溯", "有向无环图"]
language: "Python 3"
source: "https://leetcode.cn/problems/all-paths-from-source-to-target/"
generated: "2026-12-04"
---

# 797. 所有可能的路径

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 图 · 回溯 · 有向无环图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/all-paths-from-source-to-target/)

## 一、题意与约束

给你一个有 `n` 个节点的 <strong>有向无环图（DAG）</strong>，请你找出从节点 `0` 到节点 `n-1` 的所有路径并输出（<strong>不要求按特定顺序</strong>）

 `graph[i]` 是一个从节点 `i` 可以访问的所有节点的列表（即从节点 `i` 到节点 `graph[i][j]`存在一条有向边）。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/09/28/all_1.jpg)

```
输入：graph = [[1,2],[3],[3],[]]
输出：[[0,1,3],[0,2,3]]
解释：有两条路径 0 -> 1 -> 3 和 0 -> 2 -> 3
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/09/28/all_2.jpg)

```
输入：graph = [[4,3,1],[3,2,4],[3],[4],[]]
输出：[[0,4],[0,3,4],[0,1,3,4],[0,1,2,3,4],[0,1,4]]
```

<strong>提示：</strong>

- `n == graph.length`

- `2 <= n <= 15`

- `0 <= graph[i][j] < n`

- `graph[i][j] != i`（即不存在自环）

- `graph[i]` 中的所有元素 <strong>互不相同</strong>

- 保证输入为 <strong>有向无环图（DAG）</strong>

## 二、思考过程

先抓住题目的对象与目标：**所有可能的路径**。它被标记为「深度优先搜索、广度优先搜索、图、回溯」，难度为「中等」。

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
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[str]]:
        n = len(graph)
        res = []

        def dfs(u, path):
            if u == n-1:
                res.append(path[:])
                return
            for v in graph[u]:
                path.append(v)
                dfs(v, path)
                path.pop()

        dfs(0, [0])
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 10 行：`for v in graph[u]:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 9 行 `return`；第 16 行 `return res` |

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
    A["读题：所有可能的路径"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

