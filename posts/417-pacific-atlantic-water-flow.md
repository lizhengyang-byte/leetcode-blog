---
title: "417. 太平洋大西洋水流问题"
problem_id: "417"
slug: "pacific-atlantic-water-flow"
difficulty: "中等"
category: "回溯与搜索"
tags: ["深度优先搜索", "广度优先搜索", "数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/pacific-atlantic-water-flow/"
generated: "2026-12-04"
---

# 417. 太平洋大西洋水流问题

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/pacific-atlantic-water-flow/)

## 一、题意与约束

有一个 `m × n` 的矩形岛屿，与 <strong>太平洋</strong> 和 <strong>大西洋</strong> 相邻。 <strong>“太平洋”</strong>处于大陆的左边界和上边界，而 <strong>“大西洋”</strong> 处于大陆的右边界和下边界。

这个岛被分割成一个由若干方形单元格组成的网格。给定一个 `m x n` 的整数矩阵 `heights` ， `heights[r][c]` 表示坐标 `(r, c)` 上单元格 <strong>高于海平面的高度</strong> 。

岛上雨水较多，如果相邻单元格的高度 <strong>小于或等于</strong> 当前单元格的高度，雨水可以直接向北、南、东、西流向相邻单元格。水可以从海洋附近的任何单元格流入海洋。

返回网格坐标 `result` 的 <strong>2D 列表</strong> ，其中 `result[i] = [r<sub>i</sub>, c<sub>i</sub>]` 表示雨水从单元格 `(ri, ci)` 流动 <strong>既可流向太平洋也可流向大西洋</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/06/08/waterflow-grid.jpg)

```
输入: heights = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]
输出: [[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]
```

<strong>示例 2：</strong>

```
输入: heights = [[2,1],[1,2]]
输出: [[0,0],[0,1],[1,0],[1,1]]
```

<strong>提示：</strong>

- `m == heights.length`

- `n == heights[r].length`

- `1 <= m, n <= 200`

- `0 <= heights[r][c] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**太平洋大西洋水流问题**。它被标记为「深度优先搜索、广度优先搜索、数组、矩阵」，难度为「中等」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3
from typing import List, Optional
from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])
        def bfs(starts):
            seen = [[False] * n for _ in range(m)]
            q = deque(starts)
            for i, j in starts:
                seen[i][j] = True
            while q:
                i, j = q.popleft()
                for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    x, y = i + di, j + dj
                    if 0 <= x < m and 0 <= y < n and not seen[x][y] and heights[x][y] >= heights[i][j]:
                        seen[x][y] = True
                        q.append((x, y))
            return seen
        pac = bfs([(i, 0) for i in range(m)] + [(0, j) for j in range(n)])
        atl = bfs([(i, n - 1) for i in range(m)] + [(m - 1, j) for j in range(n)])
        return [[i, j] for i in range(m) for j in range(n) if pac[i][j] and atl[i][j]]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 8 行：`seen = [[False] * n for _ in range(m)]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序；搜索函数展开状态空间 |
| 返回 | 第 19 行 `return seen`；第 22 行 `return [[i, j] for i in range(m) for j in range(n) if pac[i][j] ` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：太平洋大西洋水流问题"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

