---
title: "1632. 矩阵转换后的排名"
problem_id: "1632"
slug: "rank-transform-of-a-matrix"
difficulty: "困难"
category: "图论"
tags: ["并查集", "图", "拓扑排序", "数组", "矩阵", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/rank-transform-of-a-matrix/"
generated: "2026-12-04"
---

# 1632. 矩阵转换后的排名

> **难度**：困难　**主题**：并查集 · 图 · 拓扑排序 · 数组 · 矩阵 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/rank-transform-of-a-matrix/)

## 一、题意与约束

给你一个 `m x n` 的矩阵 `matrix` ，请你返回一个新的矩阵<em></em>`answer` ，其中<em></em>`answer[row][col]` 是 `matrix[row][col]` 的排名。

每个元素的 <strong>排名</strong> 是一个整数，表示这个元素相对于其他元素的大小关系，它按照如下规则计算：

- 排名是从 1 开始的一个整数。

- 如果两个元素 `p` 和 `q` 在 <strong>同一行</strong> 或者 <strong>同一列</strong> ，那么：

- 如果 `p < q` ，那么 `rank(p) < rank(q)`

- 如果 `p == q` ，那么 `rank(p) == rank(q)`

- 如果 `p > q` ，那么 `rank(p) > rank(q)`

- <strong>排名</strong> 需要越 <strong>小</strong> 越好。

题目保证按照上面规则 `answer` 数组是唯一的。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/10/25/rank1.jpg)

```
输入：matrix = [[1,2],[3,4]]
输出：[[1,2],[2,3]]
解释：
matrix[0][0] 的排名为 1 ，因为它是所在行和列的最小整数。
matrix[0][1] 的排名为 2 ，因为 matrix[0][1] > matrix[0][0] 且 matrix[0][0] 的排名为 1 。
matrix[1][0] 的排名为 2 ，因为 matrix[1][0] > matrix[0][0] 且 matrix[0][0] 的排名为 1 。
matrix[1][1] 的排名为 3 ，因为 matrix[1][1] > matrix[0][1]， matrix[1][1] > matrix[1][0] 且 matrix[0][1] 和 matrix[1][0] 的排名都为 2 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/10/25/rank2.jpg)

```
输入：matrix = [[7,7],[7,7]]
输出：[[1,1],[1,1]]
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/10/25/rank3.jpg)

```
输入：matrix = [[20,-21,14],[-19,4,19],[22,-47,24],[-19,4,19]]
输出：[[4,2,3],[1,3,4],[5,1,6],[1,3,4]]
```

<strong>提示：</strong>

- `m == matrix.length`

- `n == matrix[i].length`

- `1 <= m, n <= 500`

- `-10⁹<= matrix[row][col] <= 10⁹`

## 二、思考过程

先抓住题目的对象与目标：**矩阵转换后的排名**。它被标记为「并查集、图、拓扑排序、数组」，难度为「困难」。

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
    def matrixRankTransform(self, matrix):
        m = len(matrix)
        n = len(matrix[0])
        cells = {}
        for i in range(m):
            for j in range(n):
                cells.setdefault(matrix[i][j], []).append((i, j))
        row_rank = [0] * m
        col_rank = [0] * n
        ans = [[0] * n for _ in range(m)]
        for val in sorted(cells):
            group = cells[val]
            par = {}
            def find(x):
                while par[x] != x:
                    par[x] = par[par[x]]
                    x = par[x]
                return x
            for i, j in group:
                par[("r", i)] = ("r", i)
                par[("c", j)] = ("c", j)
            for i, j in group:
                a = find(("r", i))
                b = find(("c", j))
                if a != b:
                    par[a] = b
            comp_rank = {}
            for i, j in group:
                root = find(("r", i))
                rnk = max(row_rank[i], col_rank[j]) + 1
                if root not in comp_rank or rnk > comp_rank[root]:
                    comp_rank[root] = rnk
            for i, j in group:
                rnk = comp_rank[find(("r", i))]
                ans[i][j] = rnk
                row_rank[i] = rnk
                col_rank[j] = rnk
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 6 行：`for i in range(m):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 19 行 `return x`；第 39 行 `return ans` |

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
    A["读题：矩阵转换后的排名"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

