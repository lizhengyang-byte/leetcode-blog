---
title: "959. 由斜杠划分区域"
problem_id: "959"
slug: "regions-cut-by-slashes"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "数组", "哈希表", "矩阵", "平面图"]
language: "Python 3"
source: "https://leetcode.cn/problems/regions-cut-by-slashes/"
generated: "2026-12-05"
---

# 959. 由斜杠划分区域

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 数组 · 哈希表 · 矩阵 · 平面图　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/regions-cut-by-slashes/)

## 一、题意与约束

在由 `1 x 1` 方格组成的 `n x n` 网格 `grid` 中，每个 `1 x 1` 方块由 `'/'`、`'\'` 或空格构成。这些字符会将方块划分为一些共边的区域。

给定网格 `grid` 表示为一个字符串数组，返回 <em>区域的数量</em> 。

请注意，反斜杠字符是转义的，因此 `'\'` 用 `'\\'` 表示。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2018/12/15/1.png)

```
输入：grid = [" /","/ "]
输出：2
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2018/12/15/2.png)

```
输入：grid = [" /"," "]
输出：1
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2018/12/15/4.png)

```
输入：grid = ["/\\","\\/"]
输出：5
解释：回想一下，因为 \ 字符是转义的，所以 "/\\" 表示 /\，而 "\\/" 表示 \/。
```

<strong>提示：</strong>

- `n == grid.length == grid[i].length`

- `1 <= n <= 30`

- `grid[i][j]` 是 `'/'`、`'\'`、或 `' '`

## 二、思考过程

先抓住题目的对象与目标：**由斜杠划分区域**。它被标记为「深度优先搜索、广度优先搜索、并查集、数组」，难度为「中等」。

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
    def regionsBySlashes(self, grid):
        n = len(grid)
        N = 4 * n * n
        par = list(range(N))
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                par[ra] = rb
        for i in range(n):
            for j in range(n):
                idx = 4 * (i * n + j)
                c = grid[i][j]
                if c == '/':
                    union(idx, idx + 3)
                    union(idx + 1, idx + 2)
                elif c == '\\':
                    union(idx, idx + 1)
                    union(idx + 2, idx + 3)
                else:
                    union(idx, idx + 1)
                    union(idx + 1, idx + 2)
                    union(idx + 2, idx + 3)
                if i > 0:
                    union(idx, 4 * ((i - 1) * n + j) + 2)
                if j > 0:
                    union(idx + 3, 4 * (i * n + j - 1) + 1)
        return len({find(k) for k in range(N)})

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 7 行：`while par[x] != x:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return x`；第 33 行 `return len({find(k) for k in range(N)})` |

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
    A["读题：由斜杠划分区域"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

