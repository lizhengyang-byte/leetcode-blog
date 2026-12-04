---
title: "827. 最大人工岛"
problem_id: "827"
slug: "making-a-large-island"
difficulty: "困难"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/making-a-large-island/"
generated: "2026-12-04"
---

# 827. 最大人工岛

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/making-a-large-island/)

## 一、题意与约束

给你一个大小为 `n x n` 二进制矩阵 `grid` 。<strong>最多</strong> 只能将一格 `0` 变成 `1` 。

返回执行此操作后，`grid` 中最大的岛屿面积是多少？

<strong>岛屿</strong> 由一组上、下、左、右四个方向相连的 `1` 形成。

<strong>示例 1:</strong>

```
输入: grid = [[1, 0], [0, 1]]
输出: 3
解释: 将一格0变成1，最终连通两个小岛得到面积为 3 的岛屿。
```

<strong>示例 2:</strong>

```
输入: grid = [[1, 1], [1, 0]]
输出: 4
解释: 将一格0变成1，岛屿的面积扩大为 4。
```

<strong>示例 3:</strong>

```
输入: grid = [[1, 1], [1, 1]]
输出: 4
解释: 没有0可以让我们变成1，面积依然为 4。
```

<strong>提示：</strong>

- `n == grid.length`

- `n == grid[i].length`

- `1 <= n <= 500`

- `grid[i][j]` 为 `0` 或 `1`

## 二、思考过程

先抓住题目的对象与目标：**最大人工岛**。它被标记为「深度优先搜索、广度优先搜索、并查集、数组」，难度为「困难」。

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
    def largestIsland(self, grid: List[List[int]]) -> int:
        n = len(grid)
        label = [[0]*n for _ in range(n)]
        sizes = {}
        lab = 0
        for i in range(n):
            for j in range(n):
                if grid[i][j] and label[i][j] == 0:
                    lab += 1
                    st = [(i, j)]
                    label[i][j] = lab
                    size = 0
                    while st:
                        x, y = st.pop()
                        size += 1
                        for a, b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                            if 0 <= a < n and 0 <= b < n and grid[a][b] and label[a][b] == 0:
                                label[a][b] = lab
                                st.append((a, b))
                    sizes[lab] = size
        best = max(sizes.values()) if sizes else 0
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 0:
                    parts = set()
                    for a, b in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                        if 0 <= a < n and 0 <= b < n and label[a][b]:
                            parts.add(label[a][b])
                    best = max(best, 1 + sum(sizes[p] for p in parts))
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 4 行：`label = [[0]*n for _ in range(n)]` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 31 行 `return best` |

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
    A["读题：最大人工岛"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

