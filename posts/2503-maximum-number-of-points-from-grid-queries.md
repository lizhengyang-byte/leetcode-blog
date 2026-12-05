---
title: "2503. 矩阵查询可获得的最大分数"
problem_id: "2503"
slug: "maximum-number-of-points-from-grid-queries"
difficulty: "困难"
category: "图论"
tags: ["广度优先搜索", "并查集", "数组", "双指针", "矩阵", "排序", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-number-of-points-from-grid-queries/"
generated: "2026-12-05"
---

# 2503. 矩阵查询可获得的最大分数

> **难度**：困难　**主题**：广度优先搜索 · 并查集 · 数组 · 双指针 · 矩阵 · 排序 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-number-of-points-from-grid-queries/)

## 一、题意与约束

给你一个大小为 `m x n` 的整数矩阵 `grid` 和一个大小为 `k` 的数组 `queries` 。

找出一个大小为 `k` 的数组 `answer` ，且满足对于每个整数 `queries[i]` ，你从矩阵 <strong>左上角</strong> 单元格开始，重复以下过程：

- 如果 `queries[i]` <strong>严格</strong> 大于你当前所处位置单元格，如果该单元格是第一次访问，则获得 1 分，并且你可以移动到所有 `4` 个方向（上、下、左、右）上任一 <strong>相邻</strong> 单元格。

- 否则，你不能获得任何分，并且结束这一过程。

在过程结束后，`answer[i]` 是你可以获得的最大分数。注意，对于每个查询，你可以访问同一个单元格 <strong>多次</strong> 。

返回结果数组 `answer` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/03/15/image1.png)

```
输入：grid = [[1,2,3],[2,5,7],[3,5,1]], queries = [5,6,2]
输出：[5,8,1]
解释：上图展示了每个查询中访问并获得分数的单元格。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/10/20/yetgriddrawio-2.png)

```
输入：grid = [[5,2,1],[1,1,2]], queries = [3]
输出：[0]
解释：无法获得分数，因为左上角单元格的值大于等于 3 。
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `2 <= m, n <= 1000`

- `4 <= m * n <= 10⁵`

- `k == queries.length`

- `1 <= k <= 10⁴`

- `1 <= grid[i][j], queries[i] <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**矩阵查询可获得的最大分数**。它被标记为「广度优先搜索、并查集、数组、双指针」，难度为「困难」。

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
    def maxPoints(self, grid: list[list[int]], queries: list[int]) -> list[int]:
        m = len(grid)
        n = len(grid[0])
        cells = []
        for i in range(m):
            for j in range(n):
                cells.append((grid[i][j], i, j))
        cells.sort()
        parent = list(range(m * n))
        size = [1] * (m * n)
        active = [False] * (m * n)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        order = sorted(range(len(queries)), key=lambda i: queries[i])
        ans = [0] * len(queries)
        pts = 0
        for qi in order:
            lim = queries[qi]
            while pts < len(cells) and cells[pts][0] < lim:
                v, i, j = cells[pts]
                pts += 1
                idx = i * n + j
                active[idx] = True
                for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    ni, nj = i + di, j + dj
                    if 0 <= ni < m and 0 <= nj < n:
                        nb = ni * n + nj
                        if active[nb]:
                            a, b = find(idx), find(nb)
                            if a != b:
                                parent[a] = b
                                size[b] += size[a]
            root = find(0)
            ans[qi] = size[root] if active[0] else 0
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 7 行：`for i in range(m):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 19 行 `return x`；第 42 行 `return ans` |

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
    A["读题：矩阵查询可获得的最大分数"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

