---
title: "4046. 至多 K 次转向的最小路径代价"
problem_id: "4046"
slug: "minimum-cost-path-with-at-most-k-turns"
difficulty: "困难"
category: "图论"
tags: ["图", "数组", "矩阵", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-cost-path-with-at-most-k-turns/"
generated: "2026-12-04"
---

# 4046. 至多 K 次转向的最小路径代价

> **难度**：困难　**主题**：图 · 数组 · 矩阵 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-cost-path-with-at-most-k-turns/)

## 一、题意与约束

给你一个大小为 `m x n` 的二维整数数组 `grid`，其中 `grid[i][j]` 表示访问单元格 `(i, j)` 的代价，另给你一个整数 `k`。

你从 <strong>左上角</strong>单元格 `(0, 0)` 出发，目标是到达 <strong>右下角</strong>单元格 `(m - 1, n - 1)`。

在每个单元格中，你可以向四个方向之一移动一步：<strong>上</strong>、<strong>下</strong>、<strong>左</strong>或 <strong>右</strong>。

路径的代价是所访问的所有单元格的值之和，<strong>包括</strong>起始单元格和目标单元格。如果一个单元格被多次访问，其值每次被访问时都会计入。

返回在 <strong>至多</strong>进行 `k` 次转向的情况下，到达 `(m - 1, n - 1)` 的 <strong>最小</strong>可能路径代价。如果不存在这样的路径，返回 `-1`。

当两次连续移动之间的方向发生改变时，就发生了一次 <strong>转向</strong>。例如，先向右移动再向下移动算作一次转向，而连续向右移动则不算转向。

<strong>示例 1：</strong>

<strong>输入：</strong> grid = [[2,7,3],[1,4,5]], k = 1

<strong>输出：</strong> 12

<strong>解释：</strong>

- 一条最优路径为 `(0, 0) → (1, 0) → (1, 1) → (1, 2)`。移动方向依次为：下、右、右。

- 方向从向下变为向右一次，因此该路径恰好使用了 `k = 1` 次转向。

- 总路径代价为 `2 + 1 + 4 + 5 = 12`。

<strong>示例 2：</strong>

<strong>输入：</strong> grid = [[4,1,9],[3,2,5],[4,8,6]], k = 2

<strong>输出：</strong> 20

<strong>解释：</strong>

- 一条最优路径为 `(0, 0) → (1, 0) → (1, 1) → (1, 2) → (2, 2)`。移动方向依次为：下、右、右、下。

- 方向从向下变为向右、从向右变为向下各一次，因此该路径恰好使用了 `k = 2` 次转向。

- 总路径代价为 `4 + 3 + 2 + 5 + 6 = 20`。

<strong>示例 3：</strong>

<strong>输入：</strong> grid = [[1,9],[3,4]], k = 0

<strong>输出：</strong> -1

<strong>解释：</strong>

- 使用 `k = 0` 次转向无法到达 `(1, 1)`。因此，答案是 -1。

<strong>提示：</strong>

- `1 <= m == grid.length <= 75`

- `1 <= n == grid[i].length <= 75`

- `0 <= grid[i][j] <= 1000`

- `0 <= k < min(m, n)`

## 二、思考过程

先抓住题目的对象与目标：**至多 K 次转向的最小路径代价**。它被标记为「图、数组、矩阵、最短路」，难度为「困难」。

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
    def minCost(self, grid, k: int) -> int:
        m, n = len(grid), len(grid[0])
        if m == 1 and n == 1:
            return grid[0][0]
        INF = 10**18
        N = m * n
        g = [grid[i][j] for i in range(m) for j in range(n)]
        # dirs: 0 up,1 down,2 left,3 right
        prev = [None] * 4
        for d in range(4):
            arr = [INF] * N
            arr[0] = g[0]
            prev[d] = arr
        # sweeps for layer 0
        def sweep(arr, d):
            if d == 0:
                for i in range(1, m):
                    base = i * n
                    pb = base - n
                    for j in range(n):
                        v = arr[pb + j] + g[base + j]
                        if v < arr[base + j]:
                            arr[base + j] = v
            elif d == 1:
                for i in range(m - 2, -1, -1):
                    base = i * n
                    nb = base + n
                    for j in range(n):
                        v = arr[nb + j] + g[base + j]
                        if v < arr[base + j]:
                            arr[base + j] = v
            elif d == 2:
                for i in range(m):
                    base = i * n
                    for j in range(1, n):
                        v = arr[base + j - 1] + g[base + j]
                        if v < arr[base + j]:
                            arr[base + j] = v
            else:
                for i in range(m):
                    base = i * n
                    for j in range(n - 2, -1, -1):
                        v = arr[base + j + 1] + g[base + j]
                        if v < arr[base + j]:
                            arr[base + j] = v
        for d in range(4):
            sweep(prev[d], d)
        end = N - 1
        ans = min(prev[d][end] for d in range(4))
        for t in range(1, k + 1):
            cur = [None] * 4
            for nd in range(4):
                arr = [INF] * N
                for d in range(4):
                    if d == nd:
                        continue
                    pd = prev[d]
                    for p in range(N):
                        v = pd[p]
                        if v < arr[p]:
                            arr[p] = v
                cur[nd] = arr
            for d in range(4):
                sweep(cur[d], d)
            v = min(cur[d][end] for d in range(4))
            if v < ans:
                ans = v
            prev = cur
        return -1 if ans >= INF else ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 19 处循环；首个循环在第 9 行：`g = [grid[i][j] for i in range(m) for j in range(n)]` |
| 分支 | 13 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 6 行 `return grid[0][0]`；第 71 行 `return -1 if ans >= INF else ans` |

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
    A["读题：至多 K 次转向的最小路径代价"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

