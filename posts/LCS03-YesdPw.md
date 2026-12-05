---
title: "LCS 03. 主题空间"
problem_id: "LCS 03"
slug: "YesdPw"
difficulty: "中等"
category: "图论"
tags: ["深度优先搜索", "广度优先搜索", "并查集", "数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/YesdPw/"
generated: "2026-12-05"
---

# LCS 03. 主题空间

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 并查集 · 数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/YesdPw/)

## 一、题意与约束

「以扣会友」线下活动所在场地由若干主题空间与走廊组成，场地的地图记作由一维字符串型数组 `grid`，字符串中仅包含 `"0"～"5"` 这 6 个字符。地图上每一个字符代表面积为 1 的区域，其中 `"0"` 表示走廊，其他字符表示主题空间。相同且连续（连续指上、下、左、右四个方向连接）的字符组成同一个主题空间。

假如整个 `grid` 区域的外侧均为走廊。请问，不与走廊直接相邻的主题空间的最大面积是多少？如果不存在这样的空间请返回 `0`。

**示例 1：**
>输入：`grid = ["110","231","221"]`
>
>输出：`1`
>
>解释：4 个主题空间中，只有 1 个不与走廊相邻，面积为 1。
>![image.png](https://pic.leetcode.cn/1613708145-rscctN-image.png)

**示例 2：**
>输入：`grid = ["11111100000","21243101111","21224101221","11111101111"]`
>
>输出：`3`
>
>解释：8 个主题空间中，有 5 个不与走廊相邻，面积分别为 3、1、1、1、2，最大面积为 3。
>![image.png](https://pic.leetcode.cn/1613707985-KJyiXJ-image.png)

**提示：**
- `1 <= grid.length <= 500`
- `1 <= grid[i].length <= 500`
- `grid[i][j]` 仅可能为 `"0"～"5"`

## 二、思考过程

先抓住题目的对象与目标：**主题空间**。它被标记为「深度优先搜索、广度优先搜索、并查集、数组」，难度为「中等」。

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
    def largestArea(self, grid: List[str]) -> int:
        m, n = len(grid), len(grid[0])
        vis = [[False] * n for _ in range(m)]
        ans = 0
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        for i in range(m):
            for j in range(n):
                if grid[i][j] == '0' or vis[i][j]:
                    continue
                color = grid[i][j]
                stack = [(i, j)]
                vis[i][j] = True
                area = 0
                clean = True
                while stack:
                    x, y = stack.pop()
                    area += 1
                    if x == 0 or x == m - 1 or y == 0 or y == n - 1:
                        clean = False
                    for dx, dy in dirs:
                        nx, ny = x + dx, y + dy
                        if not (0 <= nx < m and 0 <= ny < n):
                            clean = False
                            continue
                        if grid[nx][ny] == '0':
                            clean = False
                        elif grid[nx][ny] == color and not vis[nx][ny]:
                            vis[nx][ny] = True
                            stack.append((nx, ny))
                if clean:
                    ans = max(ans, area)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 4 行：`vis = [[False] * n for _ in range(m)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 栈保存待处理状态 |
| 返回 | 第 33 行 `return ans` |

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
    A["读题：主题空间"] --> B["抽象：图论"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **图论** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

