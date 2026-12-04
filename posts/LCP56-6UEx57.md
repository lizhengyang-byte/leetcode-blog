---
title: "LCP 56. 信物传送"
problem_id: "LCP 56"
slug: "6UEx57"
difficulty: "中等"
category: "图论"
tags: ["广度优先搜索", "图", "数组", "矩阵", "最短路", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/6UEx57/"
generated: "2026-12-04"
---

# LCP 56. 信物传送

> **难度**：中等　**主题**：广度优先搜索 · 图 · 数组 · 矩阵 · 最短路 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/6UEx57/)

## 一、题意与约束

欢迎各位勇者来到力扣城，本次试炼主题为「信物传送」。

本次试炼场地设有若干传送带，`matrix[i][j]` 表示第 `i` 行 `j` 列的传送带运作方向，`"^","v","<",">"` 这四种符号分别表示 <strong>上、下、左、右</strong> 四个方向。信物会随传送带的方向移动。勇者<strong>每一次</strong>施法操作，可<strong>临时</strong>变更一处传送带的方向，在物品经过后传送带恢复原方向。

![lcp (2).gif](https://pic.leetcode.cn/1649835246-vfupSL-lcp%20(2).gif)

通关信物初始位于坐标 `start`处，勇者需要将其移动到坐标 `end` 处，请返回勇者施法操作的最少次数。

<strong>注意：</strong>

- `start` 和 `end` 的格式均为 `[i,j]`

<strong>示例 1：</strong>

输入：`matrix = [">>v","v^<","<><"], start = [0,1], end = [2,0]`

输出：`1`

解释： 如上图所示 当信物移动到 `[1,1]` 时，勇者施法一次将 `[1,1]` 的传送方向 `^` 从变更为 `<` 从而信物移动到 `[1,0]`，后续到达 `end` 位置 因此勇者最少需要施法操作 1 次

<strong>示例 2：</strong>

输入：`matrix = [">>v",">>v","^<<"], start = [0,0], end = [1,1]`

输出：`0`

解释：勇者无需施法，信物将自动传送至 `end` 位置

<strong>示例 3：</strong>

输入：`matrix = [">^^>","<^v>","^v^<"], start = [0,0], end = [1,3]`

输出：`3`

<strong>提示：</strong>

- `matrix` 中仅包含 `'^'、'v'、'<'、'>'`

- `0 < matrix.length <= 100`

- `0 < matrix[i].length <= 100`

- `0 <= start[0],end[0] < matrix.length`

- `0 <= start[1],end[1] < matrix[i].length`

## 二、思考过程

先抓住题目的对象与目标：**信物传送**。它被标记为「广度优先搜索、图、数组、矩阵」，难度为「中等」。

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
from collections import deque

class Solution:
    def conveyorBelt(self, matrix: list, start: list, end: list) -> int:
        n, m = len(matrix), len(matrix[0])
        dmap = {'^': (-1, 0), 'v': (1, 0), '<': (0, -1), '>': (0, 1)}
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        INF = 10 ** 9
        dist = [[INF] * m for _ in range(n)]
        sr, sc = start
        dist[sr][sc] = 0
        dq = deque([(sr, sc)])
        while dq:
            r, c = dq.popleft()
            d = dist[r][c]
            if [r, c] == end:
                return d
            dr0, dc0 = dmap[matrix[r][c]]
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < m:
                    w = 0 if (dr, dc) == (dr0, dc0) else 1
                    nd = d + w
                    if nd < dist[nr][nc]:
                        dist[nr][nc] = nd
                        if w == 0:
                            dq.appendleft((nr, nc))
                        else:
                            dq.append((nr, nc))
        return dist[end[0]][end[1]]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 9 行：`dist = [[INF] * m for _ in range(n)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 17 行 `return d`；第 30 行 `return dist[end[0]][end[1]]` |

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
    A["读题：信物传送"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

