---
title: "1970. 你能穿过矩阵的最后一天"
problem_id: "1970"
slug: "last-day-where-you-can-still-cross"
difficulty: "困难"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "数组", "二分查找", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/last-day-where-you-can-still-cross/"
generated: "2026-12-05"
---

# 1970. 你能穿过矩阵的最后一天

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 数组 · 二分查找 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/last-day-where-you-can-still-cross/)

## 一、题意与约束

给你一个下标从 <strong>1</strong> 开始的二进制矩阵，其中 `0` 表示陆地，`1` 表示水域。同时给你 `row` 和 `col` 分别表示矩阵中行和列的数目。

一开始在第 `0` 天，<strong>整个</strong> 矩阵都是 <strong>陆地</strong> 。但每一天都会有一块新陆地被 <strong>水</strong> 淹没变成水域。给你一个下标从 <strong>1</strong> 开始的二维数组 `cells` ，其中 `cells[i] = [r<sub>i</sub>, c<sub>i</sub>]` 表示在第 `i` 天，第 `r<sub>i</sub>` 行 `c<sub>i</sub>` 列（下标都是从 <strong>1</strong> 开始）的陆地会变成 <strong>水域</strong> （也就是 `0` 变成 `1` ）。

你想知道从矩阵最 <strong>上面</strong> 一行走到最 <strong>下面</strong> 一行，且只经过陆地格子的 <strong>最后一天</strong> 是哪一天。你可以从最上面一行的 <strong>任意</strong> 格子出发，到达最下面一行的 <strong>任意</strong> 格子。你只能沿着 <strong>四个</strong> 基本方向移动（也就是上下左右）。

请返回只经过陆地格子能从最 <strong>上面</strong> 一行走到最 <strong>下面</strong> 一行的 <strong>最后一天</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/07/27/1.png)

```
输入：row = 2, col = 2, cells = [[1,1],[2,1],[1,2],[2,2]]
输出：2
解释：上图描述了矩阵从第 0 天开始是如何变化的。
可以从最上面一行到最下面一行的最后一天是第 2 天。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/07/27/2.png)

```
输入：row = 2, col = 2, cells = [[1,1],[1,2],[2,1],[2,2]]
输出：1
解释：上图描述了矩阵从第 0 天开始是如何变化的。
可以从最上面一行到最下面一行的最后一天是第 1 天。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/07/27/3.png)

```
输入：row = 3, col = 3, cells = [[1,2],[2,1],[3,3],[2,2],[1,1],[1,3],[2,3],[3,2],[3,1]]
输出：3
解释：上图描述了矩阵从第 0 天开始是如何变化的。
可以从最上面一行到最下面一行的最后一天是第 3 天。
```

<strong>提示：</strong>

- `2 <= row, col <= 2 * 10⁴`

- `4 <= row * col <= 2 * 10⁴`

- `cells.length == row * col`

- `1 <= r<sub>i</sub><= row`

- `1 <= c<sub>i</sub><= col`

- `cells` 中的所有格子坐标都是 <strong>唯一</strong> 的。

## 二、思考过程

先抓住题目的对象与目标：**你能穿过矩阵的最后一天**。它被标记为「深度优先搜索、广度优先搜索、并查集、数组」，难度为「困难」。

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
    def latestDayToCross(self, row, col, cells):
        def ok(day):
            blocked=set()
            for i in range(day):
                r,c=cells[i]; blocked.add((r-1,c-1))
            q=deque(); seen=set()
            for c in range(col):
                if (0,c) not in blocked: q.append((0,c)); seen.add((0,c))
            while q:
                r,c=q.popleft()
                if r==row-1: return True
                for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                    a,b=r+dr,c+dc
                    if 0<=a<row and 0<=b<col and (a,b) not in blocked and (a,b) not in seen:
                        seen.add((a,b)); q.append((a,b))
            return False
        lo,hi=1,len(cells)
        while lo<hi:
            mid=(lo+hi+1)//2
            if ok(mid): lo=mid
            else: hi=mid-1
        return lo
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`for i in range(day):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 13 行 `if r==row-1: return True`；第 18 行 `return False` |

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
    A["读题：你能穿过矩阵的最后一天"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

