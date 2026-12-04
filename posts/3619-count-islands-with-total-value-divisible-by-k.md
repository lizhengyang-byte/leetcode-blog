---
title: "3619. 总价值可以被 K 整除的岛屿数目"
problem_id: "3619"
slug: "count-islands-with-total-value-divisible-by-k"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-islands-with-total-value-divisible-by-k/"
generated: "2026-12-04"
---

# 3619. 总价值可以被 K 整除的岛屿数目

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-islands-with-total-value-divisible-by-k/)

## 一、题意与约束

给你一个 `m x n` 的矩阵 `grid` 和一个正整数 `k`。一个 <strong>岛屿</strong>是由 <strong>正</strong>整数（表示陆地）组成的，并且陆地间 <strong>四周</strong>连通（水平或垂直）。

一个岛屿的总价值是该岛屿中所有单元格的值之和。

返回总价值可以被 `k` <strong>整除</strong>的岛屿数量。

<strong>示例 1:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/03/06/example1griddrawio-1.png)

<strong>输入:</strong> grid = [[0,2,1,0,0],[0,5,0,0,5],[0,0,1,0,0],[0,1,4,7,0],[0,2,0,0,8]], k = 5

<strong>输出:</strong> 2

<strong>解释:</strong>

网格中包含四个岛屿。蓝色高亮显示的岛屿的总价值可以被 5 整除，而红色高亮显示的岛屿则不能。

<strong>示例 2:</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/03/06/example2griddrawio.png)

<strong>输入:</strong> grid = [[3,0,3,0], [0,3,0,3], [3,0,3,0]], k = 3

<strong>输出:</strong> 6

<strong>解释:</strong>

网格中包含六个岛屿，每个岛屿的总价值都可以被 3 整除。

<strong>提示:</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m, n <= 1000`

- `1 <= m * n <= 10⁵`

- `0 <= grid[i][j] <= 10⁶`

- `1 <= k <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**总价值可以被 K 整除的岛屿数目**。它被标记为「深度优先搜索、广度优先搜索、并查集、数组」，难度为「中等」。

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
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        m = len(grid)
        n = len(grid[0])
        seen = [[False] * n for _ in range(m)]
        cnt = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] and not seen[i][j]:
                    seen[i][j] = True
                    st = [(i, j)]
                    s = 0
                    while st:
                        r, c = st.pop()
                        s += grid[r][c]
                        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] and not seen[nr][nc]:
                                seen[nr][nc] = True
                                st.append((nr, nc))
                    if s % k == 0:
                        cnt += 1
        return cnt

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`seen = [[False] * n for _ in range(m)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 22 行 `return cnt` |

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
    A["读题：总价值可以被 K 整除的岛屿数目"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

