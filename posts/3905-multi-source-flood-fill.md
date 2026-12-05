---
title: "3905. 多源图像渲染"
problem_id: "3905"
slug: "multi-source-flood-fill"
difficulty: "中等"
category: "回溯与搜索"
tags: ["广度优先搜索", "数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/multi-source-flood-fill/"
generated: "2026-12-05"
---

# 3905. 多源图像渲染

> **难度**：中等　**主题**：广度优先搜索 · 数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/multi-source-flood-fill/)

## 一、题意与约束

给你两个整数 `n` 和 `m`，分别表示一个网格的行数和列数。

同时给你一个二维整数数组 `sources`，其中 `sources[i] = [r<sub>i</sub>, c<sub>i</sub>, color<sub>i</sub>]` 表示单元格 `(r<sub>i</sub>, c<sub>i</sub>)` 初始被涂上颜色 `color<sub>i</sub>`。所有其他单元格初始均未着色，用 0 表示。

在每一单位时间中，所有当前已着色的单元格都会将其颜色向上下左右四个方向扩散到所有相邻的 <strong>未着色</strong>单元格。所有扩散同时发生。

如果 <strong>多个</strong>颜色在同一时间步到达同一个未着色单元格，该单元格将采用具有 <strong>最大</strong>值的颜色。

这个过程持续进行，直到没有更多的单元格可以被着色。

返回一个二维整数数组，表示网格的最终状态，其中每个单元格包含其最终的颜色。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 3, m = 3, sources = [[0,0,1],[2,2,2]]

<strong>输出：</strong> [[1,1,2],[1,2,2],[2,2,2]]

<strong>解释：</strong>

每个时间步的网格如下：

![题面示意图](https://assets.leetcode.com/uploads/2026/03/29/g50new.png)

在时间步 2，单元格 `(0, 2)`，`(1, 1)` 和 `(2, 0)` 同时被两种颜色到达，因此它们被分配颜色 2，因为它是其中的最大值。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 3, m = 3, sources = [[0,1,3],[1,1,5]]

<strong>输出：</strong> [[3,3,3],[5,5,5],[5,5,5]]

<strong>解释：</strong>

每个时间步的网格如下：

![题面示意图](https://assets.leetcode.com/uploads/2026/03/29/g51new.png)

<strong>示例 3：</strong>

<strong>输入：</strong> n = 2, m = 2, sources = [[1,1,5]]

<strong>输出：</strong> [[5,5],[5,5]]

<strong>解释：</strong>

每个时间步的网格如下：

![题面示意图](https://assets.leetcode.com/uploads/2026/03/29/g52new.png)

​​​​​​​

由于只有一个源，所有单元格都被分配相同的颜色。

<strong>提示：</strong>

- `1 <= n, m <= 10⁵`

- `1 <= n * m <= 10⁵`

- `1 <= sources.length <= n * m`

- `sources[i] = [r<sub>i</sub>, c<sub>i</sub>, color<sub>i</sub>]`

- `0 <= r<sub>i</sub><= n - 1`

- `0 <= c<sub>i</sub><= m - 1`

- `1 <= color<sub>i</sub><= 10⁶​​​​​​​`

- `sources` 中的所有 `(r<sub>i</sub>, c<sub>i</sub>​​​​​​​)` 互不相同。

## 二、思考过程

先抓住题目的对象与目标：**多源图像渲染**。它被标记为「广度优先搜索、数组、矩阵」，难度为「中等」。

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
from typing import List
from collections import deque

class Solution:
    def colorGrid(self, n: int, m: int, sources: List[List[int]]) -> List[List[int]]:
        grid = [[0] * m for _ in range(n)]
        dist = [[-1] * m for _ in range(n)]
        q = deque()
        for r, c, col in sources:
            grid[r][c] = col
            dist[r][c] = 0
            q.append((r, c))
        while q:
            r, c = q.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < m:
                    if dist[nr][nc] == -1:
                        dist[nr][nc] = dist[r][c] + 1
                        grid[nr][nc] = grid[r][c]
                        q.append((nr, nc))
                    elif dist[nr][nc] == dist[r][c] + 1:
                        grid[nr][nc] = max(grid[nr][nc], grid[r][c])
        return grid

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 6 行：`grid = [[0] * m for _ in range(n)]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；队列控制搜索顺序 |
| 返回 | 第 24 行 `return grid` |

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
    A["读题：多源图像渲染"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

