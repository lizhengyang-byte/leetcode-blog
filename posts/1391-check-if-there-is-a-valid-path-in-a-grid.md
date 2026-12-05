---
title: "1391. 检查网格中是否存在有效路径"
problem_id: "1391"
slug: "check-if-there-is-a-valid-path-in-a-grid"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/check-if-there-is-a-valid-path-in-a-grid/"
generated: "2026-12-05"
---

# 1391. 检查网格中是否存在有效路径

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/check-if-there-is-a-valid-path-in-a-grid/)

## 一、题意与约束

给你一个 <em>m</em> x <em>n</em> 的网格 `grid`。网格里的每个单元都代表一条街道。`grid[i][j]` 的街道可以是：

- <strong>1</strong> 表示连接左单元格和右单元格的街道。

- <strong>2</strong> 表示连接上单元格和下单元格的街道。

- <strong>3</strong> 表示连接左单元格和下单元格的街道。

- <strong>4</strong> 表示连接右单元格和下单元格的街道。

- <strong>5</strong> 表示连接左单元格和上单元格的街道。

- <strong>6</strong> 表示连接右单元格和上单元格的街道。

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/03/21/main.png)

你最开始从左上角的单元格 `(0,0)` 开始出发，网格中的「有效路径」是指从左上方的单元格 `(0,0)` 开始、一直到右下方的 `(m-1,n-1)` 结束的路径。<strong>该路径必须只沿着街道走</strong>。

<strong>注意：</strong>你 <strong>不能</strong> 变更街道。

如果网格中存在有效的路径，则返回 `true`，否则返回 `false` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/03/21/e1.png)

```
输入：grid = [[2,4,3],[6,5,2]]
输出：true
解释：如图所示，你可以从 (0, 0) 开始，访问网格中的所有单元格并到达 (m - 1, n - 1) 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/03/21/e2.png)

```
输入：grid = [[1,2,1],[1,2,1]]
输出：false
解释：如图所示，单元格 (0, 0) 上的街道没有与任何其他单元格上的街道相连，你只会停在 (0, 0) 处。
```

<strong>示例 3：</strong>

```
输入：grid = [[1,1,2]]
输出：false
解释：你会停在 (0, 1)，而且无法到达 (0, 2) 。
```

<strong>示例 4：</strong>

```
输入：grid = [[1,1,1,1,1,1,3]]
输出：true
```

<strong>示例 5：</strong>

```
输入：grid = [[2],[2],[2],[2],[2],[2],[6]]
输出：true
```

<strong>提示：</strong>

- `m == grid.length`

- `n == grid[i].length`

- `1 <= m, n <= 300`

- `1 <= grid[i][j] <= 6`

## 二、思考过程

先抓住题目的对象与目标：**检查网格中是否存在有效路径**。它被标记为「深度优先搜索、广度优先搜索、并查集、数组」，难度为「中等」。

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
    def hasValidPath(self, grid):
        m = len(grid); n = len(grid[0])
        dirs = {
            1: [(0, -1), (0, 1)],
            2: [(-1, 0), (1, 0)],
            3: [(0, -1), (1, 0)],
            4: [(0, 1), (1, 0)],
            5: [(0, -1), (-1, 0)],
            6: [(0, 1), (-1, 0)],
        }
        opened = {
            1: {(0, -1), (0, 1)},
            2: {(-1, 0), (1, 0)},
            3: {(0, -1), (1, 0)},
            4: {(0, 1), (1, 0)},
            5: {(0, -1), (-1, 0)},
            6: {(0, 1), (-1, 0)},
        }
        from collections import deque
        q = deque([(0, 0)])
        seen = {(0, 0)}
        while q:
            i, j = q.popleft()
            if (i, j) == (m - 1, n - 1):
                return True
            for di, dj in dirs[grid[i][j]]:
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n and (ni, nj) not in seen:
                    if (-di, -dj) in opened[grid[ni][nj]]:
                        seen.add((ni, nj))
                        q.append((ni, nj))
        return False

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 23 行：`while q:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 26 行 `return True`；第 33 行 `return False` |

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
    A["读题：检查网格中是否存在有效路径"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

