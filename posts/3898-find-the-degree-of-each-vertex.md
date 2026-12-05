---
title: "3898. 统计每个顶点的度"
problem_id: "3898"
slug: "find-the-degree-of-each-vertex"
difficulty: "简单"
category: "图论"
tags: ["图", "数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-degree-of-each-vertex/"
generated: "2026-12-05"
---

# 3898. 统计每个顶点的度

> **难度**：简单　**主题**：图 · 数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-degree-of-each-vertex/)

## 一、题意与约束

给你一个大小为 `n x n` 的二维整数数组 `matrix`，以邻接矩阵形式表示一个 <strong>无向图</strong>。该图包含 `n` 个顶点，编号从 0 到 `n - 1`。

- `matrix[i][j] = 1` 表示顶点 `i` 与顶点 `j` 之间存在一条边。

- `matrix[i][j] = 0` 表示顶点 `i` 与顶点 `j` 之间不存在边。

顶点的 <strong>度（degree）</strong>定义为与该顶点相连的边的数量。

请返回一个长度为 `n` 的整数数组 `ans`，其中 `ans[i]` 表示顶点 `i` 的度。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/03/14/g41f.png)

<strong>输入：</strong> matrix = [[0,1,1],[1,0,1],[1,1,0]]

<strong>输出：</strong> [2,2,2]

<strong>解释：</strong>

- 顶点 0 与顶点 1 和 2 相连，因此其度为 2。

- 顶点 1 与顶点 0 和 2 相连，因此其度为 2。

- 顶点 2 与顶点 0 和 1 相连，因此其度为 2。

因此，答案为 `[2, 2, 2]`。

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2026/03/14/g42f.png)

<strong>输入：</strong> matrix = [[0,1,0],[1,0,0],[0,0,0]]

<strong>输出：</strong> [1,1,0]

<strong>解释：</strong>

- 顶点 0 与顶点 1 相连，因此其度为 1。

- 顶点 1 与顶点 0 相连，因此其度为 1。

- 顶点 2 没有与任何顶点相连，因此其度为 0。

因此，答案为 `[1, 1, 0]`。

<strong>示例 3：</strong>

<strong>输入：</strong> matrix = [[0]]

<strong>输出：</strong> [0]

<strong>解释：</strong>

图中只有一个顶点，且没有任何边与其相连，因此答案为 `[0]`。

<strong>提示：</strong>

- `1 <= n == matrix.length == matrix[i].length <= 100`

- `matrix[i][i] == 0`

- `matrix[i][j]` 仅为 0 或 1

- `matrix[i][j] == matrix[j][i]`

## 二、思考过程

先抓住题目的对象与目标：**统计每个顶点的度**。它被标记为「图、数组、矩阵」，难度为「简单」。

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

class Solution:
    def findDegrees(self, matrix: List[List[int]]) -> List[int]:
        return [sum(row) for row in matrix]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`return [sum(row) for row in matrix]` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return [sum(row) for row in matrix]` |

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
    A["读题：统计每个顶点的度"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

