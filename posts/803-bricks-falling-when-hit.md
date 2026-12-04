---
title: "803. 打砖块"
problem_id: "803"
slug: "bricks-falling-when-hit"
difficulty: "困难"
category: "图论"
tags: ["并查集", "数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/bricks-falling-when-hit/"
generated: "2026-12-04"
---

# 803. 打砖块

> **难度**：困难　**主题**：并查集 · 数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/bricks-falling-when-hit/)

## 一、题意与约束

有一个 `m x n` 的二元网格 `grid` ，其中 `1` 表示砖块，`0` 表示空白。砖块 <strong>稳定</strong>（不会掉落）的前提是：

- 一块砖直接连接到网格的顶部，或者

- 至少有一块相邻（4 个方向之一）砖块<strong>稳定</strong>不会掉落时

给你一个数组 `hits` ，这是需要依次消除砖块的位置。每当消除 `hits[i] = (rowi, coli)` 位置上的砖块时，对应位置的砖块（若存在）会消失，然后其他的砖块可能因为这一消除操作而 <strong>掉落</strong> 。一旦砖块掉落，它会 <strong>立即</strong> 从网格 `grid` 中消失（即，它不会落在其他稳定的砖块上）。

返回一个数组 `result` ，其中 `result[i]` 表示第 `i` 次消除操作对应掉落的砖块数目。

<strong>注意</strong>，消除可能指向是没有砖块的空白位置，如果发生这种情况，则没有砖块掉落。

<strong>示例 1：</strong>

```
输入：grid = [[1,0,0,0],[1,1,1,0]], hits = [[1,0]]
输出：[2]
解释：网格开始为：
[[1,0,0,0]，
 [1,1,1,0]]
消除 (1,0) 处加粗的砖块，得到网格：
[[1,0,0,0]
 [0,1,1,0]]
两个加粗的砖不再稳定，因为它们不再与顶部相连，也不再与另一个稳定的砖相邻，因此它们将掉落。得到网格：
[[1,0,0,0],
 [0,0,0,0]]
因此，结果为 [2] 。
```

<strong>示例 2：</strong>

```
输入：grid = [[1,0,0,0],[1,1,0,0]], hits = [[1,1],[1,0]]
输出：[0,0]
解释：网格开始为：
[[1,0,0,0],
 [1,1,0,0]]
消除 (1,1) 处加粗的砖块，得到网格：
[[1,0,0,0],
 [1,0,0,0]]
剩下的砖都很稳定，所以不会掉落。网格保持不变：
[[1,0,0,0], 
 [1,0,0,0]]
接下来消除 (1,0) 处加粗的砖块，得到网格：
[[1,0,0,0],
 [0,0,0,0]]
剩下的砖块仍然是稳定的，所以不会有砖块掉落。
因此，结果为 [0,0] 。
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m, n <= 200`

- `grid[i][j]` 为 `0` 或 `1`

- `1 <= hits.length <= 4 * 10⁴`

- `hits[i].length == 2`

- `0 <= x<sub>i</sub><= m - 1`

- `0 <= y<sub>i</sub><= n - 1`

- 所有 `(x<sub>i</sub>, y<sub>i</sub>)` 互不相同

## 二、思考过程

先抓住题目的对象与目标：**打砖块**。它被标记为「并查集、数组、矩阵」，难度为「困难」。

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
    def hitBricks(self, grid: List[List[int]], hits: List[List[int]]) -> List[int]:
        m, n = len(grid), len(grid[0])
        g = [row[:] for row in grid]
        for i, j in hits:
            g[i][j] = 0
        p = list(range(m*n+1))
        size = [1]*(m*n+1)

        def find(x):
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            p[ra] = rb
            size[rb] += size[ra]

        def idx(i, j):
            return i*n + j

        top = m*n
        for i in range(m):
            for j in range(n):
                if g[i][j]:
                    if i == 0:
                        union(idx(i, j), top)
                    if i > 0 and g[i-1][j]:
                        union(idx(i, j), idx(i-1, j))
                    if j > 0 and g[i][j-1]:
                        union(idx(i, j), idx(i, j-1))
        res = [0]*len(hits)
        for k in range(len(hits)-1, -1, -1):
            i, j = hits[k]
            if grid[i][j] == 0:
                continue
            before = size[find(top)]
            g[i][j] = 1
            if i == 0:
                union(idx(i, j), top)
            for a, b in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if 0 <= a < m and 0 <= b < n and g[a][b]:
                    union(idx(i, j), idx(a, b))
            after = size[find(top)]
            res[k] = max(0, after - before - 1)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 4 行：`g = [row[:] for row in grid]` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 14 行 `return x`；第 19 行 `return` |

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
    A["读题：打砖块"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

